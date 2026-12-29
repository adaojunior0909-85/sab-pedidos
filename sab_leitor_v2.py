# [29/12/2026] Leitor do SAB_V2: transforma as imagens guardadas (mensais e diárias, inteiros de 16 bits) em uma imagem por dia com as
# 20 variáveis, para os pedidos. As 20 incluem o escoamento total (nº 547). Só leitura: não grava nada.
# AINDA NÃO ESTÁ LIGADO AOS PEDIDOS: nenhum programa o importa, fora o teste (testes/teste_sab_leitor_v2.py).
# A escala e o ausente vêm da TABELA única (pesquisa/sab_v2/decodificacao_v2.py); as regras do dia (limite da ETr, precipitação não
# escoada, amplitude, déficit, radiação impossível) vêm da colecao() do sab_pedido.py, a mesma dos pedidos.
# Como o sab_pedido lê o dia: `versao` = a fonte do dia (definitiva, provisoria_era5, provisoria_gfs) e `versao_algoritmo` = V2.0.
# ⚠ Nada daqui foi rodado no Earth Engine de verdade: o SAB_V2 ainda não existe.
import os
import sys

import numpy as np

import sab_pedido as sp

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pesquisa', 'sab_v2'))
from decodificacao_v2 import TABELA, ErroDecodificacao, Imagem, _confere  # noqa: E402
from juntar_mes_ee import _tipo_ee  # noqa: E402
from juntar_mes_v2 import ErroJuntar  # noqa: E402

COLECAO = f'projects/{sp.PROJETO}/assets/SAB_V2'          # CL-1: mensais SAB_V2_AAAA_MM e diárias SAB_V2_AAAA_MM_DD
# nome curto guardado -> banda que os pedidos usam
BANDAS = {'pr': 'pr_mm', 'mrros': 'runoff_sup_mm', 'mrrob': 'runoff_sub_mm', 'tasmax': 'tmax_C', 'tasmin': 'tmin_C',
          'tsl': 'tsolo_C', 'ts': 'tfolha_C', 'hurs': 'RH', 'u2': 'u2', 'rsds': 'rs', 'vpd': 'vpd', 'eto': 'et_potencial',
          'evspsbl': 'et_real', 'tran': 'transpiracao_mm', 'sm05': 'soil_moisture_0_5cm_m3_m3',
          'sm100': 'soil_moisture_0_100cm_m3_m3'}
# nomes das colunas no padrão do SAB_V2 (registro/PADRAO_NOMES_SAB_V2.md), pela banda, na ordem da tabela do padrão
_COLUNAS = [
    ('pr', 'Precipitacao_mm', 'pr_mm'), ('ce', 'Precipitacao_Nao_Escoada_mm', 'chuva_efetiva'),
    ('rsup', 'Escoamento_Superficial_mm', 'runoff_sup_mm'), ('rsub', 'Escoamento_Subsuperficial_mm', 'runoff_sub_mm'),
    ('rtot', 'Escoamento_Total_mm', 'runoff_total_mm'), ('tmax', 'Temperatura_Maxima_Ar_C', 'tmax_C'),
    ('tmin', 'Temperatura_Minima_Ar_C', 'tmin_C'), ('amp', 'Amplitude_Termica_Diaria_C', 'amplitude_diaria'),
    ('tsolo', 'Temperatura_Solo_0_7cm_C', 'tsolo_C'), ('tfolha', 'Temperatura_Superficie_C', 'tfolha_C'),
    ('ur', 'Umidade_Relativa_Ar_pct', 'RH'), ('vento', 'Velocidade_Vento_2m_m_s', 'u2'),
    ('rad', 'Radiacao_Solar_Global_MJ_m2_d', 'rs'), ('dpv', 'Deficit_Pressao_Vapor_kPa', 'vpd'),
    ('etp', 'Evapotranspiracao_Referencia_mm', 'et_potencial'), ('etr', 'Evapotranspiracao_Real_mm', 'et_real'),
    ('transp', 'Transpiracao_Vegetacao_mm', 'transpiracao_mm'), ('def', 'Deficit_Hidrico_mm', 'deficit_diario'),
    ('us5', 'Umidade_Volumetrica_Solo_0_5cm_m3_m3', 'soil_moisture_0_5cm_m3_m3'),
    ('us100', 'Umidade_Volumetrica_Solo_0_100cm_m3_m3', 'soil_moisture_0_100cm_m3_m3')]
_ANTES = {v[0]: v for v in sp.VARIAVEIS}
# código -> (coluna, banda, casas, grupo), como a sp.VARIAVEIS
VARIAVEIS_V2 = [(c, coluna, banda) + (_ANTES[c][3:] if c in _ANTES else _ANTES['rsub'][3:]) for c, coluna, banda in _COLUNAS]


