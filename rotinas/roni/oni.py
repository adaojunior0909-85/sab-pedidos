# ONI (Oceanic Niño Index, o índice "legado" do CPC) ao lado do RONI, só para REGISTRO E CONFERÊNCIA (30/11/2026).
# Não muda nada do que o usuário recebe: o painel e o e-mail continuam pelo RONI oficial (asset RONI_CPC_v6), que é o
# índice oficial do CPC desde 01/02/2026. O ONI continua publicado pelo CPC e é o que a literatura anterior a 2026 usa.
#
# O que faz (chamado por rodar_roni.py depois do 02_auditoria_roni_cpc.py, na mesma pasta de resultado):
#   1. ONI OFICIAL (ERSSTv6): a tabela de 1 casa decimal da página do CPC
#      https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/oni/v6/ é a referência das fases (como a
#      tabela oficial é para o RONI). O arquivo https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt (2 casas;
#      SEAS YR TOTAL ANOM) serve de conferência: com 2 casas, um valor terminado em 5 (ex.: 0,95) é empate e não diz a
#      1 casa do site (que vem da precisão completa: 0,95 -> 0,9 em AMJ/2026). Sem a página, a 1 casa sai do arquivo e
#      os empates ficam marcados. Os 2 últimos trimestres são estimativa: o CPC avisa que podem mudar até 2 meses.
#   2. RÉPLICA SAB: a média móvel centrada de 3 meses da anomalia do Niño 3.4 do OISST (a mesma série mensal que o
#      02_auditoria extrai para a réplica do RONI, ponderada pela área). Anomalia pelo método do CPC: base de 30 anos
#      centrada, trocada a cada 5 anos (1950-1955 -> 1936-1965; bloco que começa no ano Y, de 1956 em diante -> Y-15 a
#      Y+14), até a base mais recente em uso pelo CPC (BASE_RECENTE). O OISST começa em set/1981: blocos cuja base
#      começa antes de 1982 usam 1982-2011 e ficam marcados ("base aproximada").
#   3. FASES: El Niño / La Niña quando o índice (1 casa decimal) fica >= +0,5 / <= -0,5 em pelo menos 5 trimestres
#      seguidos (a regra do CPC, a mesma para o ONI e o RONI); o resto é neutro.
#   4. SAÍDAS na pasta da rotina: ONI_CPC.csv (oficial), ONI_RONI.csv (trimestre a trimestre: ONI oficial, réplica,
#      RONI oficial e as três fases) e ONI_RONI.md (réplica x oficial, ONI x RONI, episódios em que as fases diferem).
import io
import os
import re
import urllib.request

import numpy as np
import pandas as pd

URL_ONI = 'https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt'
URL_ONI_V6 = 'https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/oni/v6/'
ORDEM = ['DJF', 'JFM', 'FMA', 'MAM', 'AMJ', 'MJJ', 'JJA', 'JAS', 'ASO', 'SON', 'OND', 'NDJ']
BASE_RECENTE = (1991, 2020)      # a base mais recente que o CPC declara em uso; trocar quando ele adotar 1996-2025
INICIO_OISST = 1982              # primeiro ano completo do OISST v2.1
LIMIAR, MIN_TRIMESTRES = 0.5, 5


def arredondar(x, casas=1):
    """Meio para longe do zero (como o CPC e o Earth Engine): 0,45 -> 0,5; -0,45 -> -0,5."""
    f = 10 ** casas
    return np.sign(x) * np.floor(np.abs(x) * f + 0.5 + 1e-9) / f


