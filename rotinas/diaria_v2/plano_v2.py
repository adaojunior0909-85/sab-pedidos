"""O plano do dia da rotina do SAB_V2: que dias são previsão, provisório ou definitivo, e quais gravar, trocar ou deixar. Só contas de
data, sem Earth Engine, sem rede e sem gravar.

Regras (registro/REGRA_ANO_CORRENTE_SAB_V2.md §2.1; pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md l.176-179):
  - cada dia fica com a melhor fonte que já existe: 'definitiva' > 'provisoria_era5' > 'provisoria_gfs';
  - a previsão vai do dia seguinte ao último do ERA5-Land até hoje + 15; a rodada 00Z de cada dia é a do motor (fim_horizonte, prazo_L
    e rodada_para_dia do 05b_motor_sab_v1_7_GRAVACAO.py, l.1032-1072, escritas aqui de novo com datas no lugar de milissegundos);
  - a previsão só é sobrescrita depois de guardada nos pontos de conferência (D37 l.178-179);
  - o dia de previsão é refeito toda noite, também com a mesma rodada: o estado do solo muda quando chega ERA5-Land (nº 391, v18_diario.py).
  - o dia anotado (gravação que não foi conferida, diaria_v2.gravar_um) é gravado de novo, seja o que for que esteja lá.
Leituras declaradas (⚠): dia com outra versão ou fonte desconhecida não é tocado; trocar de versão é decisão à parte (VR-1). Dia ERA5-Land gravado em
outro ramo, ou com outra escolha que muda os valores (`escolhas_provisorio`), também não: falta a regra da cópia e da versão.
Dia anotado que ia receber uma fonte melhor que a da noite (o definitivo) não é refeito aqui.
"""
import calendar
from datetime import date, timedelta

from travas_v2 import INICIO, ErroRotina, escolhas_do_provisorio, pede_reavaliacao

ORDEM = {'provisoria_gfs': 1, 'provisoria_era5': 2, 'definitiva': 3}
HORIZONTE_DIAS, PRAZO_MAX = 15, 16


def prazo(dia, rodada):
    """Prazo do motor: o dia da rodada 00Z é o prazo 1."""
    return (dia - rodada).days + 1


def fim_da_previsao(hoje, referencia):
    return min(hoje, referencia) + timedelta(days=HORIZONTE_DIAS)


def rodada_do_dia(dia, completas):
    """A rodada 00Z do dia: a mais nova que não passa do dia e ainda o cobre (prazo até 16); None se não houver."""
    servem = [r for r in completas if r <= dia and prazo(dia, r) <= PRAZO_MAX]
    return max(servem) if servem else None


def confere_registro(anotados):
    ruins = {d: f for d, f in anotados.items() if f not in ORDEM}
    if ruins:
        raise ErroRotina(f'registro das gravações não conferidas com fonte desconhecida: {[f"{d}: {f!r}" for d, f in sorted(ruins.items())[:3]]}')


def definitivo_ate(mensais):
    """Último dia da sequência, sem buraco desde janeiro de 1961, dos meses já em imagem mensal (todos os dias definitivos, 16/12 ~05h06).
    Com um mês mensal depois de um buraco, para: a noite gravaria ERA5-Land num mês que já é definitivo."""
    ano, mes, fim = 1961, 1, None
    while f'SAB_V2_{ano:04d}_{mes:02d}' in mensais:
        fim = date(ano, mes, calendar.monthrange(ano, mes)[1])
        ano, mes = ano + mes // 12, mes % 12 + 1
    if fim is None:
        raise ErroRotina('o SAB_V2 ainda não tem o histórico: nenhuma imagem mensal desde janeiro de 1961')
    depois = sorted(m for m in mensais if m > f'SAB_V2_{fim:%Y_%m}')
    if depois:
        raise ErroRotina(f'{depois[0]} já é mensal, mas falta um mês antes dela: junte os meses em ordem')
    return fim


