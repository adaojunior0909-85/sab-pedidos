"""[28/12/2026] As medidas da parte B da comparação SAB_V1 × SAB_V2 (PROTOCOLO_COMPARACAO_V1_V2.md, §4 e §5): monta as unidades que o comparacao_v1_v2_d39.parte_b compara.
Escoamento total contra a vazão dos rios, evapotranspiração real contra o balanço das bacias e umidade volumétrica do solo de 0 a 5 cm contra o SMAP L3. Escrito antes de
qualquer número do SAB_V2. Nenhuma margem, classe, métrica ou período muda.

Regras (MB-1 a MB-7), para a nota do protocolo:
  MB-1 vazão do mês: como está guardada no repositório. 1961 a 2018 (CAMELS-BR): só mês com 25 dias observados ou mais. 2019 a 2025 (ANA): a média mensal publicada, a
       consistida quando existe; o serviço não diz quantos dias ela tem;
  MB-2 mês do SAB na bacia: o pixel vale se V1 e V2 têm todos os dias do mês nas bandas da conta; a bacia vale com 90% ou mais do peso, e a média é dos
       mesmos pixels nos dois, com os pesos refeitos; senão, o mês sai dos dois. ⚠ Escolha nova: nenhum protocolo fixa a cobertura espacial; e pede todos os dias do mês, mais do
       que os 90% dos dias da emenda 11 do D37;
  MB-3 mínimo por unidade e período: 36 meses no escoamento (D12, V4, e D37), 3 anos hidrológicos na evapotranspiração real (T3 do D37) e 100 dias no solo (U2 do D37); abaixo
       disso, a unidade sai do período. ⚠ No D37, o teste de 2020–2025 aceitava 1 ano; aqui são 3, porque num ano só a água guardada na bacia pesa no balanço;
  MB-4 ano hidrológico: outubro a setembro, com os 12 meses, levado para o ano em que termina (D14 e D37): 1961–1979 começa em 1961/62; 1981–2018, em 1980/81; 2020–2025, em
       2019/20. O balanço é a precipitação do SAB_V1 menos a vazão, nos dois lados; com a do SAB_V2 e o GLEAM (até 2018), só leitura. O ano com balanço de 0 ou menos sai (D14).
       ⚠ O §4 do
       protocolo põe o MOD16 ao lado; o dado por bacia não está no repositório, e ele fica fora (só leitura, não muda decisão);
  MB-5 bacias: as 512 de avaliação do CAMELS-BR, as mesmas do R2A; as da metade de ajuste do R2A (agua_solo_v2.metades) saem só como leitura no escoamento;
  MB-6 região, clima e bloco da bacia: os do posto dela; se ele cai fora da máscara, os do pixel da máscara mais perto. ⚠ Escolha nova: no D37, a
       região era a do pluviômetro da ANA mais perto, e o clima, o do estratos.py na coordenada do posto;
  MB-7 solo: as 7.841 células de 3 × 3 pixels do D37 (U_celulas.csv), com a região e o clima de lá; por dia, a média dos pixels em que V1, V2 e SMAP L3 da manhã têm valor, com
       5 dos 9 ou mais; de 31/03/2015 a 31/12/2025. O SMAP L3 entra sem filtro de qualidade, como no D13 e no D37. O SMAP L4 e o ERA5-Land (0 a 7 cm) saem ao lado, nos mesmos
       pixels e dias. ⚠ No D37, cada fonte tinha a média dos seus próprios pixels; aqui os pixels são os comuns às três. Valor de satélite ou de modelo fora de −0,5 a 1 m³/m³ sai.
Teste: teste_medidas_b_d39.py."""
import calendar
import csv
import os
from datetime import date, timedelta

import numpy as np

import comparacao_v1_v2_d39 as C
import grade_d39 as GR
import mapas_r2a_d39 as R

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
D12 = os.path.join(PESQ, 'dados', 'camels_d12')
VAZAO = ((os.path.join(D12, 'vazao_mensal_1961_1979.csv.gz'), 'q_obs_mm', 1960, 1979), (os.path.join(D12, 'vazao_mensal.csv.gz'), 'q_obs_mm', 1980, 2018),
         (os.path.join(D12, 'vazao_ana_2019_2025.csv.gz'), 'q_v4_mm', 2019, 2025))
