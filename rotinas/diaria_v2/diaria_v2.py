"""A rotina diária do SAB_V2 (nº 508): o plano da noite, a gravação de cada dia com cópia antes e conferência depois, e a troca do ano. NADA AQUI
ESTÁ LIGADO: não há workflow, não há credencial, e a trava do travas_v2 está ligada. Só rodou com dados inventados.

Quem chama entrega três objetos, que aqui não existem (nos testes são de mentira):
  ee      a única porta para o Earth Engine: inventario() → {'mensais': nomes, 'diarias': {dia: {'fonte', 'versao', 'ramo_b',
          'escolhas_provisorio'}}}, com '' nas duas últimas se a imagem não tem a propriedade; ler(caminho) → (imagem, início, fim) ou None;
          copiar(de, para) e gravar(caminho, imagem, início, fim), que sobrescrevem;
  fonte   ultimo_era5(); rodadas_completas(); fotografados(); campos(dia, fonte, rodada, escolhas, correções) → as 16 bandas em ponto flutuante,
          já calibradas pelo ramo de cada variável (o motor, que está em outro repositório); correções = None no provisório e na previsão (as da regra
          de hoje) e, no dia definitivo, só as que o T-troca (a) deixou. As escolhas dos pontos
          pendentes do D39 §5 e das 8 bandas do ERA5-Land são cumpridas ali;
  registro  a anotação das gravações ainda não conferidas, guardada fora da memória: anotados() → {dia: fonte}; anotar(dia, fonte); tirar(dia).
rodar(...) é ensaio por padrão: mostra o plano e não escreve. modo='gravar' passa pelas três travas antes da primeira escrita.
Leituras declaradas (⚠): a cópia de um dia de previsão pode ser sobrescrita pela da noite seguinte (a previsão também está guardada nos pontos), e a
de um dia ERA5-Land ou definitivo nunca; se a conferência de um dia falhar, a rotina para ali, deixa o dia como está e anotado, diz onde está a cópia, e a
próxima vez o grava de novo sem copiar (a cópia boa já foi feita). A anotação entra antes da escrita e só sai depois da leitura de volta igual.
"""
import os
import sys
from datetime import timedelta

import numpy as np

import imagem_v2 as I
from plano_v2 import ORDEM, confere_registro, definitivo_ate, plano_do_dia
from travas_v2 import ESCOLHAS_DIARIA, INICIO, ErroRotina, confere_destino, exigir_escolhas, exigir_historico, exigir_pode_gravar
from troca_v2 import correcoes_que_ficam, exigir_degrau, plano_da_troca

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gravacao'))
from juntar_mes_ee import PROJETO, _ms, caminho_diaria  # noqa: E402
from regras_conferencia import MAX_ATRASO_ERA5, MIN_DIAS_PREVISAO  # noqa: E402


def datas_ms(dia):
    return _ms(dia), _ms(dia + timedelta(days=1))                                       # TS-1


def _diferencas(a, b):
    """O que muda entre duas leituras (imagem, início, fim): propriedades, datas, bandas, inteiros e máscara."""
    if b is None:
        return ['não existe']
    (x, *dx), (y, *dy) = a, b
    out = [f'propriedade {k}' for k in sorted(set(x.props) | set(y.props)) if x.props.get(k) != y.props.get(k)]
    out += ['datas'] * (dx != dy) + ['nomes ou ordem das bandas'] * (list(x.bandas) != list(y.bandas))
    if out:
        return out
    for n, (tipo, m) in x.bandas.items():
        t2, m2 = y.bandas[n]
        if tipo != t2 or not np.array_equal(np.ma.getmaskarray(m), np.ma.getmaskarray(m2)) or not np.array_equal(np.ma.filled(m, 0), np.ma.filled(m2, 0)):
            out.append(f'banda {n}')
    return out


