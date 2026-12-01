# D32, contraprova do Sul (pedido do responsável em 01/12/2026; regra fixada ANTES de baixar os dados): a V1.8 da
# precipitação no Sul contra as estações TELEMÉTRICAS da ANA de 2026 (PR, SC e RS), que não entraram na calibração da
# V1.8 (o D6 usou o INMET). O D25 viu a V1.8 piorar o Sul (−0,8% → +8,8%), mas com só 4 estações convencionais (D31).
# Só leitura: serviço público da ANA e o Earth Engine (SAB_V1 de 2026 nos pixels das estações).
#   - dia da estação: data local da ANA, com ≥ 22 horas com dado; dia acima de 500 mm vira falta;
#   - alinhamento: entre "estação D ↔ SAB D−1, D ou D+1", o de maior correlação diária mediana (relatado);
#   - meses de janeiro a outubro de 2026 com ≥ 28 dias com estação e SAB; sai o mês com a estação < 1 mm e o SAB ≥ 50 mm
#     (estação parada);
#   - V1.8 = SAB × razão C3 do Sul do mês (d26_bordas.RAZAO_C3);
#   - o inventário da ANA traz ~2.000 telemétricas no Sul, muitas desativadas: entram só as que têm dado em outubro de
#     2026 (as outras não são consultadas nos outros meses). Os dados telemétricos são brutos (há estação travada em 0).
# REGRA: a V1.8 se confirma no Sul se o |viés| mensal da soma do Sul não piorar mais de 3 pontos E a mediana do |viés|
# por estação não piorar mais de 3 pontos. Também relata PR, SC, RS norte, RS sul e mês a mês (mm e %).
#     python pesquisa/d32_sul_ana.py        (D32_SINTETICO=1: só o teste sintético)
import json
import os
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
sys.path.insert(0, RAIZ)
API = 'https://telemetriaws1.ana.gov.br/ServiceANA.asmx'
GRANDES = os.path.join(RAIZ, 'grandes', 'd32')
ESTADOS = {'PR': 'PARAN%C3%81', 'SC': 'SANTA%20CATARINA', 'RS': 'RIO%20GRANDE%20DO%20SUL'}
MESES = list(range(1, 11))
SUL = 4


def campo(x, k):
    m = re.search(f'<{k}>(.*?)</{k}>', x, re.S)
    return m.group(1).strip() if m else ''


def baixar(url, tent=4):
    for t in range(tent):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception:  # noqa: BLE001
            time.sleep(5 * (t + 1))
    return ''


def estacoes():
    arq = os.path.join(GRANDES, 'estacoes.csv')
    if os.path.exists(arq):
        return pd.read_csv(arq, dtype={'codigo': str})
    L = []
    for uf, nome in ESTADOS.items():
        s = baixar(f'{API}/HidroInventario?codEstDE=&codEstATE=&tpEst=2&nmEst=&nmRio=&codSubBacia=&codBacia=&nmMunicipio='
                   f'&nmEstado={nome}&sgResp=&sgOper=&telemetrica=1')
        for x in re.findall(r'<Table[^>]*>(.*?)</Table>', s, re.S):
            if campo(x, 'TipoEstacaoTelemetrica') != '1':
                continue
            try:
                L.append({'codigo': campo(x, 'Codigo'), 'nome': campo(x, 'Nome'), 'uf': uf,
                          'lat': float(campo(x, 'Latitude')), 'lon': float(campo(x, 'Longitude'))})
            except ValueError:
                continue
    e = pd.DataFrame(L).drop_duplicates('codigo')
    os.makedirs(GRANDES, exist_ok=True)
    e.to_csv(arq, index=False)
    print(f'   {len(e)} estações telemétricas (PR, SC, RS)', flush=True)
    return e


def diario(registros):
    """registros: {'AAAA-MM-DD HH:MM:SS': mm}. Dia local com ≥ 22 horas com dado; > 500 mm vira falta."""
    if not registros:
        return {}
    s = pd.Series(registros)
    t = pd.to_datetime(s.index)
    df = pd.DataFrame({'dia': t.normalize(), 'hora': t.floor('h'), 'v': s.to_numpy()})
    g = df.groupby('dia')
    soma, horas = g.v.sum(), g.hora.nunique()
    ok = (horas >= 22) & (soma <= 500)
    return {d.strftime('%Y-%m-%d'): round(float(v), 1) for d, v in soma[ok].items()}


def mes_da_estacao(cod, mes):
    arq = os.path.join(GRANDES, 'ana', f'{cod}_{mes:02d}.json')
    if os.path.exists(arq):
        return json.load(open(arq))
    fim = pd.Timestamp(2026, mes, 1) + pd.offsets.MonthEnd(0) + pd.Timedelta(days=1)
    s = baixar(f'{API}/DadosHidrometeorologicos?codEstacao={cod}&dataInicio=01/{mes:02d}/2026&dataFim={fim:%d/%m/%Y}')
    reg = {}
    for x in re.findall(r'<DadosHidrometereologicos[^>]*>(.*?)</DadosHidrometereologicos>', s, re.S):
        dh, ch = campo(x, 'DataHora'), campo(x, 'Chuva')
        if dh and ch not in ('', None):
            try:
                reg[dh[:19]] = float(ch)
            except ValueError:
                pass
    d = {k: v for k, v in diario(reg).items() if k.startswith(f'2026-{mes:02d}')}
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    json.dump(d, open(arq, 'w'))
    return d