GLEAM = os.path.join(D12, 'et_gleam_mensal.csv.gz')
CELULAS = os.path.join(PESQ, 'resultados_d37', 'U_celulas.csv')
COBERTURA, MIN_PIXELS, LADO = 0.9, 5, 3
MINIMO = {'escoamento total': 36, 'evapotranspiração real': 3, 'umidade volumétrica do solo 0–5 cm': 100}
INICIO_SMAP, FIM_SMAP = date(2015, 3, 31), date(2025, 12, 31)
SOLO = ('v1', 'v2', 'smap3', 'smap4', 'era5')
ESCALA, SEM = 1e4, -32768                                                              # umidade guardada em passos de 0,0001 m³/m³


class ErroMedidas(ValueError):
    pass


# ------------------------------------------------------------------------------------------------ as medidas guardadas
def ler_mensal(caminho, coluna, a0=0, a1=9999):
    """{(bacia, ano, mês): mm no mês}. ErroMedidas se o mesmo mês vier duas vezes."""
    out = {}
    with R._abre(caminho) as f:
        for x in csv.DictReader(f):
            k = (x['id'], int(x['ano']), int(x['mes']))
            if a0 <= k[1] <= a1 and x[coluna] != '':
                if k in out:
                    raise ErroMedidas(f'{os.path.basename(caminho)}: {k} duas vezes')
                out[k] = float(x[coluna])
    return out


def ler_vazao(arquivos=VAZAO):
    out = {}
    for arq in arquivos:
        out.update(ler_mensal(*arq))
    return out


def postos(tabela, mascara, regiao, clima, regras):
    """{bacia: {'lat', 'lon', 'região', 'clima'}} pelo posto (MB-6)."""
    pix = np.argwhere(mascara)
    la, lo = GR.centros(pix, regras)
    out = {}
    with R._abre(tabela) as f:
        for x in csv.DictReader(f):
            a, b = float(x['gauge_lat']), float(x['gauge_lon'])
            p = tuple(pix[np.argmin((la - a) ** 2 + ((lo - b) * np.cos(np.radians(a))) ** 2)])
            out[x['gauge_id']] = {'lat': a, 'lon': b, 'região': regiao[p], 'clima': clima[p]}
    return out


# ------------------------------------------------------------------------------------------------ bacias
def bacias_por_mes(tot, bacias, regras):
    """{bacia: {'q_v1', 'q_v2', 'et_v1', 'et_v2', 'pr_v1', 'pr_v2'}} em mm no mês, NaN no mês que não vale (MB-2). `tot`: o MENSAIS_PARTE_B.npz da montagem."""
    meses, pix = np.asarray(tot['meses'], int), np.asarray(tot['pixels'], int)
    nl, nc = regras['pixel']['linhas'], regras['pixel']['colunas']
    onde = np.full(nl * nc, -1)
    onde[pix[:, 0] * nc + pix[:, 1]] = np.arange(len(pix))
    dias = np.array([calendar.monthrange(a, m)[1] for a, m in meses])[:, None]
    grupos = {'q': ('mrros', 'mrrob'), 'et': ('evspsbl', 'pr')}
    vale = {g: np.all([tot[f'n_{v}_{b}'] == dias for v in ('v1', 'v2') for b in bs], axis=0) for g, bs in grupos.items()}
    campo = {f'{g}_{v}': sum(np.asarray(tot[f'{v}_{b}'], float) for b in bs) for g, bs in (('q', grupos['q']), ('et', ('evspsbl',)), ('pr', ('pr',))) for v in ('v1', 'v2')}
    out = {}
    for i, geometria in bacias:
        p, f = R.fracao_dos_pixels(geometria, regras)
        if not len(p):
            raise ErroMedidas(f'bacia fora da grade: {i}')
        k = onde[p]
        peso, k = f[k >= 0] / f.sum(), k[k >= 0]                                       # o que cai fora da máscara conta como peso perdido
        out[i] = {}
        for nome, x in campo.items():
            w = peso * vale['q' if nome[0] == 'q' else 'et'][:, k]
            soma = w.sum(axis=1)
            tem = soma >= COBERTURA - 1e-9
            v = np.full(len(meses), np.nan)
            v[tem] = np.where(w[tem] > 0, w[tem] * x[:, k][tem], 0).sum(axis=1) / soma[tem]
            out[i][nome] = v
    return out


