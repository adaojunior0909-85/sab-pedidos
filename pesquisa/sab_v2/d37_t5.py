# D37 T5 (emenda 8 de pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md): SAB × GLEAM 4.3a por bacia do CAMELS-BR. Só leitura.
# Roda na fila do GitHub. Usuário e senha do GLEAM só nos segredos GLEAM_USUARIO/GLEAM_SENHA (nunca impressos).
#   baixar:  SFTP aether.ugent.be:2225, arquivos mensais 1980–2025 de E (evapotranspiração real), Et (transpiração),
#            Eb (evaporação do solo), SMs (umidade do solo superficial) e SMrz (zona das raízes); um arquivo por vez,
#            média na bacia (centros de pixel de 0,1° dentro do polígono, peso cos(lat)), arquivo apagado em seguida
#            → grandes/d37_resto/gleam/<ano>.csv
#   t5:      T5a evapotranspiração real anual × GLEAM (atual × SAB_V2/T2 fora da amostra); T5b transpiração mensal × Et e
#            × Eb (a banda é evaporação do solo?); T5c umidade do solo mensal × SMs e SMrz (valor e anomalias)
#            → pesquisa/resultados_d37/T5.md e T5_quadro.csv
#     python pesquisa/sab_v2/d37_t5.py baixar|t5       (D37T5_SINTETICO=1: só o teste sintético)
import calendar
import glob
import json
import os
import subprocess
import sys
import tempfile
import time

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (RAIZ, PESQ, AQUI, os.path.join(PESQ, 'chuva'), os.path.join(PESQ, 'solo'), os.path.join(PESQ, 'escoamento')):
    sys.path.insert(0, p)
import d37_aprovacao as D37  # noqa: E402
import d37_resto as R  # noqa: E402

GRANDES = os.path.join(RAIZ, 'grandes', 'd37_resto')
PASTA = os.path.join(GRANDES, 'gleam')
SAIDA = os.path.join(PESQ, 'resultados_d37')
HOST, PORTA = os.environ.get('GLEAM_HOST', 'aether.ugent.be'), int(os.environ.get('GLEAM_PORTA', '2225'))
VERSAO = 'v4.3a'
VARS = ['E', 'Et', 'Eb', 'SMs', 'SMrz']
ANOS = range(1980, 2026)
CAIXA = (-34.5, 6.0, -74.5, -28.0)          # lat min, lat max, lon min, lon max (Brasil com folga)
D37.QUADRO['r_anom'] = ('r das anomalias', 0.02, False, False)


# ================================================================ média na bacia
def pesos_bacias(lat, lon, feats):
    """→ {id: (índices i, índices j, pesos)}: centros de pixel dentro do polígono, peso cos(lat); bacia menor que um
    pixel → o pixel mais perto do ponto representativo."""
    try:
        import shapely
        from shapely.geometry import shape
    except ImportError:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'shapely'], check=True)
        import shapely
        from shapely.geometry import shape
    LA, LO = np.meshgrid(lat, lon, indexing='ij')
    out = {}
    for fe in feats:
        g = shape(fe['geometry'])
        x0, y0, x1, y1 = g.bounds
        ii = np.where((lat >= y0 - 0.1) & (lat <= y1 + 0.1))[0]
        jj = np.where((lon >= x0 - 0.1) & (lon <= x1 + 0.1))[0]
        if len(ii) and len(jj):
            sub = shapely.contains_xy(g, LO[np.ix_(ii, jj)], LA[np.ix_(ii, jj)])
            a, b = np.nonzero(sub)
            i, j = ii[a], jj[b]
        else:
            i = j = np.array([], int)
        if len(i) == 0:
            pt = g.representative_point()
            i, j = np.array([np.abs(lat - pt.y).argmin()]), np.array([np.abs(lon - pt.x).argmin()])
        out[str(fe['properties']['id'])] = (i, j, np.cos(np.radians(lat[i])))
    return out


