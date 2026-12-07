# D37 M1 (pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md, emendas 2, 4 e 5): SAB × estações AUTOMÁTICAS do INMET,
# 2000–2026, TODAS as variáveis que elas medem: temperatura máxima e mínima do ar, umidade relativa do ar, déficit de
# pressão de vapor, radiação solar, velocidade do vento a 2 m, evapotranspiração de referência (FAO-56 com os dados da
# estação) e precipitação. As variáveis (fora a precipitação, que é o P1) não mudam no SAB_V2: o M1 diz **como estão**
# (selo de confiança) e serve de base para o D10. Só leitura.
#   dados:   ZIPs anuais do INMET (Drive do responsável, pelo link) → diário por estação (regras do D6; precipitação de 12
#            a 12 UTC como no D24) → grandes/d37_m1/estacoes/<ano>.csv.gz (artefato; retomável, código 3)
#   extrair: SAB nas 8 variáveis no pixel de cada estação (centro do pixel, grade do SAB), um pedido por vez
#            → grandes/d37_m1/sab/<ano>_<lote>.npz
#   analise: medidas (emenda 4: controle de qualidade, deslocamento do dia por base e período, r das anomalias, KGE,
#            estações do ano, altitude, litoral, IC por blocos) → pesquisa/resultados_d37/M1.md, M1_medidas.csv
#     python pesquisa/sab_v2/d37_m1.py dados | extrair | analise        (D37M1_SINTETICO=1: só o teste sintético)
import glob
import os
import shutil
import subprocess
import sys
import time
import zipfile

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (RAIZ, PESQ, AQUI, os.path.join(PESQ, 'chuva'), os.path.join(PESQ, 'solo')):
    sys.path.insert(0, p)
import d37_aprovacao as D37  # noqa: E402

GRANDES = os.path.join(RAIZ, 'grandes', 'd37_m1')
SAIDA = os.path.join(PESQ, 'resultados_d37')
VARS = {'tmax_C': 'tmax', 'tmin_C': 'tmin', 'RH': 'ur', 'vpd': 'vpd', 'rs': 'rs', 'u2': 'u2', 'et_potencial': 'eto',
        'pr_mm': 'chuva'}
NOME = {'tmax': ('temperatura máxima do ar', '°C'), 'tmin': ('temperatura mínima do ar', '°C'),
        'ur': ('umidade relativa do ar', '%'), 'vpd': ('déficit de pressão de vapor', 'kPa'),
        'rs': ('radiação solar', 'MJ/m²/dia'), 'u2': ('velocidade do vento a 2 m', 'm/s'),
        'eto': ('evapotranspiração de referência', 'mm/dia'), 'chuva': ('precipitação', 'mm/dia'),
        'ea': ('pressão de vapor real do ar', 'kPa')}
REL = ('chuva', 'eto', 'rs', 'u2')                           # viés também em %
# controle de qualidade (emenda 4, item 9): faixas físicas
FAIXA = {'tmax': (-15, 50), 'tmin': (-15, 50), 'ur': (0.01, 100), 'vpd': (0, 10), 'rs': (0, 45), 'u2': (0, 30),
         'eto': (0, 15), 'chuva': (0, 500), 'ea': (0.05, 5)}
PERIODOS = {'2000–2012': (2000, 2012), '2013–2025': (2013, 2025), '2026': (2026, 2026), '2000–2026': (2000, 2026)}
# Emenda 12 (07/12/2026): 2026 ainda parcial (o ano fecha em janeiro de 2027); para comparar 2026 com o passado sem
# misturar estação do ano, o histórico também é medido só nos meses que 2026 já tem (MESES_2026, definido na análise).
MESMOS = '2000–2025 (mesmos meses de 2026)'
PERIODOS[MESMOS] = (2000, 2025)
MESES_2026 = list(range(1, 13))
# Emenda 12: janelas das horas da máxima e da mínima (sensibilidade; principal = D6, ≥ 20 das 24 h do dia UTC).
JANELA = {'tmax': (15, 21), 'tmin': (6, 12)}                  # UTC: 12–18 h e 03–09 h no horário de Brasília


# Emenda 13 (07/12/2026): pressão de vapor real pelo ponto de orvalho de cada hora (ea = e°(Td), média das horas, ≥ 20
# das 24) × a do SAB pela FAO-56, eq. 19 (ea = UR média/100 × [e°(Tmáx) + e°(Tmín)]/2). ATENÇÃO: nas automáticas do
# INMET o ponto de orvalho sai do MESMO sensor da umidade relativa (calculado de T e UR), então não é medida
# independente da umidade: confere a conta diária do vapor que o SAB usa (e com ela o déficit de pressão de vapor).
# Pressão atmosférica: média das horas (≥ 20) × a da FAO-56, eq. 7, pela altitude (a que a ETo usa).
def vapor_pressao(d, dia, alt):
    """Emenda 13: ea pelo ponto de orvalho e pressão do dia (kPa); NaN com menos de 20 horas."""
    import decisiva_d6 as D6
    td = pd.to_numeric(d.td, errors='coerce').where(lambda x: x.between(-20, 35))
    pa = pd.to_numeric(d.p, errors='coerce').where(lambda x: x.between(600, 1100)) / 10
    g = pd.DataFrame({'data': d.data, 'ea': D6.e0(td), 'p': pa}).groupby('data')
    out = pd.DataFrame({'ea': g.ea.mean().where(g.ea.count() >= 20), 'p': g.p.mean().where(g.p.count() >= 20)})
    out['p_fao'] = 101.3 * ((293 - 0.0065 * alt) / 293) ** 5.26
    return out.reindex(dia.index)


def ea_fao(tmax, tmin, ur):
    """FAO-56, eq. 19 (com a umidade relativa média), a conta que o SAB usa no déficit de pressão de vapor."""
    e0 = lambda t: 0.6108 * np.exp(17.27 * t / (t + 237.3))  # noqa: E731
    return (e0(tmax) + e0(tmin)) / 2 * ur / 100


def no_periodo(datas, per):
    a0_, a1 = PERIODOS[per]
    m = datas.dt.year.between(a0_, a1)
    return m & datas.dt.month.isin(MESES_2026) if per == MESMOS else m


