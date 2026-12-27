"""O T-troca: os dias de um ano só passam da calibração do ERA5-Land para a fonte definitiva depois das três contas (D37, emenda 3, item 3).
  (a) cada correção é medida de novo na base definitiva; a que não melhorar não é aplicada a ela (a medida é das réguas do D37; aqui entra o resultado);
  (b) o degrau na emenda: média dos 30 dias depois menos a dos 30 dias até o último dia definitivo, por região e variável, contra a mesma
      diferença em 1991–2020; acima do p95 natural é aviso e vai ao responsável;
  (c) a cópia de cada dia trocado: é feita e conferida pela diaria_v2.guardar_copia, dia a dia, antes de gravar por cima.
No ramo B a fonte definitiva é o BR-DWGD do ano. No ramo A é a grade própria do ano, e a régua dela e a regra do ano completo não estão decididas:
a troca para.
Leituras declaradas (⚠): a comparação é em valor absoluto; o p95 é o do numpy (interpolação linear) sobre os 30 anos; quem chama entrega a
série diária média de cada região, com a base natural certa (BR-DWGD no ramo B, SAB-E no ramo A); a emenda é 31/12 do ano trocado. O dia definitivo
anotado (gravação não conferida) é refeito; com um ERA5-Land anotado o ano não troca, porque a cópia dele ainda não presta: a noite o refaz primeiro.
"""
from datetime import date, timedelta

import numpy as np

from travas_v2 import ESCOLHAS_TROCA_A, ErroRotina, exigir_escolhas

ANOS, JANELA = range(1991, 2021), 30
REGIOES = ('Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul')
VARIAVEIS = ('precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar', 'umidade relativa do ar', 'velocidade do vento a 2 m',
             'radiação solar', 'déficit de pressão de vapor', 'evapotranspiração de referência')


def _diferenca(serie, ultimo):
    dias = [ultimo + timedelta(days=k) for k in range(1 - JANELA, JANELA + 1)]
    sem = [d for d in dias if d not in serie or not np.isfinite(serie[d])]
    if sem:
        raise ErroRotina(f'degrau na emenda de {ultimo}: {len(sem)} dia(s) sem valor na janela (ex.: {sem[0]})')
    v = [serie[d] for d in dias]
    return float(np.mean(v[JANELA:]) - np.mean(v[:JANELA]))


def degrau_na_emenda(series, ultimo):
    """`series` {(região, variável): {dia: média da região}}; `ultimo`: o último dia definitivo."""
    tabela = []
    for (regiao, variavel), s in series.items():
        natural = [abs(_diferenca(s, ultimo.replace(year=a))) for a in ANOS]
        d, p95 = _diferenca(s, ultimo), float(np.percentile(natural, 95))
        tabela.append({'região': regiao, 'variável': variavel, 'emenda': ultimo, 'diferença': d, 'p95_natural': p95, 'anos': len(natural),
                       'acusa': abs(d) > p95})
    return tabela


def correcoes_que_ficam(correcoes, medidas):
    """`medidas` {correção: True se melhora na base definitiva}."""
    falta = [c for c in correcoes if not isinstance(medidas.get(c), bool)]
    if falta:
        raise ErroRotina(f'T-troca (a): correção não medida na base definitiva: {falta}')
    return [c for c in correcoes if medidas[c]]


def exigir_degrau(ano, degraus, degrau_aceito):
    """O teste do degrau na emenda de 31/12 do ano, nos 40 casos. `degrau_aceito`: as palavras do responsável, se algum foi acusado."""
    desta = [x for x in degraus or [] if x['emenda'] == date(ano, 12, 31)]
    tem = {(x['região'], x['variável']) for x in desta}
    falta = [(r, v) for r in REGIOES for v in VARIAVEIS if (r, v) not in tem]
    if falta:
        raise ErroRotina(f'T-troca (b): sem o teste do degrau na emenda de {ano}-12-31 em {len(falta)} de 40 casos (ex.: {falta[0]})')
    acusados = [f'{x["variável"]} no {x["região"]}: {x["diferença"]:+.2f} contra {x["p95_natural"]:.2f}' for x in desta if x['acusa']]
    if acusados and not degrau_aceito:
        raise ErroRotina('T-troca (b): degrau acima do natural, vai ao responsável: ' + '; '.join(acusados))


def plano_da_troca(ano, gravados, escolhas_a, ramos, correcoes, medidas, degraus, anotados, degrau_aceito=None):
    """Os dias do ano a trocar para 'definitiva', ou ErroRotina. `anotados`: {dia: fonte} das gravações ainda não conferidas."""
    if 'A' in ramos.values():
        exigir_escolhas(escolhas_a, ESCOLHAS_TROCA_A)
        raise ErroRotina('ramo A: a régua escolhida para a troca anual ainda não está programada')
    correcoes_que_ficam(correcoes, medidas)
    exigir_degrau(ano, degraus, degrau_aceito)
    dias = [date(ano, 1, 1) + timedelta(days=k) for k in range((date(ano + 1, 1, 1) - date(ano, 1, 1)).days)]
    vale = {d: anotados[d] == 'definitiva' if d in anotados else gravados.get(d, {}).get('fonte') in ('provisoria_era5', 'definitiva') for d in dias}
    ruins = [d for d in dias if not vale[d]]
    if ruins:
        raise ErroRotina(f'{ano}: {len(ruins)} dia(s) sem o ERA5-Land gravado e conferido (ex.: {ruins[0]}); a troca é do ano inteiro')
    return [(d, 'definitiva', None) for d in dias if d in anotados or gravados[d]['fonte'] != 'definitiva']