def media_bacias(campo, P):
    """campo: (tempo, lat, lon) com NaN fora da terra → {id: vetor no tempo} (média ponderada dos pixels com valor)."""
    res = {}
    for k, (i, j, w) in P.items():
        v = campo[:, i, j]
        ok = np.isfinite(v)
        ww = np.where(ok, w[None, :], 0)
        with np.errstate(all='ignore'):
            res[k] = np.where(ww.sum(1) > 0, np.nansum(np.where(ok, v, 0) * ww, 1) / ww.sum(1), np.nan)
    return res


def para_mm_mes(v, unidade, ano):
    """Fluxos mensais do GLEAM em mm/mês; se o arquivo disser mm/dia, multiplica pelos dias do mês."""
    u = (unidade or '').lower().replace(' ', '')
    if 'day' in u or 'dia' in u or '/d' in u:
        dias = np.array([calendar.monthrange(ano, m)[1] for m in range(1, v.shape[0] + 1)], float)
        return v * dias[:, None, None]
    return v


def ler_nc(arq, var):
    import xarray as xr
    with xr.open_dataset(arq) as ds:
        nome = var if var in ds else [v for v in ds.data_vars if ds[v].ndim == 3][0]
        da = ds[nome]
        dl = [d for d in da.dims if d.lower().startswith('lat')][0]
        do = [d for d in da.dims if d.lower().startswith('lon')][0]
        dt = [d for d in da.dims if d not in (dl, do)][0]
        da = da.transpose(dt, dl, do).sortby(dl).sortby(do)
        da = da.sel({dl: slice(CAIXA[0], CAIXA[1]), do: slice(CAIXA[2], CAIXA[3])})
        v = da.values.astype('float32')
        v[~np.isfinite(v) | (np.abs(v) > 1e5)] = np.nan
        return da[dl].values, da[do].values, v, da.attrs.get('units', '')


# ================================================================ baixar (SFTP)
def _baixar():
    R.restaurar()
    try:
        import paramiko
    except ImportError:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'paramiko'], check=True)
        import paramiko
    usuario, senha = os.environ.get('GLEAM_USUARIO', '').strip(), os.environ.get('GLEAM_SENHA', '')
    if not usuario or not senha:
        print('❌ Faltam os segredos GLEAM_USUARIO/GLEAM_SENHA', flush=True)
        return 1
    os.makedirs(PASTA, exist_ok=True)
    falta = [a for a in ANOS if not os.path.exists(os.path.join(PASTA, f'{a}.csv'))]
    print(f'   {len(ANOS) - len(falta)} de {len(ANOS)} anos prontos', flush=True)
    if not falta:
        print('✅ GLEAM por bacia pronto', flush=True)
        return 0
    fim = R.limite()
    feats = json.load(open(os.path.join(PESQ, 'dados', 'camels_d12', 'bacias.geojson'), encoding='utf-8'))['features']
    tr = paramiko.Transport((HOST, PORTA))
    tr.banner_timeout = 60
    tr.connect(username=usuario, password=senha)
    sftp = paramiko.SFTPClient.from_transport(tr)
    P, unidades = None, {}
    tmp = tempfile.mkdtemp(prefix='gleam_')
    for ano in falta:
        if time.time() > fim:
            print('Tempo desta vez acabou; a próxima retoma daqui.', flush=True)
            sftp.close(), tr.close()
            raise SystemExit(3)
        tab = None
        for var in VARS:
            remoto = f'data/{VERSAO}/monthly/{var}/{var}_{ano}_GLEAM_{VERSAO}_MO.nc'
            local = os.path.join(tmp, f'{var}_{ano}.nc')
            t0 = time.time()
            for k in range(4):
                try:
                    sftp.get(remoto, local)
                    break
                except Exception as e:  # noqa: BLE001
                    print(f'   ⚠️ {var} {ano}: {type(e).__name__}; de novo', flush=True)
                    time.sleep(20 * (k + 1))
            else:
                raise RuntimeError(f'GLEAM {var} {ano} não baixou')
            mb = os.path.getsize(local) / 1e6
            lat, lon, v, un = ler_nc(local, var)
            os.remove(local)
            unidades[var] = un
            if var in ('E', 'Et', 'Eb'):
                v = para_mm_mes(v, un, ano)
            if P is None:
                P = pesos_bacias(lat, lon, feats)
                print(f'   grade do GLEAM no recorte: {len(lat)} × {len(lon)}; lat {lat[0]:.3f}…{lat[-1]:.3f}, '
                      f'lon {lon[0]:.3f}…{lon[-1]:.3f}; {len(P)} bacias', flush=True)
            m = media_bacias(v, P)
            d = pd.DataFrame([(k, ano, mes + 1, val) for k, s in m.items() for mes, val in enumerate(s)],
                             columns=['id', 'ano', 'mes', f'gleam_{var}'])
            tab = d if tab is None else tab.merge(d, on=['id', 'ano', 'mes'], how='outer')
            print(f'   {var} {ano}: {mb:.0f} MB em {time.time() - t0:.0f} s; unidade "{un}"', flush=True)
        tab.to_csv(os.path.join(PASTA, f'{ano}.csv'), index=False)
    json.dump(unidades, open(os.path.join(PASTA, 'unidades.json'), 'w'))
    sftp.close()
    tr.close()
    print('✅ GLEAM por bacia pronto', flush=True)
    return 0


