# D17, emenda 1 (pesquisa/PROTOCOLO_D17_EXTREMOS_CHUVA.md): séries DIÁRIAS dos pluviômetros da ANA, 1961–2026.
# Só leitura (serviço público da ANA, o mesmo do D5; não usa o Earth Engine). Retomável.
#   1. inventário completo (HidroInventario, tipo 2), inclusive postos desativados; candidatos = com período no
#      inventário de pelo menos 10 anos dentro de 1961–2026, ou sem início informado (conferidos pela série);
#   2. série diária de cada candidato (HidroSerieHistorica 01/01/1961–31/12/2026); em cada mês fica o nível de
#      consistência mais alto (2 = consistido > 1 = bruto), como no D5; guarda o valor e o status de cada dia
#      (0 branco, 1 real, 2 estimado, 3 duvidoso, 4 acumulado). Quais dias contam é fixado na emenda 2 do protocolo.
#   3. pixels da grade do SAB (0,1°) dos candidatos -> pesquisa/dados/d17/pixels.csv (vai para a extração no Earth
#      Engine, d17_pixels.py).
# As séries (grandes) ficam fora do repositório: D17_LOCAL (padrão /home/user/d17)/postos/<codigo>.npz.
#     python pesquisa/chuva/d17_postos.py inventario | series
import calendar
import os
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa'))
import decisiva_d1 as D  # noqa: E402  (baixar, campo, API, REGIAO_UF; não inicia o Earth Engine)

NO_GITHUB = os.environ.get('GITHUB_ACTIONS') == 'true'
LOCAL = os.environ.get('D17_LOCAL') or (os.path.join(RAIZ, 'grandes', 'd17') if NO_GITHUB else '/home/user/d17')
DADOS = os.path.join(RAIZ, 'pesquisa', 'dados', 'd17')
X0, Y0, DX = -73.9000015258789, 5.400000095367432, 0.09999847412109375   # sab_pedido.TRANSFORM
DIA0 = date(1961, 1, 1).toordinal()
NDIAS = date(2026, 12, 31).toordinal() - DIA0 + 1
PERIODO = {}


def inventario():
    arq = os.path.join(DADOS, 'inventario.csv')
    if os.path.exists(arq):
        return pd.read_csv(arq)
    s = D.baixar(f'{D.API}/HidroInventario?codEstDE=&codEstATE=&tpEst=2&nmEst=&nmRio=&codSubBacia=&codBacia='
                 '&nmMunicipio=&nmEstado=&sgResp=&sgOper=&telemetrica=')
    L = []
    for x in re.findall(r'<Table[^>]*>(.*?)</Table>', s, re.S):
        uf = D.campo(x, 'nmEstado')
        try:
            lat, lon = float(D.campo(x, 'Latitude')), float(D.campo(x, 'Longitude'))
        except ValueError:
            continue
        if uf not in D.REGIAO_UF:
            continue
        L.append({'codigo': int(D.campo(x, 'Codigo')), 'uf': uf, 'regiao': D.REGIAO_UF[uf], 'lat': lat, 'lon': lon,
                  'responsavel': D.campo(x, 'ResponsavelSigla'), 'operadora': D.campo(x, 'OperadoraSigla'),
                  'inicio': D.campo(x, 'PeriodoPluviometroInicio')[:4], 'fim': D.campo(x, 'PeriodoPluviometroFim')[:4]})
    d = pd.DataFrame(L).drop_duplicates('codigo').sort_values('codigo')
    ini = pd.to_numeric(d.inicio, errors='coerce')
    fim = pd.to_numeric(d.fim, errors='coerce').fillna(2026)
    d['candidato'] = ini.isna() | ((fim.clip(upper=2026) - ini.clip(lower=1961) + 1) >= 10)
    d['col'] = np.floor((d.lon - X0) / DX).astype(int)
    d['lin'] = np.floor((Y0 - d.lat) / DX).astype(int)
    os.makedirs(DADOS, exist_ok=True)
    d.to_csv(arq, index=False)
    p = d[d.candidato].groupby(['lin', 'col']).size().rename('postos').reset_index()
    p['lon'] = X0 + (p.col + 0.5) * DX
    p['lat'] = Y0 - (p.lin + 0.5) * DX
    p['pid'] = p.lin.astype(str) + '_' + p.col.astype(str)
    p[['pid', 'lin', 'col', 'lon', 'lat', 'postos']].to_csv(os.path.join(DADOS, 'pixels.csv'), index=False)
    print(f'   inventário: {len(d)} postos de chuva no Brasil; {int(d.candidato.sum())} candidatos em {len(p)} pixels',
          flush=True)
    return d