def plano_do_dia(hoje, ultimo_era5, rodadas, escolhas, definitivo_ate, gravados, fotografados, anotados):
    """`rodadas`: datas das 00Z completas; `gravados`: {dia: {'fonte', 'versao', 'ramo_b', 'escolhas_provisorio'}} das diárias do SAB_V2;
    `fotografados`: dias cuja previsão em vigor já está guardada nos pontos; `anotados`: {dia: fonte} das gravações ainda não conferidas.
    Devolve {'gravar' e 'trocar': [(dia, fonte, rodada)], 'manter': [dia], 'parar': [(dia, motivo)]}."""
    if ultimo_era5 > hoje or any(r > hoje for r in rodadas):
        raise ErroRotina(f'ERA5-Land até {ultimo_era5} ou rodada do GFS depois de hoje ({hoje}): confira as datas')
    confere_registro(anotados)
    saida = {'gravar': [], 'trocar': [], 'manter': [], 'parar': []}
    if rodadas:
        fim = max(ultimo_era5, fim_da_previsao(hoje, max(rodadas)))
    else:
        fim = ultimo_era5
        saida['parar'].append((ultimo_era5 + timedelta(days=1), 'nenhuma rodada 00Z completa do GFS: sem previsão nesta noite'))
    versao, ramo_b = escolhas['versao_dos_dias'], {c for c, r in escolhas['ramos'].items() if r == 'B'}
    dia = inicio = max(INICIO, definitivo_ate + timedelta(days=1))
    while dia <= fim:
        fonte = 'provisoria_era5' if dia <= ultimo_era5 else 'provisoria_gfs'
        rodada = rodada_do_dia(dia, rodadas) if fonte == 'provisoria_gfs' else None
        tem = None if dia in anotados else gravados.get(dia)                        # o que está lá não vale: grava de novo
        if ORDEM[anotados.get(dia, fonte)] > ORDEM[fonte]:
            saida['parar'].append((dia, f'gravação de {anotados[dia]} não conferida, e esta noite só tem {fonte}: refaça a gravação que falhou'))
        elif tem and tem['fonte'] not in ORDEM:
            saida['parar'].append((dia, f'fonte gravada desconhecida: {tem["fonte"]!r}'))
        elif tem and tem['versao'] != versao:
            saida['parar'].append((dia, f'versão gravada {tem["versao"]!r}, a rotina grava {versao!r}: trocar de versão é decisão à parte'))
        elif tem and tem['fonte'] == 'provisoria_era5' and set(filter(None, tem['ramo_b'].split(','))) != ramo_b:
            saida['parar'].append((dia, f'gravado com o ramo B em {tem["ramo_b"] or "nenhuma variável"}, diferente do ramo escolhido: a troca não está escrita'))
        elif tem and tem['fonte'] == 'provisoria_era5' and tem['escolhas_provisorio'] != escolhas_do_provisorio(dia, escolhas):
            saida['parar'].append((dia, f'gravado com outras escolhas ({tem["escolhas_provisorio"] or "o dia não diz quais"}): a troca não está escrita'))
        elif tem and (ORDEM[tem['fonte']] > ORDEM[fonte] or tem['fonte'] == fonte == 'provisoria_era5'):
            saida['manter'].append(dia)
        elif fonte == 'provisoria_gfs' and rodada is None:
            saida['parar'].append((dia, 'nenhuma rodada 00Z completa do GFS cobre o dia'))
        elif pede_reavaliacao(dia, escolhas):
            saida['parar'].append((dia, 'ramo B ou tabela de 2026 depois de 2027: pede a reavaliação de janeiro de 2028 (D38, Emenda 10, item 7)'))
        elif not tem:
            saida['gravar'].append((dia, fonte, rodada))
        elif dia not in fotografados:                                              # só chega aqui o dia que hoje é previsão
            saida['parar'].append((dia, 'previsão sem fotografia guardada nos pontos: não sobrescrevo (D37, emenda 3, item 2)'))
        else:
            saida['trocar'].append((dia, fonte, rodada))
        dia += timedelta(days=1)
    saida['parar'] += [(d, f'gravação de {f} não conferida, fora do período desta noite') for d, f in sorted(anotados.items()) if not inicio <= d <= fim]
    return saida