def guardar_copia(ee, dia, escolhas, mensais):
    """Copia o dia como está hoje e confere a cópia. Cópia de dia ERA5-Land ou definitivo não é sobrescrita."""
    exigir_pode_gravar([dia])
    exigir_historico(mensais)
    exigir_escolhas(escolhas, ESCOLHAS_DIARIA)
    de = caminho_diaria(dia.year, dia.month, dia.day)
    para = f'{PROJETO}/{escolhas["copia_dos_provisorios"].format(ano=dia.year)}/{de.rsplit("/", 1)[1]}'
    confere_destino(para)
    atual, velha = ee.ler(de), ee.ler(para)
    if velha is not None and not _diferencas(atual, velha):
        return para                                                                     # noite interrompida depois da cópia
    if velha is not None and velha[0].props.get('fonte') != 'provisoria_gfs':
        raise ErroRotina(f'{para}: já há uma cópia de {velha[0].props.get("fonte")!r} diferente do dia de hoje; não sobrescrevo')
    ee.copiar(de, para)
    ruim = _diferencas(atual, ee.ler(para))
    if ruim:
        raise ErroRotina(f'{para}: a cópia não ficou igual ao dia ({ruim[:3]}); o dia não foi trocado')
    return para


def gravar_um(ee, fonte, dia, qual, rodada, escolhas, grade, mensais, registro, correcoes=None):
    """Monta, copia o que houver, anota, grava e lê de volta. Devolve (dia, fonte, pixels com a mínima maior que a máxima)."""
    exigir_pode_gravar([dia])
    exigir_historico(mensais)
    if f'SAB_V2_{dia:%Y_%m}' in mensais:
        raise ErroRotina(f'{dia}: o mês já está na imagem mensal definitiva')
    exigir_escolhas(escolhas, ESCOLHAS_DIARIA)
    caminho, anotados = caminho_diaria(dia.year, dia.month, dia.day), registro.anotados()
    confere_destino(caminho)
    confere_registro(anotados)
    atual = ee.ler(caminho)
    # no dia anotado vale a fonte do registro: o que está lá não foi conferido
    tinha = anotados.get(dia, atual[0].props.get('fonte', 'sem fonte') if atual else None)
    if tinha is not None and tinha not in ORDEM:
        raise ErroRotina(f'{dia}: fonte gravada desconhecida: {tinha!r}; não sobrescrevo')
    if tinha is not None and ORDEM[tinha] > ORDEM[qual]:
        raise ErroRotina(f'{dia}: {qual} é uma fonte pior que a do dia ({tinha}); não sobrescrevo')
    campos = fonte.campos(dia, qual, rodada, escolhas, correcoes)
    img = I.montar_dia(campos, dia, qual, rodada, escolhas, **grade)                    # se não montar, nada foi tocado
    if dia in anotados:
        copia = 'a que já estava feita, se havia (o que estava no dia não foi conferido)'
    else:
        copia = guardar_copia(ee, dia, escolhas, mensais) if atual is not None else 'nenhuma (o dia não existia)'
    registro.anotar(dia, qual)
    if registro.anotados().get(dia) != qual:
        raise ErroRotina(f'{dia}: o registro não guardou a anotação de {qual}; o dia não foi gravado; cópia: {copia}')
    ee.gravar(caminho, img, *datas_ms(dia))
    ruim = _diferencas((img, *datas_ms(dia)), ee.ler(caminho))
    if ruim:
        raise ErroRotina(f'{caminho}: voltou diferente do que foi gravado ({ruim[:3]}); a rotina parou aqui; cópia: {copia}')
    registro.tirar(dia)
    return dia, qual, I.minima_maior(campos, grade['mascara'])