def baixar_tudo(e, limite):
    primeiro = [(c, 10) for c in e.codigo if not os.path.exists(os.path.join(GRANDES, 'ana', f'{c}_10.json'))]
    with ThreadPoolExecutor(4) as ex:
        for i in range(0, len(primeiro), 40):
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui.', flush=True)
                raise SystemExit(3)
            list(ex.map(lambda t: mes_da_estacao(*t), primeiro[i:i + 40]))
    ativas = [c for c in e.codigo if json.load(open(os.path.join(GRANDES, 'ana', f'{c}_10.json')))]
    print(f'   ANA: {len(ativas)} de {len(e)} estações com dado em outubro de 2026', flush=True)
    tarefas = [(c, m) for c in ativas for m in MESES if not os.path.exists(os.path.join(GRANDES, 'ana', f'{c}_{m:02d}.json'))]
    print(f'   ANA: faltam {len(tarefas)} estação-meses', flush=True)
    with ThreadPoolExecutor(4) as ex:
        for i in range(0, len(tarefas), 40):
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui.', flush=True)
                raise SystemExit(3)
            list(ex.map(lambda t: mes_da_estacao(*t), tarefas[i:i + 40]))
            print(f'   ANA: {min(i + 40, len(tarefas))} de {len(tarefas)}', flush=True)