def janela(d, dia):
    """Emenda 12: máxima e mínima do dia só quando TODAS as horas da janela típica do extremo existem (15–21 UTC para a
    máxima, 06–12 UTC para a mínima), além da regra principal das 20 horas. Mede quanto o extremo perdido numa hora em
    branco pesa (literatura: WMO-No. 8, 2018, cap. 2; extremos do dia tirados de dados horários)."""
    out = {}
    for v, (h0, h1) in JANELA.items():
        n = d[d.h.between(h0, h1)].groupby('data')[v].count()
        out[f'{v}_j'] = dia[v].where(n.reindex(dia.index, fill_value=0) == h1 - h0 + 1)
    return pd.DataFrame(out, index=dia.index)


def limite():
    return time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)


def meta_estacoes():
    m = pd.read_csv(os.path.join(PESQ, 'dados', 'd24', 'estacoes.csv'), dtype={'codigo': str})
    import sab_pedido as sp
    return m[(m.lat <= sp.TRANSFORM[5]) & (m.lat >= -34) & (m.lon >= sp.TRANSFORM[2]) & (m.lon <= -28.5)].reset_index(drop=True)


# ---------------------------------------------------------------- 1. estações (ZIPs anuais do INMET)
def diario_estacao(est, d):
    import decisiva_d6 as D6
    import d24_automaticas as A24
    dia = D6.diario(d)                                          # dia UTC 00–23: tmax, tmin, ur, u2 (×0,748), rs, vpd
    ch = A24.dia_12_12(d)                                       # precipitação de 12 a 12 UTC (como o BR-DWGD e o D24)
    dia['chuva'] = ch.reindex(dia.index)
    doy = pd.DatetimeIndex(dia.index).dayofyear
    dia['eto'] = D6.eto_fao56(dia.tmax, dia.tmin, dia.ur, dia.u2, dia.rs, est['lat'], est['alt'], doy)
    dia = dia.join(janela(d, dia))                              # emenda 12 (sensibilidade)
    dia = dia.join(vapor_pressao(d, dia, est['alt']))           # emenda 13
    dia = dia[['tmax', 'tmin', 'ur', 'vpd', 'rs', 'u2', 'eto', 'chuva', 'tmax_j', 'tmin_j', 'ea', 'p', 'p_fao']].astype('float32')
    dia.index.name = 'data'
    out = dia.reset_index()
    out.insert(0, 'codigo', est['codigo'])
    return out


def dados():
    import decisiva_d6 as D6
    import decisiva_d6h_dados as D6H
    import d24_automaticas as A24
    ids = {**D6H.IDS, **A24.IDS}
    if os.environ.get('GITHUB_ACTIONS') == 'true':          # anos já lidos nas rodadas anteriores (artefato)
        import d17_pixels
        d17_pixels.GRANDES = GRANDES
        d17_pixels.restaurar()
    os.makedirs(os.path.join(GRANDES, 'estacoes'), exist_ok=True)
    fim, tmp = limite(), os.path.join(RAIZ, 'grandes', 'tmp_d37_m1')
    for a in sorted(ids):
        saida = os.path.join(GRANDES, 'estacoes', f'{a}.csv.gz')
        if os.path.exists(saida) and 'ea' in pd.read_csv(saida, nrows=0).columns:   # emenda 13: ano sem ea é refeito
            continue
        if time.time() > fim:
            print('Tempo desta vez acabou; a próxima retoma daqui.', flush=True)
            raise SystemExit(3)
        os.makedirs(tmp, exist_ok=True)
        z = os.path.join(tmp, f'{a}.zip')
        subprocess.run(['curl', '-sL', '--retry', '4', '--max-time', '900', '-o', z,
                        f'https://drive.usercontent.google.com/download?id={ids[a]}&export=download&confirm=t'], check=True)
        pasta = os.path.join(tmp, str(a))
        with zipfile.ZipFile(z) as f:
            f.extractall(pasta)
        partes = []
        for c in sorted(glob.glob(os.path.join(pasta, '**', '*.[Cc][Ss][Vv]'), recursive=True)):
            try:
                est, d = D6.ler_estacao(c)
            except Exception as e:  # noqa: BLE001
                print(f'   ⚠️ {os.path.basename(c)}: {str(e)[:80]}', flush=True)
                continue
            if est['uf'] not in D6.REG_UF or not est['codigo'] or not (-34 <= est['lat'] <= 5.4):
                continue
            partes.append(diario_estacao(est, d))
        x = pd.concat(partes, ignore_index=True) if partes else pd.DataFrame()
        x.to_csv(saida, index=False)
        shutil.rmtree(pasta)
        os.remove(z)
        print(f'   {a}: {x.codigo.nunique() if len(x) else 0} estações, {len(x)} dias', flush=True)
    print('✅ M1: estações prontas', flush=True)