def _url(cod, a0, a1):
    return (f'{D.API}/HidroSerieHistorica?codEstacao={cod}&dataInicio=01/01/{a0}&dataFim=31/12/{a1}'
            '&tipoDados=2&nivelConsistencia=')


def serie(cod, a0=1961, a1=2026):
    """A série no período do inventário; se o servidor estourar o tempo (504), em blocos de 10 anos."""
    try:
        with urllib.request.urlopen(_url(cod, a0, a1), timeout=120) as r:
            s = r.read().decode('utf-8', errors='replace')
    except Exception:  # noqa: BLE001
        s = ''.join(D.baixar(_url(cod, b0, min(b0 + 9, a1))) for b0 in range(a0, a1 + 1, 10))
    val = np.full(NDIAS, -1, np.int16)      # décimos de mm; -1 = sem valor
    st = np.zeros(NDIAS, np.int8)
    niv = {}
    for x in re.findall(r'<SerieHistorica[^>]*>(.*?)</SerieHistorica>', s, re.S):
        data = D.campo(x, 'DataHora')[:7]
        if not data:
            continue
        a, m = int(data[:4]), int(data[5:7])
        if not 1961 <= a <= 2026:
            continue
        nivel = int(D.campo(x, 'NivelConsistencia') or 1)
        if niv.get((a, m), 0) > nivel:
            continue
        niv[(a, m)] = nivel
        i0 = date(a, m, 1).toordinal() - DIA0
        for d in range(1, calendar.monthrange(a, m)[1] + 1):
            v, t = D.campo(x, f'Chuva{d:02d}'), D.campo(x, f'Chuva{d:02d}Status')
            try:
                fv = float(v)
            except (TypeError, ValueError):
                fv = None
            if fv is None or fv < 0 or fv > 3000:
                val[i0 + d - 1], st[i0 + d - 1] = -1, 0
            else:
                val[i0 + d - 1] = int(round(fv * 10))
                st[i0 + d - 1] = int(t) if (t or '').isdigit() else 0
    meses = np.array([[a, m, n] for (a, m), n in sorted(niv.items())], np.int16).reshape(-1, 3)
    return val, st, meses


def series(inv, workers=int(os.environ.get('D17_WORKERS') or 6)):
    pasta = os.path.join(LOCAL, 'postos')
    os.makedirs(pasta, exist_ok=True)
    feitos = {int(f[:-4]) for f in os.listdir(pasta) if f.endswith('.npz')}
    vazios_arq = os.path.join(LOCAL, 'sem_dados.txt')
    vazios = set(int(x) for x in open(vazios_arq).read().split()) if os.path.exists(vazios_arq) else set()
    falta = [c for c in inv[inv.candidato].codigo if c not in feitos and c not in vazios]
    ini = pd.to_numeric(inv.inicio, errors='coerce').fillna(1961).clip(1961, 2026).astype(int)
    fim = pd.to_numeric(inv.fim, errors='coerce').fillna(2026).clip(1961, 2026).astype(int)
    PERIODO.update({c: (a, max(a, b)) for c, a, b in zip(inv.codigo, ini, fim)})
    print(f'   séries: {len(feitos)} prontas, {len(vazios)} sem dados, {len(falta)} faltam', flush=True)
    seguidas, t0 = 0, time.time()

    def um(cod):
        try:
            return cod, serie(cod, *PERIODO.get(cod, (1961, 2026)))
        except RuntimeError:
            return cod, None

    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    with ThreadPoolExecutor(workers) as ex:
        for k in range(0, len(falta), 60):
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui (do artefato).', flush=True)
                raise SystemExit(3)
            for cod, r in ex.map(um, falta[k:k + 60]):
                if r is None:
                    seguidas += 1
                    print(f'   ⚠️ posto {cod} sem resposta (pulado; {seguidas} seguidos)', flush=True)
                    if seguidas >= 15:
                        print('   ANA fora do ar: rodar de novo continua daqui.', flush=True)
                        raise SystemExit(3)
                    continue
                seguidas = 0
                val, st, meses = r
                if (val >= 0).sum() == 0:
                    with open(vazios_arq, 'a') as f:
                        f.write(f'{cod}\n')
                    continue
                np.savez_compressed(os.path.join(pasta, f'{cod}.npz'), val=val, st=st, meses=meses)
            n = k + min(60, len(falta) - k)
            print(f'   séries: {n} de {len(falta)} ({(time.time() - t0) / 60:.0f} min)', flush=True)


if __name__ == '__main__':
    if NO_GITHUB:                      # junta o que as rodadas anteriores baixaram (artefato grandes-*)
        sys.path.insert(0, AQUI)
        import d17_pixels
        d17_pixels.restaurar()
    inv = inventario()
    if 'series' in sys.argv:
        series(inv)
        print('✅ séries da ANA baixadas', flush=True)