def sab_nos_pixels(e, limite):
    import sab_pedido as sp
    sys.path.insert(0, os.path.join(AQUI, 'chuva'))
    import d17_pixels as P17
    P17.GRANDES = GRANDES
    DX, X0, Y0 = sp.TRANSFORM[0], sp.TRANSFORM[2], sp.TRANSFORM[5]
    e = e.assign(lin=((Y0 - e.lat) / DX).astype(int), col=((e.lon - X0) / DX).astype(int))
    e['pid'] = e.lin.astype(str) + '_' + e.col.astype(str)
    px = e.drop_duplicates('pid')[['pid', 'lin', 'col']].copy()
    px['lon'], px['lat'] = X0 + (px.col + 0.5) * DX, Y0 - (px.lin + 0.5) * DX
    px = px.reset_index(drop=True)
    os.makedirs(os.path.join(GRANDES, 'sab'), exist_ok=True)
    for k in range(0, len(px), P17.LOTE):
        if time.time() > limite:
            raise SystemExit(3)
        P17.um_lote('sab', 2026, k // P17.LOTE, px.iloc[k:k + P17.LOTE])
    L = []
    for arq in sorted(os.listdir(os.path.join(GRANDES, 'sab'))):
        z = np.load(os.path.join(GRANDES, 'sab', arq))
        for i, p in enumerate(z['pid']):
            L.append(pd.DataFrame({'pid': p, 'data': pd.to_datetime(z['data']), 's': np.where(z['val'][i] >= 0, z['val'][i] / 10, np.nan)}))
    s = pd.concat(L)
    return e, s


def medir(m, col):
    """|viés| (%) da soma e mediana do |viés| por estação; m: estação-mês com e (estação) e col."""
    soma = 100 * (m[col].sum() / m.e.sum() - 1)
    g = m.groupby('codigo')[['e', col]].sum()
    por = 100 * (g[col] / g.e.replace(0, np.nan) - 1)
    return soma, float(por.abs().median()), len(g)


def regra(ma, mv):
    """ma, mv: (viés da soma, mediana do |viés| por estação, n) do atual e da V1.8."""
    mot = []
    if abs(mv[0]) > abs(ma[0]) + 3:
        mot.append(f'|viés| da soma do Sul {abs(ma[0]):.1f}% → {abs(mv[0]):.1f}%')
    if mv[1] > ma[1] + 3:
        mot.append(f'mediana do |viés| por estação {ma[1]:.1f}% → {mv[1]:.1f}%')
    return not mot, mot


def sintetico():
    reg = {f'2026-01-01 {h:02d}:{q:02d}:00': 0.25 for h in range(24) for q in (0, 15, 30, 45)}
    reg.update({f'2026-01-02 {h:02d}:00:00': 1.0 for h in range(20)})          # só 20 horas: dia inválido
    d = diario(reg)
    assert d == {'2026-01-01': 24.0}, d
    m = pd.DataFrame({'codigo': list('aabb'), 'e': [100, 100, 50, 50], 'V17': [100, 100, 50, 50], 'V18': [110, 110, 55, 55]})
    a, v = medir(m, 'V17'), medir(m, 'V18')
    assert abs(v[0] - 10) < 1e-9 and abs(v[1] - 10) < 1e-9 and a[1] == 0
    assert regra(a, v)[0] is False and regra(a, medir(m.assign(V18=m.V18 / 1.1 * 1.02), 'V18'))[0] is True
    print('✅ teste sintético do D32: ok (dia com ≥ 22 horas, viés da soma e por estação, regra)', flush=True)


def main():
    import d26_bordas as B
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        sys.path.insert(0, os.path.join(AQUI, 'chuva'))
        import d17_pixels
        d17_pixels.GRANDES = GRANDES
        d17_pixels.restaurar()
    e = estacoes()
    baixar_tudo(e, limite)
    e, s = sab_nos_pixels(e, limite)
    L = []
    for c in e.codigo:
        for k in MESES:
            arq = os.path.join(GRANDES, 'ana', f'{c}_{k:02d}.json')
            if os.path.exists(arq):
                for dia, v in json.load(open(arq)).items():
                    L.append((c, dia, v))
    est = pd.DataFrame(L, columns=['codigo', 'data', 'e'])
    est['data'] = pd.to_datetime(est.data)
    x = est.merge(e[['codigo', 'pid', 'uf', 'lat']], on='codigo')
    base = s.set_index(['pid', 'data']).s
    cor = {}
    for lag in (-1, 0, 1):
        y = x.assign(s=base.reindex(pd.MultiIndex.from_arrays([x.pid, x.data + pd.Timedelta(days=lag)])).to_numpy()).dropna()
        cor[lag] = float(y.groupby('codigo').apply(lambda g: g.e.corr(g.s) if len(g) >= 200 else np.nan).median())
    lag = max(cor, key=cor.get)
    x['s'] = base.reindex(pd.MultiIndex.from_arrays([x.pid, x.data + pd.Timedelta(days=lag)])).to_numpy()
    x = x.dropna(subset=['e', 's'])
    x['mes'] = x.data.dt.month
    g = x.groupby(['codigo', 'mes'])
    m = g[['e', 's']].sum()[(g.size() >= 28).to_numpy()].reset_index()
    parada = (m.e < 1) & (m.s >= 50)
    m = m[~parada].merge(e[['codigo', 'uf', 'lat']], on='codigo')
    m['V17'] = m.s
    m['V18'] = m.s * m.mes.map(lambda k: B.RAZAO_C3[k][SUL])
    m['lugar'] = np.where(m.uf != 'RS', m.uf, np.where(m.lat < -30, 'RS sul', 'RS norte'))
    ma, mv = medir(m, 'V17'), medir(m, 'V18')
    ok, mot = regra(ma, mv)
    L = ['# D32: V1.8 da precipitação no Sul × estações telemétricas da ANA, 2026 (contraprova do D25/D31)', '',
         f"{m.codigo.nunique()} estações com mês completo (de {len(e)} telemétricas em PR, SC e RS); {int(parada.sum())} meses de "
         f"estação parada fora. Alinhamento: estação D ↔ SAB D{lag:+d} (correlação mediana: "
         + ', '.join(f'D{k:+d} {v:.3f}' for k, v in cor.items()) + ').', '',
         '| Lugar | Estações | Estação | Atual (V1.7) | V1.8 | Mediana do |viés| por estação: atual → V1.8 |', '|---|---|---|---|---|---|']
    for lugar, h in [('Sul', m)] + list(m.groupby('lugar')):
        a, v = medir(h, 'V17'), medir(h, 'V18')
        L.append(f'| {lugar} | {a[2]} | {h.e.mean():.0f} mm | {h.V17.mean():.0f} mm ({a[0]:+.1f}%) | {h.V18.mean():.0f} mm ({v[0]:+.1f}%) | '
                 f'{a[1]:.1f}% → {v[1]:.1f}% |')
    L += ['', '## Mês a mês (Sul)', '', '| Mês | Estações | Estação | Atual (V1.7) | V1.8 | Fator da V1.8 | Fator que acertaria |',
          '|---|---|---|---|---|---|---|']
    for k, h in m.groupby('mes'):
        L.append(f'| {k:02d} | {h.codigo.nunique()} | {h.e.mean():.0f} mm | {h.V17.mean():.0f} mm ({100 * (h.V17.sum() / h.e.sum() - 1):+.1f}%) | '
                 f'{h.V18.mean():.0f} mm ({100 * (h.V18.sum() / h.e.sum() - 1):+.1f}%) | {B.RAZAO_C3[k][SUL]:.3f} | {h.e.sum() / h.V17.sum():.3f} |')
    L += ['', '## Decisão (regra fixada antes)', '',
          ('**A V1.8 se confirma no Sul** (nenhuma das duas medidas piora mais de 3 pontos).' if ok else
           '**A V1.8 piora o Sul:** ' + '; '.join(mot) + '.'), '']
    sa = os.path.join(AQUI, 'resultados_d32')
    os.makedirs(sa, exist_ok=True)
    m.round(2).to_csv(os.path.join(sa, 'estacao_mes.csv'), index=False)
    open(os.path.join(sa, 'SUL_ANA.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D32_SINTETICO') != '1':
        main()