# ---------------------------------------------------------------- 2. SAB no pixel de cada estação
def extrair():
    import d15_extrair as X
    ee, sp, ec = X.ee, X.sp, X.ec
    X.GRANDES = GRANDES
    X.P17.GRANDES = GRANDES
    X.P17.restaurar()
    meta = meta_estacoes()
    DX, T = sp.TRANSFORM[0], sp.TRANSFORM
    lin, col = np.floor((T[5] - meta.lat) / DX).astype(int), np.floor((meta.lon - T[2]) / DX).astype(int)
    p = [{'ponto': c, 'lon0': T[2] + j * DX, 'lat0': T[5] - i * DX} for c, i, j in zip(meta.codigo, lin, col)]

    def colecao(fonte, ano):
        c = ee.ImageCollection(sp.SAB).filterDate(f'{ano}-01-01', f'{ano + 1}-01-01') \
            .filter(ee.Filter.stringStartsWith('versao', 'provisoria_gfs').Not())
        return c.map(lambda i: ec.padronizar(i).select(list(VARS), list(VARS.values())).toFloat())
    X.colecao = colecao
    os.makedirs(os.path.join(GRANDES, 'sab'), exist_ok=True)
    fim = limite()
    tarefas = [('sab', a, k) for a in range(2000, 2027) for k in range(0, len(p), X.LOTE)]
    falta = [t for t in tarefas if not os.path.exists(os.path.join(GRANDES, 'sab', f'{t[1]}_{t[2] // X.LOTE:02d}.npz'))]
    print(f'   {len(tarefas) - len(falta)} de {len(tarefas)} lotes prontos ({len(p)} estações)', flush=True)
    for i, t in enumerate(falta):                       # um pedido por vez (regra do responsável, 04/12)
        if time.time() > fim:
            print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
            raise SystemExit(3)
        X.um_lote(t[0], t[1], t[2] // X.LOTE, p[t[2]:t[2] + X.LOTE])
        print(f'   lotes: {i + 1} de {len(falta)}', flush=True)
    print('✅ M1: extração pronta', flush=True)


# ---------------------------------------------------------------- 3. análise
def qc(d):
    """Emenda 4, item 9. d: estação longa (codigo, data, variáveis). Devolve d limpo e a contagem por regra."""
    cont = {}
    for v, (lo, hi) in FAIXA.items():
        if v not in d:
            continue
        fora = d[v].notna() & ~d[v].between(lo, hi)
        cont[f'{v}: fora de {lo}–{hi}'] = int(fora.sum())
        d.loc[fora, v] = np.nan
    inv = d.tmax.notna() & d.tmin.notna() & (d.tmax < d.tmin)
    cont['máxima < mínima'] = int(inv.sum())
    d.loc[inv, ['tmax', 'tmin']] = np.nan
    d = d.sort_values(['codigo', 'data'])
    for v in FAIXA:
        if v not in d:
            continue
        x = d[v]
        bloco = ((x != x.shift()) | (d.codigo != d.codigo.shift()) | (d.data - d.data.shift() != pd.Timedelta(days=1))).cumsum()
        tam = x.groupby(bloco).transform('size')
        rep = x.notna() & (x != 0) & (tam >= 10)
        cont[f'{v}: ≥ 10 dias iguais'] = int(rep.sum())
        d.loc[rep, v] = np.nan
    return d, cont


def anomalia(t, col):
    """Tira o ciclo do ano (média móvel de 31 dias do dia do ano, por estação)."""
    doy = t.data.dt.dayofyear.clip(upper=365)
    cl = t.groupby(['codigo', doy])[col].transform('mean')
    tab = pd.DataFrame({'codigo': t.codigo, 'doy': doy, 'cl': cl}).drop_duplicates(['codigo', 'doy'])
    suave = []
    for c, g in tab.groupby('codigo'):
        s = g.set_index('doy').cl.reindex(range(1, 366))
        s = pd.concat([s.iloc[-15:], s, s.iloc[:15]]).rolling(31, center=True, min_periods=10).mean().iloc[15:-15]
        suave.append(pd.DataFrame({'codigo': c, 'doy': s.index, 'cl31': s.to_numpy()}))
    sv = pd.concat(suave)
    m = pd.DataFrame({'codigo': t.codigo.to_numpy(), 'doy': doy.to_numpy()}).merge(sv, on=['codigo', 'doy'], how='left')
    return t[col].to_numpy(float) - m.cl31.to_numpy(float)


def melhor_desloc(t, v):
    """Emenda 2, item 7: deslocamento (−1, 0, +1 dia) do SAB com a maior correlação mediana por estação."""
    best, rb = 0, -9
    for lag in (-1, 0, 1):
        s = t.groupby('codigo')[f'{v}_s'].shift(-lag)
        ok = t[f'{v}_e'].notna() & s.notna()
        rr = pd.DataFrame({'c': t.codigo[ok], 'e': t[f'{v}_e'][ok], 's': s[ok]}).groupby('c').apply(
            lambda g: g.e.corr(g.s) if len(g) > 60 else np.nan, include_groups=False)
        r = float(np.nanmedian(rr)) if len(rr) else np.nan
        if np.isfinite(r) and r > rb:
            best, rb = lag, r
    return best, rb


def por_estacao(t, v, minimo=(365, 150), min_anom=60):
    """Métricas por estação. minimo = (pares exigidos no histórico, em 2026); diário (365, 150), mensal (12, 6)."""
    linhas = []
    for c, g in t.groupby('codigo'):
        e, s = g[f'{v}_e'].to_numpy(float), g[f'{v}_s'].to_numpy(float)
        ok = np.isfinite(e) & np.isfinite(s)
        if ok.sum() < (minimo[1] if g.data.dt.year.min() == 2026 else minimo[0]):
            continue
        m = D37.metricas_pares(e[ok], s[ok])
        ae, as_ = g.ae.to_numpy(float)[ok], g['as'].to_numpy(float)[ok]
        k = np.isfinite(ae) & np.isfinite(as_)
        linhas.append({'codigo': c, **m.to_dict(),
                       'r_anom': float(np.corrcoef(ae[k], as_[k])[0, 1]) if k.sum() > min_anom else np.nan})
    return pd.DataFrame(linhas)


SOMA = ('chuva', 'eto')                                       # na escala mensal: total do mês; as demais: média do mês


# Emenda 11 (07/12/2026), revista pela emenda 12: regra do mês válido (a mesma do P1/P2: D37.REGRAS_MES). Principal
# ≥ 90% dos dias pareados e no máximo 3 dias seguidos sem par (regra "3/5" da OMM, WMO-No. 341, 1989, e WMO-No. 1203,
# 2017); sensibilidade 100% e ≥ 80%.
REGRAS_MES = {'mensal': (0.9, 4), 'mensal (100%)': (1.0, 1), 'mensal (≥ 80%)': (0.8, 4)}


def mensal_tab(t, v, fmin=0.9, gmax=4):
    """Emendas 10 e 11: escala mensal por estação. O mês vale com fração de dias pareados (estação e SAB, depois do
    controle de qualidade e do deslocamento do dia) ≥ fmin e maior falha de dias seguidos dentro do mês < gmax.
    Precipitação e ETo: total somado só nos dias pareados; demais: média dos dias pareados.
    Anomalia mensal = valor − média do mesmo mês do ano na própria estação (ciclo do ano retirado)."""
    x = t[['codigo', 'data', f'{v}_e', f'{v}_s']].dropna().copy()
    if x.empty:
        return x.assign(ae=np.nan, **{'as': np.nan})
    x = x.sort_values(['codigo', 'data'])
    x['mes'] = x.data.dt.to_period('M')
    dia = x.data.dt.day
    ant = dia.groupby([x.codigo, x.mes]).shift()
    x['falha'] = (dia - ant - 1).fillna(dia - 1)            # dias seguidos sem par antes de cada dia (no mês)
    g = x.groupby(['codigo', 'mes'])
    m = g[[f'{v}_e', f'{v}_s']].agg('sum' if v in SOMA else 'mean')
    m['dias'] = g.size()
    m['falha'] = g.falha.max()
    m['ult'] = g.data.max().dt.day
    m = m.reset_index()
    dim = m.mes.dt.days_in_month.to_numpy()
    falha = np.maximum(m.falha.to_numpy(), dim - m.ult.to_numpy())
    m = m[(m.dias.to_numpy() / dim >= fmin - 1e-9) & (falha < gmax)].copy()
    m = m.drop(columns=['falha', 'ult'])
    m['data'] = m.mes.dt.to_timestamp()
    mm = m.data.dt.month
    m['ae'] = m[f'{v}_e'] - m.groupby(['codigo', mm])[f'{v}_e'].transform('mean')
    m['as'] = m[f'{v}_s'] - m.groupby(['codigo', mm])[f'{v}_s'].transform('mean')
    return m.drop(columns=['mes', 'dias']).reset_index(drop=True)


def sensibilidade(t, v, meta):
    """Emenda 11: as medidas mensais mudam com a regra do mês? Compara cada regra com a principal (≥ 90%) pelas
    margens do D38 §1: r 0,02; KGE 0,05; MAE 5%; |viés| 3 pontos (só nas variáveis com viés em %)."""
    L = ['| Período | Estrato | Regra do mês | Meses | Viés | MAE | r | KGE | Muda em relação à principal? |',
         '|---|---|---|---|---|---|---|---|---|']
    tabs = {k: mensal_tab(t, v, *fg) for k, fg in REGRAS_MES.items()}
    for per in PERIODOS:
        for gnome, cods in [('Brasil', None)] + [(r, set(meta.codigo[meta.regiao == r])) for r in D37.REG]:
            base = None
            for k, tm in tabs.items():
                x = tm[no_periodo(tm.data, per)]
                if cods is not None:
                    x = x[x.codigo.isin(cods)]
                if len(x) < 12:
                    continue
                m = D37.metricas_pares(x[f'{v}_e'], x[f'{v}_s'])
                muda = '—'
                if k == 'mensal':
                    base = m
                elif base is not None:
                    ruins = [n for n, ok in (('r', abs(m.r - base.r) > 0.02), ('KGE', abs(m.kge - base.kge) > 0.05),
                                             ('MAE', base.mae > 0 and abs(m.mae / base.mae - 1) > 0.05),
                                             ('viés %', v in REL and abs(abs(m.vies_pct) - abs(base.vies_pct)) > 3)) if ok]
                    muda = ('sim: ' + ', '.join(ruins)) if ruins else 'não'
                vies = f'{m.vies:+.2f} ({m.vies_pct:+.1f}%)' if v in REL else f'{m.vies:+.2f}'
                L.append(f'| {per} | {gnome} | {k} | {int(m.n):,} | {vies} | {m.mae:.2f} | {m.r:.3f} | {m.kge:.3f} | {muda} |')
    return L


def comparar(L, per, gnome, nome_a, a, nome_b, b, v):
    """Linhas de uma tabela de sensibilidade: medidas de a (principal) e de b, e se b muda pelas margens do D38 §1."""
    ma, mb = (D37.metricas_pares(x[f'{v}_e'], x[f'{v}_s']) for x in (a, b))
    for k, m in ((nome_a, ma), (nome_b, mb)):
        if m.n < 30:
            return
    ruins = [n for n, ok in (('r', abs(mb.r - ma.r) > 0.02), ('KGE', abs(mb.kge - ma.kge) > 0.05),
                             ('MAE', ma.mae > 0 and abs(mb.mae / ma.mae - 1) > 0.05),
                             ('viés %', v in REL and abs(abs(mb.vies_pct) - abs(ma.vies_pct)) > 3)) if ok]
    for k, m, muda in ((nome_a, ma, '—'), (nome_b, mb, ('sim: ' + ', '.join(ruins)) if ruins else 'não')):
        vies = f'{m.vies:+.2f} ({m.vies_pct:+.1f}%)' if v in REL else f'{m.vies:+.2f}'
        L.append(f'| {per} | {gnome} | {k} | {int(m.n):,} | {vies} | {m.mae:.2f} | {m.r:.3f} | {m.kge:.3f} | {muda} |')


CAB_SENS = ['| Período | Estrato | Regra | Pares | Viés | MAE | r | KGE | Muda em relação à principal? |',
            '|---|---|---|---|---|---|---|---|---|']


def falta_nao_aleatoria(t, v, minimo=30, limite=3.0):
    """Emenda 12: a falta da estação depende do tempo que fazia? (Little e Rubin, 2019: falta não aleatória, MNAR.)
    Em cada estação, compara a anomalia do SAB (que não falta) nos dias SEM dado da estação com os dias COM dado.
    Erro padrão com n efetivo pela autocorrelação de 1 dia (n·(1−ρ)/(1+ρ); Wilks, 2019, cap. 5). Marca a estação com
    |t| > 3 e ao menos 30 dias sem dado. Devolve uma linha por estação (dif, t, marcada)."""
    linhas = []
    for c, g in t.groupby('codigo'):
        s = g['as'].to_numpy(float)
        tem_s = np.isfinite(s)
        falta = tem_s & g[f'{v}_e'].isna().to_numpy()
        tem = tem_s & ~falta
        if falta.sum() < minimo or tem.sum() < minimo:
            continue
        ss = pd.Series(s)
        rho = ss.autocorr(1) if tem_s.sum() > 10 else 0.0
        rho = float(np.clip(rho if np.isfinite(rho) else 0.0, 0.0, 0.99))
        f_ = (1 - rho) / (1 + rho)
        a, b = s[falta], s[tem]
        se = np.sqrt(a.var(ddof=1) / max(len(a) * f_, 2) + b.var(ddof=1) / max(len(b) * f_, 2))
        dif = a.mean() - b.mean()
        tt = dif / se if se > 0 else np.nan
        linhas.append({'codigo': c, 'dias_sem': int(falta.sum()), 'dias_com': int(tem.sum()), 'dif': dif, 't': tt,
                       'marcada': bool(np.isfinite(tt) and abs(tt) > limite)})
    return pd.DataFrame(linhas, columns=['codigo', 'dias_sem', 'dias_com', 'dif', 't', 'marcada'])


def grupos_de(tp, pe, meta, v, marcadas, extras=True):
    grupos = [('Brasil', tp, pe)] + [(r, tp[tp.codigo.isin(meta.codigo[meta.regiao == r])], pe[pe.regiao == r])
                                     for r in D37.REG] + \
             [(c, tp[tp.codigo.isin(meta.codigo[meta.clima == c])], pe[pe.clima == c]) for c in D37.CLIMAS]
    if extras and 'alt_pixel' in meta:
        dalt = (meta.alt - meta.alt_pixel).abs()
        for nm, sel in (('|Δ altitude| < 100 m', dalt < 100), ('100–300 m', dalt.between(100, 300)), ('> 300 m', dalt > 300)):
            cs = meta.codigo[sel]
            grupos.append((nm, tp[tp.codigo.isin(cs)], pe[pe.codigo.isin(cs)]))
    if extras and 'proprio' in meta:
        cs = meta.codigo[meta.proprio == 0]
        grupos.append(('pixel preenchido (litoral)', tp[tp.codigo.isin(cs)], pe[pe.codigo.isin(cs)]))
    if v == 'chuva':
        grupos.append((f'sem as {len(marcadas)} marcadas (D35 em. 7)', tp[~tp.codigo.isin(marcadas)], pe[~pe.codigo.isin(marcadas)]))
    return grupos


def linhas_grupos(per, grupos, v, escala, L, R, min_par=30, min_anom=60):
    for gnome, x, px in grupos:
        ok = x[f'{v}_e'].notna() & x[f'{v}_s'].notna()
        if ok.sum() < min_par or px.empty:
            continue
        m = D37.metricas_pares(x.loc[ok, f'{v}_e'], x.loc[ok, f'{v}_s'])
        k = ok & x.ae.notna() & x['as'].notna()
        ra = float(np.corrcoef(x.ae[k], x['as'][k])[0, 1]) if k.sum() > min_anom else np.nan
        vies = f'{m.vies:+.2f} ({m.vies_pct:+.1f}%)' if v in REL else f'{m.vies:+.2f}'
        L.append(f'| {per} | {gnome} | {len(px)} | {int(m.n):,} | {m.media_obs:.2f} | {m.media_sab:.2f} | {vies} | '
                 f'{m.mae:.2f} | {m.rmse:.2f} | {m.r:.3f} | {ra:.3f} | {m.kge:.3f} | '
                 f'{px.vies.median():+.2f} / {px.r.median():.3f} / {px.kge.median():.3f} |')
        R.append({'variavel': v, 'escala': escala, 'periodo': per, 'estrato': gnome, 'estacoes': len(px), **m.to_dict(),
                  'r_anom': ra, 'vies_med': px.vies.median(), 'r_med': px.r.median(), 'kge_med': px.kge.median()})


def analise():
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        import d17_pixels
        d17_pixels.GRANDES = GRANDES
        d17_pixels.restaurar()
    import d15_analise as A
    import estratos as X
    A.GRANDES = GRANDES
    meta = meta_estacoes()
    meta['clima'] = X.estratos(meta.lat.values, meta.lon.values)['clima']
    a0 = os.path.join(SAIDA, 'A0_pontos.csv')
    if os.path.exists(a0):
        a = pd.read_csv(a0, dtype={'codigo': str})
        a = a[a.conjunto.str.startswith('INMET automáticas')]
        cols = [c for c in ('codigo', 'proprio', 'alt_pixel') if c in a]
        meta = meta.merge(a[cols], on='codigo', how='left')
    est = pd.concat([pd.read_csv(f, dtype={'codigo': str}, parse_dates=['data'])
                     for f in sorted(glob.glob(os.path.join(GRANDES, 'estacoes', '*.csv.gz')))], ignore_index=True)
    est = est[est.codigo.isin(meta.codigo)]
    est, cont = qc(est)
    for v in JANELA:                                          # emenda 12: a janela só vale onde a regra principal vale
        if f'{v}_j' in est:
            est.loc[est[v].isna(), f'{v}_j'] = np.nan
    sab = A.ler('sab')
    sab['codigo'] = sab.ponto.astype(str)
    d = est.merge(sab.drop(columns='ponto'), on=['codigo', 'data'], suffixes=('_e', '_s'), how='inner')
    d = d.merge(meta, on='codigo', how='left').sort_values(['codigo', 'data']).reset_index(drop=True)
    if 'ea' in d:                                             # emenda 13: o SAB não tem a banda; sai das que tem
        d = d.rename(columns={'ea': 'ea_e'})
        d['ea_s'] = ea_fao(d.tmax_s, d.tmin_s, d.ur_s)
    global MESES_2026
    MESES_2026 = sorted(int(m) for m in d[d.data.dt.year == 2026].data.dt.month.unique()) or list(range(1, 13))
    MNAR = []
    q7 = pd.read_csv(os.path.join(PESQ, 'resultados_sab_v2', 'E7_Q_estacoes.csv'))   # D35 emenda 7 (precipitação 2026)
    q7 = q7[(q7.marcada == True) & q7.codigo.astype(str).str.startswith('a:')]  # noqa: E712
    marcadas = set(q7.codigo.astype(str).str[2:])
    R, Q, L = [], [], [f'# D37 M1: SAB × estações automáticas do INMET, todas as variáveis, 2000–2026 ({D37.agora()}, Brasília)', '',
                       'Regras: `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (emendas 2, 4 e 5). Só leitura. Pixel de 0,1° que '
                       'contém a estação (centro do pixel). Estas variáveis não mudam no SAB_V2: as medidas dizem **como estão**. '
                       'Base do SAB: BR-DWGD em 2000–2025 e ERA5-Land calibrado (V1.8) em 2026; o deslocamento do dia é '
                       'escolhido em cada base separada.', '',
                       f'{d.codigo.nunique()} estações com par SAB × estação. Controle de qualidade (valores retirados): ' +
                       '; '.join(f'{k} {v}' for k, v in cont.items() if v) + '.', '']
    for v in list(VARS.values()) + (['ea'] if 'ea_e' in d else []):
        nome, un = NOME[v]
        L += [f'## {nome} ({un})', '']
        partes = []
        for base, anos in (('BR-DWGD', (2000, 2025)), ('ERA5-Land', (2026, 2026))):
            t = d[d.data.dt.year.between(*anos)][['codigo', 'data', f'{v}_e', f'{v}_s']].copy()
            if t.empty:
                continue
            lag, rl = melhor_desloc(t, v)
            if lag:
                t[f'{v}_s'] = t.groupby('codigo')[f'{v}_s'].shift(-lag)
            L.append(f'- Deslocamento do dia ({base}): {lag:+d} (r mediano {rl:.3f}).')
            partes.append(t)
        t = pd.concat(partes, ignore_index=True)
        t['ae'], t['as'] = anomalia(t, f'{v}_e'), anomalia(t, f'{v}_s')
        L.append(f'- Período "{MESMOS}": meses {", ".join(str(m) for m in MESES_2026)} (os que 2026 já tem; emenda 12).')
        L += ['', f'| Período | Estrato | Estações | Pares | Média da estação | Média do SAB | Viés{" (%)" if v in REL else ""} | MAE | RMSE | r | r das anomalias | KGE | Mediana por estação: viés / r / KGE |',
              '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
        for per in PERIODOS:
            tp = t[no_periodo(t.data, per)]
            if tp.empty:
                continue
            pe = por_estacao(tp, v).merge(meta, on='codigo', how='left')
            linhas_grupos(per, grupos_de(tp, pe, meta, v, marcadas), v, 'diária', L, R)
            # estações do ano (Brasil)
            for est_, meses in (('DJF', (12, 1, 2)), ('MAM', (3, 4, 5)), ('JJA', (6, 7, 8)), ('SON', (9, 10, 11))):
                x = tp[tp.data.dt.month.isin(meses)]
                ok = x[f'{v}_e'].notna() & x[f'{v}_s'].notna()
                if ok.sum() < 30:
                    continue
                m = D37.metricas_pares(x.loc[ok, f'{v}_e'], x.loc[ok, f'{v}_s'])
                vies = f'{m.vies:+.2f} ({m.vies_pct:+.1f}%)' if v in REL else f'{m.vies:+.2f}'
                L.append(f'| {per} | Brasil · {est_} | — | {int(m.n):,} | {m.media_obs:.2f} | {m.media_sab:.2f} | {vies} | '
                         f'{m.mae:.2f} | {m.rmse:.2f} | {m.r:.3f} | — | {m.kge:.3f} | — |')
            # IC por blocos do viés mediano por estação (Brasil): o SAB tem viés diferente de zero?
            if len(pe) >= 10:
                pe2 = pe.dropna(subset=['vies'])
                mud, lo, hi, n, pv, nb = D37.ic_dif_medianas(np.zeros(len(pe2)), pe2.vies.to_numpy(),
                                                              blocos=D37.blocos_de(pe2))
                Q.append({'variavel': v, 'periodo': per, 'vies_mediano': mud, 'ic_lo': lo, 'ic_hi': hi, 'p': pv,
                          'estacoes': n, 'blocos': nb})
        # emenda 10 (07/12/2026): escala mensal, mesmos períodos e estratos
        tm = mensal_tab(t, v)
        un_m = 'mm/mês' if v in SOMA else un
        L += ['', f'### {nome}: escala mensal ({"total" if v in SOMA else "média"} do mês, {un_m}; só meses completos; emenda 10)', '',
              f'| Período | Estrato | Estações | Meses | Média da estação | Média do SAB | Viés{" (%)" if v in REL else ""} | MAE | RMSE | r | r das anomalias | KGE | Mediana por estação: viés / r / KGE |',
              '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
        for per in PERIODOS:
            tp = tm[no_periodo(tm.data, per)]
            if tp.empty:
                continue
            pe = por_estacao(tp, v, minimo=(12, 6), min_anom=12).merge(meta, on='codigo', how='left')
            linhas_grupos(per, grupos_de(tp, pe, meta, v, marcadas), v, 'mensal', L, R, min_par=12, min_anom=12)
        L += ['', f'### {nome}: sensibilidade da escala mensal à regra do mês (emenda 11; Brasil e regiões)', '']
        L += sensibilidade(t, v, meta) + ['']
        # emenda 12: janela das horas do extremo (só máxima e mínima)
        if v in JANELA and f'{v}_j' in d:
            tj = t.merge(d[['codigo', 'data', f'{v}_j']], on=['codigo', 'data'], how='left')
            tj[f'{v}_e'] = tj[f'{v}_j']
            h0, h1 = JANELA[v]
            L += [f'### {nome}: sensibilidade à janela das horas (emenda 12: dia só com todas as horas de {h0:02d} a '
                  f'{h1:02d} UTC, além das 20 horas)', ''] + CAB_SENS
            for per in PERIODOS:
                for gnome, cods in [('Brasil', None)] + [(r, set(meta.codigo[meta.regiao == r])) for r in D37.REG]:
                    a, b = t[no_periodo(t.data, per)], tj[no_periodo(tj.data, per)]
                    if cods is not None:
                        a, b = a[a.codigo.isin(cods)], b[b.codigo.isin(cods)]
                    comparar(L, per, gnome, 'diária, 20 h', a.dropna(subset=[f'{v}_e', f'{v}_s']),
                             'diária, janela', b.dropna(subset=[f'{v}_e', f'{v}_s']), v)
                    ma, mb = mensal_tab(a, v), mensal_tab(b, v)
                    comparar(L, per, gnome, 'mensal, 20 h', ma, 'mensal, janela', mb, v)
            L.append('')
        # emenda 12: a falta da estação é aleatória em relação ao tempo? (2000–2026)
        fn = falta_nao_aleatoria(t, v)
        if len(fn) >= 10:
            fm = fn.merge(meta[['codigo', 'lat', 'lon']], on='codigo', how='left')
            mud, lo, hi, n, pv, nb = D37.ic_dif_medianas(np.zeros(len(fm)), fm.dif.to_numpy(), blocos=D37.blocos_de(fm))
            MNAR.append({'variavel': v, 'estacoes': n, 'blocos': nb, 'dif_mediana': mud, 'ic_lo': lo, 'ic_hi': hi, 'p': pv,
                         'marcadas': int(fn.marcada.sum())})
            sem = set(fn.codigo[fn.marcada])
            L += [f'### {nome}: falta não aleatória (emenda 12)', '',
                  f'{len(fn)} estações com ≥ 30 dias sem dado; {len(sem)} com |t| > 3 (a anomalia do SAB nos dias sem dado '
                  f'difere da dos dias com dado). Diferença mediana: {mud:+.3f} {un} (IC 95% por blocos {lo:+.3f} a '
                  f'{hi:+.3f}). Sensibilidade sem as marcadas:', ''] + CAB_SENS
            if sem:
                for per in PERIODOS:
                    a = t[no_periodo(t.data, per)].dropna(subset=[f'{v}_e', f'{v}_s'])
                    comparar(L, per, 'Brasil', 'todas', a, f'sem as {len(sem)} marcadas', a[~a.codigo.isin(sem)], v)
                    ma = mensal_tab(t[no_periodo(t.data, per)], v)
                    comparar(L, per, 'Brasil', 'mensal, todas', ma, 'mensal, sem as marcadas', ma[~ma.codigo.isin(sem)], v)
            L.append('')
    if 'p' in d and d.p.notna().any():                       # emenda 13: pressão da estação × a da FAO-56 pela altitude
        x = d.dropna(subset=['p', 'p_fao'])
        L += ['## Pressão atmosférica: estação × FAO-56 eq. 7 pela altitude (a que a ETo usa; emenda 13, só leitura)', '',
              'A ETo muda na mesma proporção da constante psicrométrica (γ ∝ pressão) no termo aerodinâmico; diferença '
              'de 1% na pressão mexe bem menos de 1% na ETo.', '',
              '| Período | Estrato | Estações | Dias | Pressão da estação (kPa) | FAO-56 (kPa) | Diferença (kPa e %) |', '|---|---|---|---|---|---|---|']
        for per in PERIODOS:
            xp = x[no_periodo(x.data, per)]
            for gnome, cods in [('Brasil', None)] + [(r, set(meta.codigo[meta.regiao == r])) for r in D37.REG]:
                xg = xp if cods is None else xp[xp.codigo.isin(cods)]
                if len(xg) < 30:
                    continue
                pe = xg.groupby('codigo')[['p', 'p_fao']].mean()
                dif = (pe.p_fao - pe.p).median()
                L.append(f'| {per} | {gnome} | {len(pe)} | {len(xg):,} | {pe.p.median():.2f} | {pe.p_fao.median():.2f} | '
                         f'{dif:+.2f} ({100 * (pe.p_fao / pe.p - 1).median():+.1f}%) |')
        L.append('')
    MNAR = pd.DataFrame(MNAR)
    if len(MNAR):
        MNAR['p_holm'] = D37.holm(MNAR.p.to_numpy())
        L += ['## Falta não aleatória: resumo (emenda 12; Holm entre as variáveis)', '',
              '| Variável | Estações (blocos) | Diferença mediana da anomalia do SAB (dias sem − com dado) | IC 95% | p (Holm) | '
              'Estações marcadas |', '|---|---|---|---|---|---|']
        for r in MNAR.itertuples():
            L.append(f'| {NOME[r.variavel][0]} | {r.estacoes} ({r.blocos}) | {r.dif_mediana:+.3f} {NOME[r.variavel][1]} | '
                     f'{r.ic_lo:+.3f} a {r.ic_hi:+.3f} | {r.p_holm:.3f} | {r.marcadas} |')
        L.append('')
        MNAR.round(5).to_csv(os.path.join(SAIDA, 'M1_falta_nao_aleatoria.csv'), index=False)
    Q = pd.DataFrame(Q)
    if len(Q):
        Q['p_holm'] = D37.holm(Q.p.to_numpy())
        L += ['## Viés mediano por estação com IC 95% por blocos de 2° (Holm entre variáveis e períodos)', '',
              '| Variável | Período | Estações (blocos) | Viés mediano | IC 95% | p (Holm) |', '|---|---|---|---|---|---|']
        for r in Q.itertuples():
            L.append(f'| {NOME[r.variavel][0]} | {r.periodo} | {r.estacoes} ({r.blocos}) | {r.vies_mediano:+.3f} '
                     f'{NOME[r.variavel][1]} | {r.ic_lo:+.3f} a {r.ic_hi:+.3f} | {r.p_holm:.3f} |')
    os.makedirs(SAIDA, exist_ok=True)
    pd.DataFrame(R).round(5).to_csv(os.path.join(SAIDA, 'M1_medidas.csv'), index=False)
    Q.round(5).to_csv(os.path.join(SAIDA, 'M1_vies_blocos.csv'), index=False)
    open(os.path.join(SAIDA, 'M1.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L[:40]), flush=True)
    print('✅ M1: análise pronta', flush=True)


def sintetico():
    rng = np.random.default_rng(3)
    dias = pd.date_range('2001-01-01', '2003-12-31')
    n = len(dias)
    tmax = 28 + 4 * np.sin(2 * np.pi * dias.dayofyear / 365) + rng.normal(0, 1.5, n)
    d = pd.DataFrame({'codigo': 'X', 'data': dias, 'tmax': tmax, 'tmin': tmax - 10, 'ur': 70.0, 'vpd': 1.0, 'rs': 20.0,
                      'u2': 2.0, 'eto': 4.0, 'chuva': 0.0})
    d.loc[5, 'tmax'] = 70                                   # fora da faixa
    d.loc[100:111, 'rs'] = 17.3                             # 12 dias iguais
    d['ur'] = rng.uniform(40, 90, n)
    d['vpd'], d['u2'], d['eto'] = rng.uniform(0.5, 2, n), rng.uniform(1, 3, n), rng.uniform(3, 5, n)
    d.loc[[1, 2], 'tmin'] = 40                              # mínima > máxima
    lim, cont = qc(d.copy())
    assert np.isnan(lim.tmax[5]) and lim.rs[100:111].isna().all() and lim.tmin[[1, 2]].isna().all(), cont
    # anomalia: série = ciclo + ruído → r das anomalias do SAB deslocado 1 dia ≈ baixo; sem deslocar = alto
    t = pd.DataFrame({'codigo': 'X', 'data': dias, 'tmax_e': tmax, 'tmax_s': np.r_[tmax[1:], tmax[-1]] + 0.5})
    lag, r = melhor_desloc(t, 'tmax')
    assert lag == -1 and r > 0.99, (lag, r)     # SAB adiantado 1 dia: compara com o dia anterior
    ae = anomalia(t, 'tmax_e')
    assert abs(np.nanmean(ae)) < 0.2 and np.nanstd(ae) < 2.0, (np.nanmean(ae), np.nanstd(ae))
    # emenda 10: mês completo entra (total ou média), mês com 1 dia faltando sai; anomalia mensal sem o ciclo
    dd = pd.date_range('2001-01-01', '2002-12-31')
    tt = pd.DataFrame({'codigo': 'X', 'data': dd, 'chuva_e': 1.0, 'chuva_s': 2.0, 'tmax_e': 30.0, 'tmax_s': 31.0})
    tt.loc[40, 'chuva_s'] = np.nan                          # fevereiro de 2001 incompleto
    mc = mensal_tab(tt, 'chuva', 1.0, 1)                   # regra antiga (100%): fevereiro sai
    m9 = mensal_tab(tt, 'chuva')                            # emenda 11 (≥ 90%): fevereiro fica, total dos 27 dias pareados
    assert len(m9) == 24 and np.allclose(m9.chuva_e[m9.data == '2001-02-01'], 27), m9.head()
    assert len(mc) == 23 and np.allclose(mc.chuva_e[mc.data == '2001-01-01'], 31) and \
        np.allclose(mc.chuva_s[mc.data == '2001-03-01'], 62) and not (mc.data == '2001-02-01').any(), mc.head()
    mt = mensal_tab(tt, 'tmax')
    assert len(mt) == 24 and np.allclose(mt.tmax_e, 30) and np.allclose(mt.tmax_s, 31) and np.allclose(mt.ae, 0)
    pe = por_estacao(mc.assign(chuva_s=mc.chuva_s * 1.1), 'chuva', minimo=(12, 6), min_anom=12)
    assert len(pe) == 1 and abs(pe.vies.iloc[0] - (2.2 * 31 - 31)) < 3, pe
    # emenda 11: mês com 90% dos dias e falhas curtas vale; com falha de 5 dias seguidos (no meio ou no fim) não
    t3 = pd.DataFrame({'codigo': 'X', 'data': pd.date_range('2005-04-01', '2005-06-30'), 'tmax_e': 30.0, 'tmax_s': 31.0})
    fora = pd.to_datetime(['2005-04-05', '2005-04-15', '2005-04-25'] + [f'2005-05-{d:02d}' for d in range(10, 15)] +
                          [f'2005-06-{d:02d}' for d in range(26, 31)])
    t3.loc[t3.data.isin(fora), 'tmax_s'] = np.nan
    m90 = mensal_tab(t3, 'tmax')
    assert list(m90.data.dt.month) == [4], m90                 # maio (falha de 5 no meio) e junho (5 no fim) saem
    assert mensal_tab(t3, 'tmax', 1.0, 1).empty
    assert list(mensal_tab(t3, 'tmax', 0.8, 6).data.dt.month) == [4, 5, 6]
    # emenda 12: no máximo 3 dias seguidos; 4 seguidos já tira o mês
    t4 = pd.DataFrame({'codigo': 'Y', 'data': pd.date_range('2005-07-01', '2005-08-31'), 'tmax_e': 30.0, 'tmax_s': 31.0})
    t4.loc[t4.data.isin(pd.date_range('2005-07-10', '2005-07-12')) | t4.data.isin(pd.date_range('2005-08-10', '2005-08-13')),
           'tmax_s'] = np.nan
    assert list(mensal_tab(t4, 'tmax').data.dt.month) == [7], mensal_tab(t4, 'tmax')
    # emenda 12: janela das horas
    h = pd.DataFrame({'data': np.repeat(pd.to_datetime(['2005-01-01', '2005-01-02']), 24), 'h': np.tile(np.arange(24), 2),
                      'tmax': 25.0, 'tmin': 15.0})
    h.loc[(h.data == '2005-01-02') & (h.h == 18), 'tmax'] = np.nan       # falta 1 hora na janela da máxima
    h.loc[(h.data == '2005-01-02') & (h.h == 2), 'tmin'] = np.nan        # falta 1 hora FORA da janela da mínima
    dj = janela(h, h.groupby('data')[['tmax', 'tmin']].max())
    assert np.isnan(dj.tmax_j.iloc[1]) and dj.tmax_j.iloc[0] == 25 and (dj.tmin_j == 15).all(), dj
    # emenda 12: falta não aleatória (falta nos dias de anomalia alta é marcada; falta ao acaso não)
    rng2 = np.random.default_rng(5)
    n = 2000
    a_s = pd.Series(rng2.normal(0, 1, n)).rolling(3, min_periods=1).mean().to_numpy()
    base = pd.DataFrame({'codigo': 'A', 'as': a_s, 'tmax_e': 30.0})
    mnar = base.copy()
    mnar.loc[a_s > 0.8, 'tmax_e'] = np.nan
    mcar = base.assign(codigo='B')
    mcar.loc[rng2.random(n) < 0.1, 'tmax_e'] = np.nan
    fn = falta_nao_aleatoria(pd.concat([mnar, mcar]), 'tmax').set_index('codigo')
    assert fn.marcada['A'] and not fn.marcada['B'], fn
    # emenda 13: ea pelo ponto de orvalho e pressão (Td = 20 °C → 2,338 kPa; 1013 hPa → 101,3 kPa; < 20 h → vazio)
    hv = pd.DataFrame({'data': np.repeat(pd.to_datetime(['2005-01-01', '2005-01-02']), 24), 'h': np.tile(np.arange(24), 2),
                       'td': 20.0, 'p': 1013.0})
    hv.loc[(hv.data == '2005-01-02') & (hv.h < 6), 'td'] = np.nan
    vp = vapor_pressao(hv, pd.DataFrame(index=pd.to_datetime(['2005-01-01', '2005-01-02'])), 0.0)
    assert abs(vp.ea.iloc[0] - 2.338) < 0.002 and np.isnan(vp.ea.iloc[1]) and abs(vp.p.iloc[1] - 101.3) < 1e-6, vp
    assert abs(vp.p_fao.iloc[0] - 101.3) < 1e-6 and abs(ea_fao(25.0, 25.0, 50.0) - 0.5 * 3.168) < 0.002
    # emenda 12: mesmos meses de 2026
    global MESES_2026
    MESES_2026 = [1, 2]
    dd = pd.Series(pd.to_datetime(['2010-01-05', '2010-03-05', '2026-01-05']))
    assert list(no_periodo(dd, MESMOS)) == [True, False, False] and list(no_periodo(dd, '2026')) == [False, False, True]
    MESES_2026 = list(range(1, 13))
    print('D37 M1 sintético: ok (controle de qualidade, deslocamento do dia, anomalias, escala mensal, regra do mês, '
          'janela das horas, falta não aleatória, mesmos meses, pressão de vapor e pressão)', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D37M1_SINTETICO') == '1':
        sys.exit(0)
    sys.exit({'dados': dados, 'extrair': extrair, 'analise': analise}[sys.argv[1]]() or 0)