def base_cpc(ano, fim_recente=BASE_RECENTE[1]):
    """Base de 30 anos do CPC para o ano: (início, fim, exata?)."""
    if ano <= 1955:
        ini = 1936
    else:
        ini = 1956 + 5 * ((ano - 1956) // 5) - 15
    ini = min(ini, fim_recente - 29)
    if ini < INICIO_OISST:
        return INICIO_OISST, INICIO_OISST + 29, False
    return ini, ini + 29, True


def oni_replica(mensal, fim_recente=BASE_RECENTE[1]):
    """mensal: DataFrame com índice mensal (datas no dia 1) e a coluna sst_nino34 (°C). Devolve, por mês central:
    ONI_SAB (2 casas), base_SAB ('1991-2020' ou '1982-2011 (aproximada)')."""
    s = mensal['sst_nino34'].astype(float).copy()
    s.index = pd.DatetimeIndex(s.index).to_period('M').to_timestamp()
    s = s.reindex(pd.date_range(s.index.min(), s.index.max(), freq='MS'))
    anom = pd.Series(np.nan, index=s.index)
    rotulo = pd.Series('', index=s.index, dtype=object)
    for ano in sorted(set(s.index.year)):
        ini, fim, exata = base_cpc(ano, fim_recente)
        b = s[(s.index.year >= ini) & (s.index.year <= fim)]
        clima = b.groupby(b.index.month).mean()
        m = s.index.year == ano
        anom[m] = s[m].values - clima.reindex(s.index[m].month).values
        rotulo[m] = f'{ini}-{fim}' + ('' if exata else ' (aproximada)')
    tri = anom.rolling(3, center=True).mean()       # o valor fica no mês central (DJF = janeiro)
    return pd.DataFrame({'ONI_SAB': tri.round(2), 'base_SAB': rotulo})


def fases(valores):
    """Fase de cada trimestre (série em ordem, sem buracos): regra do CPC com o índice em 1 casa decimal."""
    v = arredondar(np.asarray(valores, dtype=float), 1)
    out = np.array(['Neutro'] * len(v), dtype=object)
    for sinal, nome in ((1, 'El Niño'), (-1, 'La Niña')):
        cond = (sinal * v >= LIMIAR - 1e-9) & np.isfinite(v)
        i = 0
        while i < len(v):
            if cond[i]:
                j = i
                while j < len(v) and cond[j]:
                    j += 1
                if j - i >= MIN_TRIMESTRES:
                    out[i:j] = nome
                i = j
            else:
                i += 1
    out[~np.isfinite(v)] = ''
    return out


def ler_oni_cpc(texto):
    t = pd.read_csv(io.StringIO(texto), sep=r'\s+')
    t = t.rename(columns={'SEAS': 'Trimestre', 'YR': 'ano', 'ANOM': 'ONI_CPC', 'TOTAL': 'Nino34_total_CPC'})
    t = t[t['Trimestre'].isin(ORDEM)].copy()
    t['mes'] = t['Trimestre'].map({x: i + 1 for i, x in enumerate(ORDEM)})
    return t[['ano', 'mes', 'Trimestre', 'Nino34_total_CPC', 'ONI_CPC']]


def baixar(url=URL_ONI):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (rotina RONI/ONI do SAB)'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode('utf-8', 'replace')


def baixar_oni():
    return baixar(URL_ONI)


def ler_tabela_site(html):
    """A tabela de 1 casa da página v6: cada ano seguido de até 12 números (DJF ... NDJ). Lê por fichas, sem depender
    do HTML: tira as marcas, troca vírgula decimal por ponto e pega 'ano' + os números que vêm logo depois."""
    t = re.sub(r'<[^>]+>', ' ', html)
    t = t.replace('&nbsp;', ' ').replace('&minus;', '-').replace('\u2212', '-')
    fichas = t.split()
    num = re.compile(r'^-?\d+[.,]\d$')
    linhas = []
    i = 0
    while i < len(fichas):
        f = fichas[i]
        if re.fullmatch(r'(19[5-9]\d|20\d\d)', f):
            vals, j = [], i + 1
            while j < len(fichas) and len(vals) < 12 and num.match(fichas[j]):
                vals.append(float(fichas[j].replace(',', '.')))
                j += 1
            if vals:
                linhas += [{'ano': int(f), 'mes': k + 1, 'ONI_site': v} for k, v in enumerate(vals)]
                i = j
                continue
        i += 1
    d = pd.DataFrame(linhas, columns=['ano', 'mes', 'ONI_site'])
    return d.drop_duplicates(['ano', 'mes'], keep='last')


def episodios(df, col_a, col_b):
    """Trechos seguidos em que a fase de col_a difere da de col_b."""
    dif = (df[col_a] != df[col_b]) & (df[col_a] != '') & (df[col_b] != '')
    out, i, n = [], 0, len(df)
    while i < n:
        if dif.iloc[i]:
            j = i
            while j < n and dif.iloc[j]:
                j += 1
            a, b = df.iloc[i], df.iloc[j - 1]
            out.append((f"{a['Trimestre']} {a['ano']}", f"{b['Trimestre']} {b['ano']}", j - i,
                        a[col_a], a[col_b]))
            i = j
        else:
            i += 1
    return out


def estatisticas(d, a, b):
    x = d[[a, b]].dropna()
    if x.empty:
        return None
    e = x[a] - x[b]
    fa, fb = fases(x[a].values), fases(x[b].values)
    return {'n': len(x), 'vies': e.mean(), 'max': e.abs().max(), 'ate01': (e.abs() <= 0.1 + 1e-9).mean(),
            'sinal': (np.sign(arredondar(x[a].values)) == np.sign(arredondar(x[b].values))).mean(),
            'fase': (fa == fb).mean(), 'r': x[a].corr(x[b])}


def rodar(mensal, pasta, texto_oni=None, html_site=None):
    """Devolve linhas de resumo para o painel. mensal = a série mensal do OISST do 02_auditoria (df)."""
    resumo = []
    if texto_oni is None:
        try:
            texto_oni = baixar_oni()
        except Exception as e:  # noqa: BLE001
            texto_oni = None
            resumo.append(f'ONI (arquivo de 2 casas): não baixou ({str(e)[:80]})')
    if html_site is None:
        try:
            html_site = baixar(URL_ONI_V6)
        except Exception as e:  # noqa: BLE001
            html_site = None
            resumo.append(f'ONI (página v6, 1 casa): não baixou ({str(e)[:80]}); a 1 casa sai do arquivo, empates marcados')
    cpc = ler_oni_cpc(texto_oni) if texto_oni else pd.DataFrame(columns=['ano', 'mes', 'Trimestre', 'Nino34_total_CPC', 'ONI_CPC'])
    site = ler_tabela_site(html_site) if html_site else pd.DataFrame(columns=['ano', 'mes', 'ONI_site'])
    cpc = cpc.merge(site, on=['ano', 'mes'], how='outer')
    # 1 casa oficial: a do site; sem ela, a do arquivo (empate = 2ª casa 5, marcado)
    empate = (np.abs(np.round(cpc['ONI_CPC'] * 100)) % 10 == 5) & cpc['ONI_site'].isna()
    cpc['ONI_CPC_1c'] = cpc['ONI_site'].where(cpc['ONI_site'].notna(), arredondar(cpc['ONI_CPC'].values, 1))
    cpc['fonte_1c'] = np.where(cpc['ONI_site'].notna(), 'pagina_v6', np.where(empate, 'arquivo_EMPATE', 'arquivo'))
    cpc = cpc.sort_values(['ano', 'mes']).reset_index(drop=True)
    cpc['estimativa'] = False
    if len(cpc):
        cpc.loc[cpc.index[-2:], 'estimativa'] = True            # o CPC avisa: podem mudar até 2 meses
    if len(site) and cpc['ONI_CPC'].notna().any():
        dif = (cpc['ONI_site'] - cpc['ONI_CPC']).abs()
        fora = int((dif > 0.05 + 1e-9).sum())
        resumo.append(f'ONI: página v6 ({len(site)} trimestres) × arquivo de 2 casas: '
                      + ('iguais dentro do arredondamento' if fora == 0 else f'⚠️ {fora} trimestre(s) diferem mais que 0,05 °C'))
    if len(cpc):
        cpc.to_csv(os.path.join(pasta, 'ONI_CPC.csv'), index=False)
    rep = oni_replica(mensal)
    rep25 = oni_replica(mensal, fim_recente=2025)
    rep['ONI_SAB_base_ate_2025'] = rep25['ONI_SAB']
    rep['ano'], rep['mes'] = rep.index.year, rep.index.month
    rep['Trimestre'] = [ORDEM[m - 1] for m in rep['mes']]
    arq_roni = os.path.join(pasta, 'RONI_CPC_v6.csv')
    roni = (pd.read_csv(arq_roni)[['ano', 'mes', 'RONI', 'RONI_2c']].rename(columns={'RONI': 'RONI_CPC'})
            if os.path.exists(arq_roni) else pd.DataFrame(columns=['ano', 'mes', 'RONI_CPC', 'RONI_2c']))
    chave = ['ano', 'mes']
    d = (cpc.drop(columns=['Trimestre'], errors='ignore')
         .merge(rep.reset_index(drop=True), on=chave, how='outer')
         .merge(roni, on=chave, how='outer').sort_values(chave).reset_index(drop=True))
    d['Trimestre'] = [ORDEM[int(m) - 1] for m in d['mes']]
    for col, fase in (('ONI_CPC_1c', 'fase_ONI_CPC'), ('RONI_CPC', 'fase_RONI_CPC'), ('ONI_SAB', 'fase_ONI_SAB')):
        d[fase] = ''
        ok = d[col].notna()
        if ok.any():
            # a regra precisa da série em ordem e sem buraco: aplica em cada trecho contínuo
            grupos = (ok != ok.shift()).cumsum()
            for _, g in d[ok].groupby(grupos[ok]):
                d.loc[g.index, fase] = fases(g[col].values)
    cols = ['ano', 'mes', 'Trimestre', 'ONI_CPC_1c', 'fonte_1c', 'estimativa', 'ONI_CPC', 'ONI_SAB', 'ONI_SAB_base_ate_2025', 'base_SAB', 'RONI_CPC',
            'RONI_2c', 'fase_ONI_CPC', 'fase_RONI_CPC', 'fase_ONI_SAB']
    d[[c for c in cols if c in d]].to_csv(os.path.join(pasta, 'ONI_RONI.csv'), index=False)

    L = ['# ONI (legado do CPC) ao lado do RONI (oficial desde 01/02/2026)', '',
         'Só registro e conferência: o painel e o e-mail continuam pelo RONI oficial. ONI = média de 3 meses da '
         'anomalia do Niño 3.4; RONI = a mesma anomalia menos a da faixa tropical (20S-20N), reescalada. Fases pela '
         'regra do CPC (±0,5 °C em 5 trimestres seguidos, índice com 1 casa decimal).', '']
    L += ['## 1. Réplica SAB (OISST) × ONI oficial do CPC', '',
          '| Período | Base da réplica | Trimestres | Viés (°C) | Maior diferença | Até 0,1 °C | Mesmo sinal | Mesma fase | r |',
          '|---|---|---|---|---|---|---|---|---|']
    exata = d['base_SAB'].astype(str).str.len().gt(0) & ~d['base_SAB'].astype(str).str.contains('aproximada')
    for nome, m, base in (('1982 até a base exata', ~exata & d['ONI_SAB'].notna(), '1982-2011 (aproximada)'),
                          ('base exata do CPC', exata, 'a do CPC (5 em 5 anos)')):
        s = estatisticas(d[m], 'ONI_SAB', 'ONI_CPC')
        if s:
            anos = d[m].dropna(subset=['ONI_SAB', 'ONI_CPC'])['ano']
            L.append(f"| {anos.min()}-{anos.max()} ({nome}) | {base} | {s['n']} | {s['vies']:+.2f} | {s['max']:.2f} | "
                     f"{100 * s['ate01']:.0f}% | {100 * s['sinal']:.0f}% | {100 * s['fase']:.0f}% | {s['r']:.3f} |")
    s25 = estatisticas(d[d['ano'] >= 2011], 'ONI_SAB_base_ate_2025', 'ONI_CPC')
    s20 = estatisticas(d[d['ano'] >= 2011], 'ONI_SAB', 'ONI_CPC')
    if s25 and s20:
        L += ['', f"Sensibilidade (2011 em diante): réplica com a base {BASE_RECENTE[0]}-{BASE_RECENTE[1]} → viés "
              f"{s20['vies']:+.2f}, maior diferença {s20['max']:.2f}; com a base trocando até 1996-2025 → viés "
              f"{s25['vies']:+.2f}, maior diferença {s25['max']:.2f}. A que ficar mais perto do oficial indica a base "
              'que o CPC está usando (só relato).']
    if not len(cpc):
        L += ['', '⚠️ O ONI oficial não foi baixado nesta execução: a tabela acima fica vazia.']
    n_emp = int((cpc['fonte_1c'] == 'arquivo_EMPATE').sum()) if len(cpc) else 0
    L += ['', 'ONI oficial de 1 casa (o das fases): ' + (
        'da página v6 do CPC em todos os trimestres.' if len(cpc) and (cpc['fonte_1c'] == 'pagina_v6').all() else
        f'do arquivo de 2 casas onde a página não veio; {n_emp} empate(s) (2ª casa 5) marcados em ONI_CPC.csv.')
        + ' Os 2 últimos trimestres são estimativa (o CPC avisa que podem mudar até 2 meses).']
    L += ['', '## 2. ONI × RONI (os dois oficiais do CPC)', '']
    so = d.dropna(subset=['ONI_CPC_1c', 'RONI_CPC'])
    if len(so):
        s = estatisticas(so, 'ONI_CPC_1c', 'RONI_CPC')
        L += [f"{s['n']} trimestres em comum ({so['ano'].min()}-{so['ano'].max()}): ONI − RONI médio "
              f"{s['vies']:+.2f} °C; maior diferença {s['max']:.2f} °C; mesma fase em {100 * s['fase']:.0f}%.", '',
              '| Ano | ONI − RONI médio (°C) | Trimestres em El Niño (ONI / RONI) | Em La Niña (ONI / RONI) |',
              '|---|---|---|---|']
        for ano, g in so.groupby('ano'):
            if ano < 1990:
                continue
            L.append(f"| {ano} | {(g['ONI_CPC_1c'] - g['RONI_CPC']).mean():+.2f} | "
                     f"{(g['fase_ONI_CPC'] == 'El Niño').sum()} / {(g['fase_RONI_CPC'] == 'El Niño').sum()} | "
                     f"{(g['fase_ONI_CPC'] == 'La Niña').sum()} / {(g['fase_RONI_CPC'] == 'La Niña').sum()} |")
        eps = episodios(so.reset_index(drop=True), 'fase_ONI_CPC', 'fase_RONI_CPC')
        L += ['', '### Trechos em que a fase muda conforme o índice', '',
              '| De | Até | Trimestres | Fase pelo ONI | Fase pelo RONI |', '|---|---|---|---|---|']
        L += [f'| {a} | {b} | {n} | {fa} | {fb} |' for a, b, n, fa, fb in eps]
        resumo.append(f"ONI × RONI: mesma fase em {100 * s['fase']:.0f}% de {s['n']} trimestres; "
                      f"{len(eps)} trecho(s) com fase diferente")
    else:
        L.append('Sem trimestres em comum nesta execução (falta o ONI oficial ou o RONI).')
    ultimos = d.dropna(subset=['ONI_SAB']).tail(6)
    L += ['', '## 3. Últimos trimestres (os 2 últimos: estimativa)', '',
          '| Trimestre | ONI oficial (1 casa) | ONI arquivo (2 casas) | ONI réplica | RONI oficial | Fase ONI | Fase RONI |',
          '|---|---|---|---|---|---|---|']
    for _, r in ultimos.iterrows():
        f = (lambda v: '' if pd.isna(v) else f'{v:+.2f}')
        L.append(f"| {r['Trimestre']} {r['ano']}{' *' if r.get('estimativa') == True else ''} | {f(r['ONI_CPC_1c'])} | "
                 f"{f(r['ONI_CPC'])} | {f(r['ONI_SAB'])} | {f(r['RONI_CPC'])} | "
                 f"{r['fase_ONI_CPC']} | {r['fase_RONI_CPC']} |")
    with open(os.path.join(pasta, 'ONI_RONI.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(L) + '\n')
    s = estatisticas(d[exata], 'ONI_SAB', 'ONI_CPC')
    if s:
        resumo.insert(0, f"ONI réplica × oficial (base exata): viés {s['vies']:+.2f} °C, maior diferença "
                         f"{s['max']:.2f}, mesma fase em {100 * s['fase']:.0f}%")
    return resumo
