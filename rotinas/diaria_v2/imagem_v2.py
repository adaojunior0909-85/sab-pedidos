"""Um dia de campos em ponto flutuante → a imagem diária SAB_V2_AAAA_MM_DD (16 bandas em inteiro de 16 bits), com fonte, versão e avisos.

Regras: a forma da diária (16/12 ~05h06 e ~07h26) e a FD-1; déficit de pressão de vapor e evapotranspiração de referência refeitos pela
FAO-56 (decisão de 21/12 15:22:28 UTC, item (b): "e na gravação de 2026"); evapotranspiração real cortada na de referência entregue, já no
passo gravado, e a transpiração na real (o corte de 2026 do motor e a conta do E-1); as 16 bandas vazias fora da máscara do Brasil (nº 456); a
conferência dos valores fisicamente impossíveis (nº 464), que para o dia sem corrigir nada; o aviso de 2027 (D38, Emenda 10, itens 5 e 6).
A codificação é a do montagem_v2.codificar_dia, sem mudar nada lá.
Leituras declaradas (⚠):
  ⚠ o codificar_dia só aceita 1961 a 2025: o dia é codificado com o ano 2024 (bissexto) e volta com a data certa nos nomes. A data só entra nos
    nomes. Quando a montagem_v2 aceitar anos depois de 2025, esta volta sai;
  ⚠ o nome das propriedades a mais (aviso_provisorio, escolhas_provisorio, ramo_b, rodada_gfs) não está decidido. Só os dias provisórios as
    levam: o definitivo sai só com as da FD-1, porque a junção do mês recusa qualquer outra;
  ⚠ em 2027, o texto da Emenda 10 sai com a precipitação no ramo B ou com o fator ainda da tabela de 2026; as outras variáveis do ramo B têm texto próprio;
  ⚠ o aviso é do dia inteiro: não diz quais são os pontos pendentes do D39 §5;
  ⚠ a mínima maior que a máxima só é contada (não há regra para o provisório; no histórico, a regra é a do nº 408).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'pesquisa', 'sab_v2'))
import montagem_v2 as M  # noqa: E402
from decodificacao_v2 import TABELA, Imagem  # noqa: E402
from grade_d39 import derivadas  # noqa: E402
from travas_v2 import ErroRotina, escolhas_do_provisorio, pede_reavaliacao  # noqa: E402

BANDAS_GRADE = M.BANDAS_GRADE
AVISO_2027 = 'Dias de 2027: provisório do SAB_V2, calibrado com a tabela de 2026 (BR-DWGD 2021–2025); será trocado pelo definitivo.'


def _avisos(dia, fonte, rodada, escolhas):
    """Propriedades a mais do dia provisório; o definitivo não tem nenhuma."""
    if fonte == 'definitiva':
        return {}
    ramos = escolhas['ramos']
    if set(ramos) != set(BANDAS_GRADE) or set(ramos.values()) - {'A', 'B'}:
        raise ErroRotina(f'ramos: diga A ou B para cada uma de {BANDAS_GRADE}')
    b, textos, props = [c for c in BANDAS_GRADE if ramos[c] == 'B'], [], {'escolhas_provisorio': escolhas_do_provisorio(dia, escolhas)}
    if pede_reavaliacao(dia, escolhas):
        raise ErroRotina(f'{dia}: ramo B ou tabela de 2026 depois de 2027 pede a reavaliação de janeiro de 2028 (D38, Emenda 10, item 7)')
    if b:
        props['ramo_b'] = ','.join(b)
    if dia.year == 2026:
        textos += [escolhas['aviso_2026']] * bool(b)
    elif dia.year == 2027:
        textos += [AVISO_2027] * ('pr' in b or escolhas['fator_da_precipitacao'] != 'refeito') + [escolhas['aviso_2027_outras']] * bool(set(b) - {'pr'})
    if fonte == 'provisoria_gfs':
        textos.append(escolhas['aviso_da_previsao'])
        props['rodada_gfs'] = rodada.isoformat()
    if textos:
        props['aviso_provisorio'] = ' '.join(textos)
    return props


def minima_maior(campos, mascara):
    """Pixels do Brasil com a temperatura mínima do ar maior que a máxima: só a contagem."""
    return int((np.asarray(campos['tasmin'], float) > np.asarray(campos['tasmax'], float))[mascara].sum())


def montar_dia(campos, dia, fonte, rodada, escolhas, latitude, altitude, mascara):
    """`campos` {curto: matriz float, NaN = sem dado}, já calibrados; `latitude`, `altitude` e `mascara` (True = Brasil) na forma da grade."""
    if set(campos) != set(TABELA):
        raise ErroRotina(f'{dia}: bandas diferentes das 16: {sorted(set(campos) ^ set(TABELA))}')
    v = {c: np.where(mascara, np.asarray(x, float), np.nan) for c, x in campos.items()}
    vpd, eto = derivadas(*(v[c] for c in ('tasmax', 'tasmin', 'hurs', 'u2', 'rsds')), latitude, altitude, dia.timetuple().tm_yday)
    v['vpd'], v['eto'] = np.maximum(vpd, 0), np.maximum(eto, 0)
    passo = TABELA['eto']['escala']
    v['evspsbl'] = np.where(np.isnan(v['eto']), v['evspsbl'], np.minimum(v['evspsbl'], M._arredonda(v['eto'] / passo) * passo))
    v['tran'] = np.where(np.isnan(v['evspsbl']), v['tran'], np.minimum(v['tran'], np.maximum(v['evspsbl'], 0)))
    ruins = [f'{M.LIMITES_FISICOS[c][0]} em {int(r.sum())} pixel(s), de {x[r].min():g} a {x[r].max():g} {TABELA[c]["units"]} (aceito: {M.LIMITES_FISICOS[c][3]})'
             for c, (r, x) in M.fora_dos_limites(v).items() if r.any()]
    if ruins:
        raise ErroRotina(f'{dia}: valores fisicamente impossíveis (nada foi corrigido nem gravado): ' + '; '.join(ruins))
    try:
        i = M.codificar_dia(v, dia.replace(year=2024), fonte, escolhas['versao_dos_dias'], np.shape(mascara))
    except M.ErroMontagem as e:
        raise ErroRotina(f'{dia}: {str(e).replace("2024-", f"{dia.year}-")}') from None
    return Imagem(id=f'SAB_V2_{dia:%Y_%m_%d}', props={**i.props, **_avisos(dia, fonte, rodada, escolhas)},
                  bandas={f'{n.split("_")[0]}_{dia:%Y%m%d}': b for n, b in i.bandas.items()})