# ================================================================ análise
def ler_gleam():
    arqs = sorted(glob.glob(os.path.join(PASTA, '[0-9]*.csv')))
    if not arqs:
        return None
    g = pd.concat([pd.read_csv(a) for a in arqs], ignore_index=True)
    g['id'] = g.id.astype(int)
    return g


def anomalia_mensal(df, col):
    return df[col] - df.groupby(['id', 'mes'])[col].transform('mean')


def bloco(x, col_o, cols_s, nome, per, escala, minimo):
    C, PU = D37.conjunto_longo(x, 'id', col_o, cols_s, nome, escala, per, minimo=minimo)
    return pd.DataFrame(C), PU


def comparar(PA, PB, metricas, nome, per, rotulos):
    """Quadro do D35 (blocos de 2°, Holm) entre duas colunas; 'Atual'/'SAB_V2' da tabela ganham os rótulos dados."""
    q = D37.quadro(PA, PB, metricas)
    q.insert(0, 'periodo', per)
    q.insert(0, 'teste', nome)
    T = D37.tabela_quadro(q)
    T[0] = T[0].replace('| Atual | SAB_V2 |', f'| {rotulos[0]} | {rotulos[1]} |')
    return q, T


def t5(d=None, g=None, tt=None):
    if g is None:
        R.restaurar()
    import d12_tabela as T
    g = ler_gleam() if g is None else g
    L = [f'# D37 T5: SAB × GLEAM {VERSAO} por bacia do CAMELS-BR ({D37.agora()}, Brasília)', '',
         'Regras: emenda 8 de `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md` (fixada antes de rodar). Só leitura. GLEAM é '
         'modelo (referência, não verdade). Média na bacia: centros de pixel de 0,1° dentro do polígono, peso cos(lat).', '']
    if g is None:
        escrever(L + ['GLEAM ainda não baixado (`baixar`).'])
        return
    d = T.montar(com_vazao=False) if d is None else d
    d = d[['id', 'ano', 'mes', 'et_real', 'transpiracao', 'solo_0_5', 'solo_0_100', 'regiao_ibge']].copy()
    d['id'] = d.id.astype(int)
    x = D37.com_estratos(d.merge(g, on=['id', 'ano', 'mes'], how='inner'))
    L += [f'Bacias com GLEAM: {x.id.nunique()}; meses {x.ano.min()}–{x.ano.max()}.', '']
    QQ = []

    # ---- T5a evapotranspiração real anual (ano hidrológico)
    tt = R.t2_fora_da_amostra() if tt is None else tt
    ga = R.ano_hidrologico(g.rename(columns={'gleam_E': 'gE'})[['id', 'ano', 'mes', 'gE']].dropna(), 'gE')
    tt = tt.assign(id=tt.id.astype(int))
    xa = D37.com_estratos(tt.merge(ga, on=['id', 'ano_h']))
    L += ['## T5a. Evapotranspiração real anual × GLEAM (E), atual × SAB_V2 (T2 fora da amostra)', '']
    for per, sel in (('1981–2000', xa.ano_h <= 2000), ('2001–2018', xa.ano_h.between(2001, 2018))):
        xs = xa[sel]
        if xs.id.nunique() < 10:
            continue
        C, PU = bloco(xs, 'gE', {'atual (SAB_V1)': 'et', 'SAB_V2 (T2)': 'T2'}, 'T5a', per, 'anual', 3)
        q, TQ = comparar(PU['atual (SAB_V1)'], PU['SAB_V2 (T2)'], ['abs_vies_pct', 'mae', 'r', 'kge'], 'T5a', per,
                         ('Atual', 'SAB_V2'))
        QQ.append(q)
        L += [f'### {per} ({xs.id.nunique()} bacias)', '',
              f'**Leitura (regra fixada; principal |viés| %): {D37.recomendar(q, "|viés| %")}.**', ''] + \
            D37.tabela_conjunto(C, 'mm/ano', 0) + [''] + TQ + ['']
    a = d.assign(ano_h=np.where(d.mes >= 10, d.ano + 1, d.ano))
    ae = R.ano_hidrologico(d[['id', 'ano', 'mes', 'et_real']].dropna(), 'et_real').merge(ga, on=['id', 'ano_h'])
    ae = D37.com_estratos(ae.merge(a.drop_duplicates('id')[['id', 'regiao_ibge']], on='id'))
    s = ae[ae.ano_h.between(2019, 2025)]
    if s.id.nunique() >= 10:
        C, _ = bloco(s, 'gE', {'atual (SAB_V1)': 'et_real'}, 'T5a', '2019–2025', 'anual', 3)
        L += ['### 2019–2025, só o atual (o T2 na grade ainda não existe; ver `registro/FALTA_SAB_V2.md`)', ''] + \
            D37.tabela_conjunto(C, 'mm/ano', 0) + ['']

    # ---- T5b transpiração mensal: × Et e × Eb
    L += ['## T5b. Transpiração mensal (`Transpiracao_Planta_mm`) × GLEAM transpiração (Et) e × evaporação do solo (Eb)',
          '', 'O dicionário diz que a banda vem do `evaporation_from_bare_soil_sum` do ERA5-Land. Regra fixada: a banda é '
          '**evaporação do solo** se o r com Eb for maior que com Et (quadro "melhora", p Holm < 0,05) no Brasil e sem '
          '"veto" em nenhuma região.', '']
    veredito = {}
    for per, sel in (('1980–2000', x.ano <= 2000), ('2001–2025', x.ano >= 2001)):
        xs = x[sel].dropna(subset=['transpiracao', 'gleam_Et', 'gleam_Eb'])
        if xs.id.nunique() < 10:
            continue
        C1, P1 = bloco(xs, 'gleam_Et', {'SAB × Et': 'transpiracao'}, 'T5b', per, 'mensal', 24)
        C2, P2 = bloco(xs, 'gleam_Eb', {'SAB × Eb': 'transpiracao'}, 'T5b', per, 'mensal', 24)
        q, TQ = comparar(P1['SAB × Et'], P2['SAB × Eb'], ['r'], 'T5b r: Et → Eb', per, ('× Et', '× Eb'))
        QQ.append(q)
        br = q[(q.estrato == 'Brasil')]
        reg = q[q.estrato == 'região']
        ok = (not br.empty) and (br.situacao.iloc[0] == 'melhora') and not (reg.situacao == 'veto').any()
        veredito[per] = ok
        L += [f'### {per} ({xs.id.nunique()} bacias)', '',
              f'**Leitura (regra fixada): {"a banda se comporta como EVAPORAÇÃO DO SOLO" if ok else "não confirmado que é evaporação do solo"}.**',
              ''] + D37.tabela_conjunto(pd.concat([C1, C2]), 'mm/mês', 1) + [''] + TQ + ['']
        fr = xs.groupby(['regiao']).apply(lambda z: pd.Series({
            'SAB transpiração / ET real (%)': 100 * z.transpiracao.sum() / z.et_real.sum(),
            'GLEAM Et / E (%)': 100 * z.gleam_Et.sum() / z.gleam_E.sum(),
            'GLEAM Eb / E (%)': 100 * z.gleam_Eb.sum() / z.gleam_E.sum(),
            'SAB transpiração (mm/ano)': 12 * z.transpiracao.mean(), 'GLEAM Et (mm/ano)': 12 * z.gleam_Et.mean()}))
        L += ['Parte da evapotranspiração real (soma no período):', '', '| Região | ' + ' | '.join(fr.columns) + ' |',
              '|' + '---|' * (len(fr.columns) + 1)] + \
            [f'| {i} | ' + ' | '.join(f'{v:.0f}' for v in r) + ' |' for i, r in fr.iterrows()] + ['']

    # ---- T5c umidade do solo mensal (segunda verdade independente do U, só o atual)
    L += ['## T5c. Umidade volumétrica do solo mensal × GLEAM (SMs ↔ 0–5 cm; SMrz ↔ 0–100 cm), atual', '',
          'A profundidade da zona das raízes do GLEAM não é 0–100 cm: vale o r das anomalias (o ritmo); o viés é só '
          'informativo.', '']
    for sab, gl, nome in (('solo_0_5', 'gleam_SMs', '0–5 cm × SMs'), ('solo_0_100', 'gleam_SMrz', '0–100 cm × SMrz')):
        for per, sel in (('1980–2000', x.ano <= 2000), ('2001–2025', x.ano >= 2001)):
            xs = x[sel].dropna(subset=[sab, gl]).copy()
            if xs.id.nunique() < 10:
                continue
            xs['ao'], xs['as_'] = anomalia_mensal(xs, gl), anomalia_mensal(xs, sab)
            C, _ = bloco(xs, gl, {'atual (SAB_V1)': sab}, 'T5c', per, 'mensal', 24)
            CA, _ = bloco(xs, 'ao', {'atual, anomalias': 'as_'}, 'T5c', per, 'mensal', 24)
            CA = CA[['estrato', 'valor', 'versao', 'unidades', 'r', 'r_med']]
            L += [f'### {nome}, {per} ({xs.id.nunique()} bacias)', ''] + D37.tabela_conjunto(C, 'm³/m³', 3) + \
                ['', '| Estrato | Unidades | r das anomalias | r mediano das anomalias |', '|---|---|---|---|'] + \
                [f'| {r.valor} | {r.unidades} | {D37.f(r.r, 3)} | {D37.f(r.r_med, 3)} |' for r in CA.itertuples()] + ['']
    if QQ:
        pd.concat(QQ, ignore_index=True).to_csv(os.path.join(SAIDA, 'T5_quadro.csv'), index=False)
    L.insert(4, f'**Resumo:** T5b (a banda de transpiração é evaporação do solo?): '
             + '; '.join(f'{k}: {"sim" if v else "não confirmado"}' for k, v in veredito.items()) + '.')
    L.insert(5, '')
    escrever(L)