def _dia(ee, img, d, fonte, versao, sufixo):
    """As 16 bandas de um dia, decodificadas. O valor reservado de ausente vira célula vazia."""
    partes = []
    for curto, banda in BANDAS.items():
        t = TABELA[curto]
        q = img.select([ee.String(curto + '_').cat(sufixo)], [banda])
        partes.append(q.multiply(t['escala']).add(t['desloc']).updateMask(q.neq(t['ausente'])))
    return ee.Image.cat(partes).toFloat().set('system:time_start', d.millis(), 'versao', versao, 'fonte_dia', fonte)


def conferir_codificacao(ee, ini, fim, colecao=COLECAO):
    """Antes de decodificar (contrato de 14/12, itens 2, 3 e 5): cada imagem do período tem de ter bandas inteiras de 16
    bits no tipo da TABELA, codificacao e escala_, desloc_ e units_ iguais às dela, e não estar decodificada. Senão,
    ErroDecodificacao. Lê só as propriedades e os tipos (getInfo), uma vez por imagem."""
    ids = sorted(ee.ImageCollection(colecao).filterDate(str(ini)[:8] + '01', fim).aggregate_array('system:index').getInfo())
    mensais = {i for i in ids if len(i) == len('SAB_V2_AAAA_MM')}
    for nome in ids:
        if nome not in mensais:                       # diária: fora do mês já juntado e dentro do período
            dia = nome[len('SAB_V2_'):].replace('_', '-')
            if nome[:14] in mensais or not str(ini)[:10] <= dia < str(fim)[:10]:
                continue
        info = ee.Image(f'{colecao}/{nome}').getInfo()
        try:
            espelho = {b['id']: (_tipo_ee(b['id'], b.get('data_type'), nome), np.zeros(1, _tipo_ee(b['id'], b.get('data_type'), nome)))
                       for b in info['bands']}
        except ErroJuntar as e:
            raise ErroDecodificacao(str(e)) from None
        props = {k: v for k, v in info['properties'].items() if not str(k).startswith('system:')}
        try:
            _confere(Imagem(id=nome, props=props, bandas=espelho))
        except ErroDecodificacao as e:
            raise ErroDecodificacao(f'{nome}: {e}') from None


def dias_v2(ee, ini, fim, colecao=COLECAO):
    """Uma imagem decodificada por dia em [ini, fim). Onde há a mensal, as diárias do mês são ignoradas.
    Não confere a codificação: quem confere é a colecao_v2."""
    primeiro_dia = str(ini)[:8] + '01'                    # a mensal do mês de `ini` começa antes dele
    todas = ee.ImageCollection(colecao).filterDate(primeiro_dia, fim).map(lambda i: i.set('n_id', ee.String(i.get('system:index')).length(),
                                                           'mes_id', ee.String(i.get('system:index')).slice(0, 14)))
    mensais = todas.filter(ee.Filter.eq('n_id', len('SAB_V2_AAAA_MM')))
    diarias = todas.filter(ee.Filter.eq('n_id', len('SAB_V2_AAAA_MM_DD'))).filter(
        ee.Filter.Not(ee.Filter.inList('mes_id', mensais.aggregate_array('system:index'))))

    def do_mes(m):
        m = ee.Image(m)
        primeiro = ee.Date(m.get('system:time_start'))
        n = primeiro.advance(1, 'month').difference(primeiro, 'day').round()

        def um(k):
            d = primeiro.advance(k, 'day')
            suf = d.format('YYYYMMdd')
            return _dia(ee, m, d, m.get(ee.String('fonte_').cat(suf)), m.get(ee.String('versao_').cat(suf)), suf)
        return ee.List.sequence(0, n.subtract(1)).map(um)

    def da_diaria(i):
        d = ee.Date(i.get('system:time_start'))
        return _dia(ee, i, d, i.get('fonte'), i.get('versao'), d.format('YYYYMMdd'))

    das_mensais = ee.ImageCollection.fromImages(mensais.toList(12000).map(do_mes).flatten())
    return das_mensais.merge(diarias.filterDate(ini, fim).map(da_diaria)).filterDate(ini, fim)


def colecao_v2(geom, ini, fim):
    """O mesmo que sp.colecao(geom, ini, fim), lendo o SAB_V2: serve a sp.linhas_diarias e sp.linhas_mensais."""
    ee = sp._ee()
    conferir_codificacao(ee, ini, fim)

    def completar(img):
        total = img.select('runoff_sup_mm').add(img.select('runoff_sub_mm')).rename('runoff_total_mm').toFloat()
        return img.addBands(total).set('versao', img.get('fonte_dia'), 'versao_algoritmo', img.get('versao'))

    return sp.colecao(geom, ini, fim, fonte=dias_v2(ee, ini, fim)).map(completar)