def _com_minimo(u, variavel):
    """Tira do período a unidade com menos pares que o mínimo (MB-3)."""
    anos = np.array([date.fromordinal(int(d)).year for d in u['datas']])

    def limpa(obs):
        obs = np.array(obs, float)
        ok = np.isfinite(obs) & np.isfinite(u['v1']) & np.isfinite(u['v2'])
        for periodo in C.MEDIDAS_B[variavel][1]:
            a0, a1 = (int(x) for x in periodo.split('–'))
            q = (anos >= a0) & (anos <= a1)
            if (ok & q).sum() < MINIMO[variavel]:
                obs[q] = np.nan
        return obs
    return dict(u, obs=limpa(u['obs']), **({'obs_leitura': {k: limpa(v) for k, v in u['obs_leitura'].items()}} if 'obs_leitura' in u else {}))


def _serie(medida, i, meses):
    return np.array([medida.get((i, int(a), int(m)), np.nan) for a, m in meses])


def unidades_escoamento(por_mes, meses, vazao, info, ajuste):
    datas = [date(int(a), int(m), 1).toordinal() for a, m in meses]
    return [_com_minimo({'id': i, **info[i], 'datas': datas, 'obs': _serie(vazao, i, meses), 'v1': x['q_v1'], 'v2': x['q_v2'], 'ajuste_r2a': i in ajuste}, 'escoamento total')
            for i, x in por_mes.items()]


def anos_hidrologicos(meses, valores):
    """({ano em que termina: total de outubro a setembro}), só com os 12 meses (MB-4)."""
    soma, n = {}, {}
    for (a, m), v in zip(meses, valores):
        h = int(a) + (m >= 10)
        if np.isfinite(v):
            soma[h], n[h] = soma.get(h, 0.0) + float(v), n.get(h, 0) + 1
    return {h: s for h, s in soma.items() if n[h] == 12}


def unidades_evapotranspiracao(por_mes, meses, vazao, gleam, info):
    out = []
    for i, x in por_mes.items():
        q, g = _serie(vazao, i, meses), _serie(gleam, i, meses)
        h = {k: anos_hidrologicos(meses, v) for k, v in {**{c: x[c] for c in ('et_v1', 'et_v2')}, 'b1': x['pr_v1'] - q, 'b2': x['pr_v2'] - q, 'gleam': g}.items()}
        anos = sorted(set(h['et_v1']) & set(h['et_v2']))
        do = lambda c: np.array([h[c].get(a, np.nan) for a in anos])                    # noqa: E731, B023
        so_positivo = lambda v: np.where(v > 0, v, np.nan)                              # noqa: E731
        out.append(_com_minimo({'id': i, **info[i], 'datas': [date(a, 9, 30).toordinal() for a in anos], 'obs': so_positivo(do('b1')), 'v1': do('et_v1'), 'v2': do('et_v2'),
                                'obs_leitura': {'balanço com a precipitação do SAB_V2': so_positivo(do('b2')), 'GLEAM': do('gleam')}}, 'evapotranspiração real'))
    return out


# ------------------------------------------------------------------------------------------------ solo
def celulas(mascara, regras, caminho=CELULAS):
    """({'id', 'lat', 'lon', 'região', 'clima'} por célula, células × 9: a posição de cada pixel no vetor da máscara, ou −1)."""
    rp = regras['pixel']
    passo, norte, oeste = float(rp['passo']), float(rp['origem_norte']), float(rp['origem_oeste'])
    onde = np.full(mascara.shape, -1)
    onde[mascara] = np.arange(int(mascara.sum()))
    info, idx = [], []
    with R._abre(caminho) as f:
        for x in csv.DictReader(f):
            la, lo = float(x['lat']), float(x['lon'])
            l, c = (norte - la) / passo - LADO / 2, (lo - oeste) / passo - LADO / 2     # noqa: E741
            l0, c0 = round(l), round(c)
            if max(abs(l - l0), abs(c - c0)) > 0.05:
                raise ErroMedidas(f'célula {x["id"]}: não cai nos pixels da grade do V2 ({l:.3f}, {c:.3f})')
            info.append({'id': int(x['id']), 'lat': la, 'lon': lo, 'região': x['regiao'], 'clima': x['clima']})
            idx.append([onde[i, j] if 0 <= i < onde.shape[0] and 0 <= j < onde.shape[1] else -1 for i in range(l0, l0 + LADO) for j in range(c0, c0 + LADO)])
    return info, np.array(idx, int)