def escrever(L):
    os.makedirs(SAIDA, exist_ok=True)
    open(os.path.join(SAIDA, 'T5.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L[:40]), flush=True)


# ================================================================ teste sintético
def sintetico():
    # 1) pesos: quadrado de 1° × 1° cobre 100 centros de 0,1°; bacia minúscula cai no pixel mais perto
    lat = np.round(np.arange(-34.45, 5.96, 0.1), 2)
    lon = np.round(np.arange(-74.45, -27.95, 0.1), 2)
    fe = [{'geometry': {'type': 'Polygon', 'coordinates': [[[-50, -20], [-49, -20], [-49, -19], [-50, -19], [-50, -20]]]},
           'properties': {'id': '1'}},
          {'geometry': {'type': 'Polygon', 'coordinates': [[[-50.01, -20.01], [-50.0, -20.01], [-50.0, -20.0], [-50.01, -20.0],
                                                             [-50.01, -20.01]]]}, 'properties': {'id': '2'}}]
    P = pesos_bacias(lat, lon, fe)
    assert len(P['1'][0]) == 100, len(P['1'][0])
    assert len(P['2'][0]) == 1
    campo = np.full((2, len(lat), len(lon)), np.nan, np.float32)
    campo[:, P['1'][0], P['1'][1]] = 3.0
    m = media_bacias(campo, P)
    assert np.allclose(m['1'], 3.0)
    # 2) unidade: mm/dia → mm/mês
    v = np.ones((12, 1, 1))
    assert para_mm_mes(v, 'mm/day', 2024)[1, 0, 0] == 29 and para_mm_mes(v, 'mm/month', 2024)[1, 0, 0] == 1
    # 3) análise: transpiração do SAB = Eb + ruído → o veredito tem de dar "evaporação do solo"
    rng = np.random.default_rng(1)
    b = pd.read_csv(os.path.join(PESQ, 'dados', 'camels_d12', 'bacias.csv')).rename(columns={'gauge_id': 'id'})
    ids = b.id.astype(int).to_numpy()[:120]
    regs = np.array(['Norte', 'Nordeste', 'Sudeste', 'Sul', 'Centro-Oeste'])[np.arange(len(ids)) % 5]
    linhas = []
    for k, i in enumerate(ids):
        for ano in range(1995, 2006):
            for mes in range(1, 13):
                Eb, Et = rng.gamma(4, 5), rng.gamma(9, 8)
                E = Eb + Et + 10
                linhas.append((i, ano, mes, E, Et, Eb, 0.3 + rng.normal(0, .03), 0.35 + rng.normal(0, .03), regs[k],
                               E * 1.05, Eb * 1.1 + rng.normal(0, 2), 0.28 + rng.normal(0, .03), 0.33 + rng.normal(0, .03)))
    S = pd.DataFrame(linhas, columns=['id', 'ano', 'mes', 'gleam_E', 'gleam_Et', 'gleam_Eb', 'gleam_SMs', 'gleam_SMrz',
                                      'regiao_ibge', 'et_real', 'transpiracao', 'solo_0_5', 'solo_0_100'])
    g = S[['id', 'ano', 'mes', 'gleam_E', 'gleam_Et', 'gleam_Eb', 'gleam_SMs', 'gleam_SMrz']]
    d = S[['id', 'ano', 'mes', 'et_real', 'transpiracao', 'solo_0_5', 'solo_0_100', 'regiao_ibge']]
    ga = R.ano_hidrologico(g.rename(columns={'gleam_E': 'gE'})[['id', 'ano', 'mes', 'gE']], 'gE')
    tt = ga.rename(columns={'gE': 'x'}).assign(et=lambda z: z.x * 1.1, T2=lambda z: z.x * 1.01, avaliacao=1)
    tt = tt.merge(d.drop_duplicates('id')[['id', 'regiao_ibge']], on='id').drop(columns='x')
    global SAIDA
    antes, SAIDA = SAIDA, tempfile.mkdtemp()
    t5(d=d, g=g, tt=tt)
    txt = open(os.path.join(SAIDA, 'T5.md'), encoding='utf-8').read()
    SAIDA = antes
    assert 'a banda se comporta como EVAPORAÇÃO DO SOLO' in txt, txt[:3000]
    assert '2001–2018' in txt or '1981–2000' in txt
    print('✅ teste sintético do T5 ok', flush=True)


if __name__ == '__main__':
    if os.environ.get('D37T5_SINTETICO') == '1':
        sintetico()
        sys.exit(0)
    modo = sys.argv[1] if len(sys.argv) > 1 else 't5'
    sintetico()
    sys.exit(_baixar() if modo == 'baixar' else (t5() or 0))