def conferir_periodo(gravados, hoje, definitivo, versao):
    """Depois da noite: buracos, alcance da previsão, atraso do ERA5-Land e versão (os limites são os da conferência semanal do SAB_V1)."""
    dias = {d for d in gravados if d > definitivo}
    if not dias:
        return ['nenhuma diária depois do último dia definitivo']
    primeiro, ultimo = max(INICIO, definitivo + timedelta(days=1)), max(dias)
    buracos = [d for d in (primeiro + timedelta(days=k) for k in range((ultimo - primeiro).days + 1)) if d not in dias]
    era5 = [d for d in dias if gravados[d]['fonte'] in ('provisoria_era5', 'definitiva')]
    outras = sorted({gravados[d]['versao'] for d in dias} - {versao})
    out = [f'{len(buracos)} dia(s) faltando (ex.: {buracos[0]})'] if buracos else []
    if ultimo < hoje + timedelta(days=MIN_DIAS_PREVISAO):
        out.append(f'a previsão vai só até {ultimo} (esperado: pelo menos {hoje + timedelta(days=MIN_DIAS_PREVISAO)})')
    if (hoje - max(era5, default=definitivo)).days > MAX_ATRASO_ERA5:
        out.append(f'último dia ERA5-Land = {max(era5, default=definitivo)} (mais de {MAX_ATRASO_ERA5} dias de atraso)')
    return out + ([f'dias com outra versão: {outras}'] if outras else [])


def rodar(ee, fonte, hoje, escolhas, grade, *, registro, degraus_2025, degrau_aceito=None, modo='ensaio'):
    """`degraus_2025`: o troca_v2.degrau_na_emenda de 31/12/2025, exigido antes de gravar qualquer dia de 2026 (REGRA_ANO_CORRENTE §2.2, PROPOSTA)."""
    exigir_escolhas(escolhas, ESCOLHAS_DIARIA)
    if modo not in ('ensaio', 'gravar'):
        raise ErroRotina(f'modo {modo!r}: só ensaio ou gravar')
    if modo == 'gravar':
        exigir_pode_gravar([])                                                          # antes de ler qualquer coisa
    inv = ee.inventario()
    exigir_historico(inv['mensais'])
    ate = definitivo_ate(inv['mensais'])
    plano = plano_do_dia(hoje, fonte.ultimo_era5(), fonte.rodadas_completas(), escolhas, ate, inv['diarias'], fonte.fotografados(), registro.anotados())
    if modo == 'ensaio':
        return {'modo': modo, 'plano': plano}
    de, fim = exigir_pode_gravar([])
    todas = sorted(plano['gravar'] + plano['trocar'], key=lambda x: x[0])
    tarefas = [x for x in todas if de <= x[0] <= fim]
    fora = [x[0] for x in todas if x not in tarefas]
    if any(d.year == 2026 for d, _, _ in tarefas):
        exigir_degrau(2025, degraus_2025, degrau_aceito)
    feitos = [gravar_um(ee, fonte, d, f, r, escolhas, grade, inv['mensais'], registro) for d, f, r in tarefas]
    problemas = conferir_periodo(ee.inventario()['diarias'], hoje, ate, escolhas['versao_dos_dias']) + [f'{d}: {motivo}' for d, motivo in plano['parar']]
    if fora:
        sem_conferir = [f'{d}' for d in fora if d in registro.anotados()]
        problemas.append(f'{len(fora)} dia(s) não gravados, fora da autorização ({de} a {fim}): o primeiro é {fora[0]}'
                         + (f'; entre eles, com gravação anterior não conferida: {", ".join(sem_conferir)}' if sem_conferir else ''))
    return {'modo': modo, 'plano': plano, 'feitos': feitos, 'problemas': problemas}


def trocar_ano(ee, fonte, ano, escolhas, grade, *, registro, correcoes, medidas, degraus, escolhas_a=None, degrau_aceito=None):
    """A troca de um ano fechado para a fonte definitiva, só depois do T-troca. Não faz parte da noite."""
    exigir_escolhas(escolhas, ESCOLHAS_DIARIA)
    exigir_pode_gravar([])
    inv = ee.inventario()
    exigir_historico(inv['mensais'])
    tarefas = plano_da_troca(ano, inv['diarias'], escolhas_a or {}, escolhas['ramos'], correcoes, medidas, degraus, registro.anotados(), degrau_aceito)
    exigir_pode_gravar([d for d, _, _ in tarefas])
    ficam = correcoes_que_ficam(correcoes, medidas)
    return [gravar_um(ee, fonte, d, f, r, escolhas, grade, inv['mensais'], registro, ficam) for d, f, r in tarefas]