def solo_do_dia(v1, v2, medidas, idx):
    """células × 5 (SOLO), int16 em 0,0001 m³/m³; SEM onde não vale (MB-7). `v1` e `v2`: a umidade do dia no vetor da máscara; `medidas`: {'smap3', 'smap4', 'era5'} idem."""
    x = np.stack([np.append(np.asarray(v, float), np.nan)[idx] for v in (v1, v2, *(medidas[k] for k in SOLO[2:]))], axis=2)          # célula × 9 × 5; −1 é o NaN do fim
    x[:, :, 2:][~((x[:, :, 2:] > -0.5) & (x[:, :, 2:] <= 1))] = np.nan
    if np.nanmax(np.abs(x[:, :, :2]), initial=0) > 1:
        raise ErroMedidas('umidade do solo do SAB fora de 0 a 1 m³/m³')
    x[~np.isfinite(x[:, :, :3]).all(axis=2)] = np.nan
    n = np.isfinite(x).sum(axis=1)
    m = np.where(n >= MIN_PIXELS, np.nansum(x, axis=1) / np.maximum(n, 1), np.nan)
    return np.where(np.isfinite(m), np.round(np.nan_to_num(m) * ESCALA), SEM).astype(np.int16)


def unidades_solo(datas, solo, info):
    """`solo`: dias × células × 5, como o solo_do_dia."""
    solo, out = np.asarray(solo), []
    for k, c in enumerate(info):
        s = np.where(solo[:, k] == SEM, np.nan, solo[:, k] / ESCALA)
        out.append(_com_minimo({**c, 'datas': datas, 'obs': s[:, 2], 'v1': s[:, 0], 'v2': s[:, 1], 'obs_leitura': {'SMAP L4': s[:, 3], 'ERA5-Land': s[:, 4]}},
                               'umidade volumétrica do solo 0–5 cm'))
    return out


def leitor_do_solo(agua):
    """data → {'smap3', 'smap4', 'era5'} na grade, ou None fora do período. Lê o Earth Engine (só leitura), pelo `_pixels` do agua_solo_v2; as coleções são as do D13."""
    ee = agua.ee

    def le(d):
        if not INICIO_SMAP <= d <= FIM_SMAP:
            return None
        ini, fim = d.isoformat(), (d + timedelta(days=1)).isoformat()

        def media(colecao, banda):
            c = ee.ImageCollection(colecao).filterDate(ini, fim).select([banda])
            return ee.Image(ee.Algorithms.If(c.size().gt(0), c.mean(), ee.Image.constant(0).selfMask())).rename(['x'])
        img = ee.Image.cat([media('NASA/SMAP/SPL3SMP_E/006', 'soil_moisture_am'), media('NASA/SMAP/SPL4SMGP/008', 'sm_surface'),
                            media('ECMWF/ERA5_LAND/DAILY_AGGR', 'volumetric_soil_water_layer_1')])
        return agua._pixels(img, SOLO[2:])
    return le


# ------------------------------------------------------------------------------------------------ tudo
def comparacao_b(tot, bacias, tabela, ajuste, mascara, regiao, clima, regras, vazao=None, gleam=None, solo=None, info_solo=None):
    """(linhas da parte B das três variáveis, contagem de unidades). `ajuste`: as bacias da metade de ajuste do R2A; `solo`: (datas, dias × células × 5)."""
    meses, info = [tuple(int(v) for v in x) for x in tot['meses']], postos(tabela, mascara, regiao, clima, regras)
    por_mes = bacias_por_mes(tot, bacias, regras)
    vazao, gleam = ler_vazao() if vazao is None else vazao, ler_mensal(GLEAM, 'et_gleam_mm') if gleam is None else gleam
    grupos = {'escoamento total': unidades_escoamento(por_mes, meses, vazao, info, set(ajuste)),
              'evapotranspiração real': unidades_evapotranspiracao(por_mes, meses, vazao, gleam, info)}
    if solo is not None:
        grupos['umidade volumétrica do solo 0–5 cm'] = unidades_solo(*solo, info_solo)
    linhas, conta = [], []
    for variavel, us in grupos.items():
        linhas += C.parte_b(variavel, us)
        for periodo in C.MEDIDAS_B[variavel][1]:
            a0, a1 = (int(x) for x in periodo.split('–'))
            tem, no_ajuste = 0, 0
            for u in us:
                anos = np.array([date.fromordinal(int(d)).year for d in u['datas']], int)
                vale = bool((np.isfinite(u['obs']) & (anos >= a0) & (anos <= a1)).any())
                tem, no_ajuste = tem + (vale and not u.get('ajuste_r2a')), no_ajuste + (vale and bool(u.get('ajuste_r2a')))
            conta.append({'variável': variavel, 'período': periodo, 'unidades': len(us), 'com o mínimo, decidem': tem, 'com o mínimo, de ajuste do R2A': no_ajuste,
                          'mínimo': MINIMO[variavel]})
    return linhas, conta
