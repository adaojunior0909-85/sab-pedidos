# TESTE SINTÉTICO DA VIRADA DE 2026 PARA 2027 DO PILOTO DE TEMPERATURA (pesquisa/piloto.py da main)
# Autorizado pelo responsável em 17/12/2026 11:34 UTC ("Pode escrever o teste sintético da virada de 2026 para 2027 do
# pesquisa/piloto.py (emissão de 03/01/2027 com zero dias de 2027), só no validacoes-2, lendo o piloto da main sem mudar
# a main, rodar uma vez no contêiner e me relatar ...; sem Earth Engine, sem gravar.").
# Ponto de partida: registro/REGRA_ANO_CORRENTE_SAB_V2.md, "Fica desatualizado, sem quebrar", item 5 (caso nunca testado).
#
# Como funciona (nada vai ao Earth Engine, nada é gravado fora de uma pasta temporária):
#   - lê pesquisa/piloto.py e pesquisa/hindcast.py da main por `git show origin/main:...` (não muda a main) e roda o
#     código delas sem alterar nenhuma linha;
#   - troca o Earth Engine por um falso (módulos ee, sab_pedido e extrair_dados) que devolve quinzenas sintéticas; o
#     ee.Image.cat falso recusa a lista vazia com a mesma mensagem do cliente oficial (earthengine-api 1.7.57,
#     ee/image.py, Image.combine_: "Cannot combine 0 images.");
#   - monta dados sintéticos (BR-DWGD 1981-2025, rodada 3, OISST até 12/2026) numa pasta temporária;
#   - emite como a rotina dos dias 3 e 17: 17/12/2026 (controle), 03/01/2027 (o caso) e 17/01/2027 (controle).
# Saída: uma linha OK/FALHA por conferência; código 1 se alguma FALHA (FALHA aqui = o piloto da main quebra).
#     python3 pesquisa/teste_piloto_virada_ano.py [--fonte PASTA_COM_piloto.py_E_hindcast.py]
import argparse
import csv
import gzip
import math
import os
import shutil
import subprocess
import sys
import tempfile
import types
from datetime import date, timedelta

import numpy as np
import pandas as pd

RESULTADOS = []


def conferir(nome, ok, detalhe=''):
    RESULTADOS.append((nome, bool(ok)))
    print(f"{'OK   ' if ok else 'FALHA'} {nome}{': ' + detalhe if detalhe else ''}")


# ------------------------------------------------------------------------------------- Earth Engine falso
class EEException(Exception):
    pass


ESTADO = {'hoje': None}          # data da rodada (para marcar os dias GFS/ERA5 como no SAB_V1)
DIAS_GFS = 6                      # os últimos 6 dias antes da rodada são previsão GFS; antes disso, ERA5 provisório


def _dias(d0, d1):
    d = d0
    while d < d1:
        yield d
        d += timedelta(days=1)


def valor_quinzena(pid, ano, q, var):
    """Valor sintético de uma quinzena (o mesmo no BR-DWGD falso e no SAB_V1 falso, para a série ser contínua)."""
    s = sum(ord(c) for c in pid)
    rng = np.random.default_rng(s * 100003 + ano * 31 + q)
    base = 26 + 3 * math.sin(2 * math.pi * q / 24) - 0.05 * (s % 40)
    ruido = rng.normal(0, 0.8)
    return {'tx': base + ruido, 'tn': base - 11 + 0.6 * ruido, 'pr': 6.0 + abs(ruido),
            'ur': 70 + 5 * math.sin(2 * math.pi * q / 24) + 2 * ruido}[var]


def _quinzena(d):
    return (d.month - 1) * 2 + (0 if d.day <= 15 else 1)


class Num:
    def __init__(self, v):
        self.v = v

    def gt(self, x):
        return Num(self.v > x)


class Img:
    """Imagem falsa: um dicionário banda -> função(pid) -> valor (None = mascarado)."""

    def __init__(self, bandas):
        self.bandas = bandas

    def toFloat(self):
        return self

    def updateMask(self, m):
        return Img({b: (lambda pid: None) for b in self.bandas}) if m == 0 else self

    def rename(self, nomes):
        if len(nomes) != len(self.bandas):
            raise EEException('rename: número de nomes diferente do de bandas')
        return Img(dict(zip(nomes, self.bandas.values())))

    def reduceRegions(self, collection, reducer=None, crs=None, crsTransform=None, tileScale=None):
        return FCRes(self, collection)

    # usado pelo .map() do extrair_sab (só encadeia)
    def select(self, *_a):
        return self

    def set(self, *_a):
        return self

    def get(self, *_a):
        return None


class FCRes:
    def __init__(self, img, fc):
        self.img, self.fc = img, fc

    def getInfo(self):
        feats = []
        for pid in self.fc.ids:
            p = {'id': pid}
            for b, f in self.img.bandas.items():
                v = f(pid)
                if v is not None:
                    p[b] = v
            feats.append({'properties': p})
        return {'features': feats}


class Col:
    """Coleção diária falsa entre d0 (inclusive) e d1 (exclusive)."""

    def __init__(self, d0=None, d1=None, filtro=None, sel=None):
        self.d0, self.d1, self.filtro, self.sel = d0, d1, filtro, sel

    def filterDate(self, a, b):
        return Col(date.fromisoformat(a), date.fromisoformat(b), self.filtro, self.sel)

    def map(self, fn):
        fn(Img({b: (lambda pid: None) for b in ('pr_mm', 'tmax_C', 'tmin_C')}))   # como no SAB_V1
        return self

    def filter(self, f):
        return Col(self.d0, self.d1, f, self.sel)

    def select(self, b):
        return Col(self.d0, self.d1, self.filtro, b if isinstance(b, str) else None)

    def _dias(self):
        hoje = ESTADO['hoje']
        out = []
        for d in _dias(self.d0, self.d1):
            versao = ('provisoria_gfs' if d >= hoje - timedelta(days=DIAS_GFS) else
                      'provisoria_era5' if d.year >= 2026 else 'definitiva')
            if self.filtro is None or self.filtro(versao):
                out.append(d)
        return out

    def size(self):
        return Num(len(self._dias()))

    def _var(self):
        return {'pr': 'pr', 'tx': 'tx', 'tn': 'tn', 'RH': 'ur'}[self.sel]

    def _red(self, como):
        dias, v = self._dias(), self._var()

        def f(pid):
            if not dias:
                return None
            vals = [valor_quinzena(pid, d.year, _quinzena(d), v) / (dias_q(d) if v == 'pr' else 1) for d in dias]
            return {'sum': sum(vals), 'mean': sum(vals) / len(vals), 'count': float(len(vals))}[como]
        return Img({self.sel: f})

    def sum(self):
        return self._red('sum')

    def mean(self):
        return self._red('mean')

    def count(self):
        return self._red('count')


def dias_q(d):
    q = _quinzena(d)
    fim_mes = (pd.Timestamp(d.year, d.month, 1) + pd.offsets.MonthEnd(0)).day
    return 15 if q % 2 == 0 else fim_mes - 15


class FC:
    def __init__(self, feats):
        self.ids = [f.props['id'] for f in feats]


class Feat:
    def __init__(self, geom, props):
        self.props = props


def _img_construtor(x):
    return x if isinstance(x, Img) else Img({'constant': (lambda pid: None)})


def _cat(*args):
    imagens = list(args[0]) if len(args) == 1 and isinstance(args[0], (list, tuple)) else list(args)
    if not imagens:
        raise EEException('Cannot combine 0 images.')   # mesma recusa do cliente oficial (Image.combine_)
    bandas = {}
    for k, im in enumerate(imagens):
        for b, f in im.bandas.items():
            bandas[f'{b}_{k}'] = f
    return Img(bandas)


def _constant(v):
    v = v.v if isinstance(v, Num) else v
    return Img({'constant': (lambda pid, v=v: float(v))})


def instalar_ee_falso():
    ee = types.ModuleType('ee')
    ee.EEException = EEException
    ee.Initialize = lambda **k: None
    ee.ImageCollection = lambda _id: Col()
    ee.Image = _img_construtor
    ee.Image.cat = _cat
    ee.Image.constant = _constant
    ee.Algorithms = types.SimpleNamespace(If=lambda c, a, b: a if c.v else b)
    ee.Filter = types.SimpleNamespace(stringStartsWith=lambda _p, s: (lambda v: v.startswith(s)),
                                      eq=lambda _p, s: (lambda v: v == s))
    ee.Geometry = types.SimpleNamespace(Point=lambda xy: xy)
    ee.Feature = Feat
    ee.FeatureCollection = FC
    ee.Reducer = types.SimpleNamespace(first=lambda: None)
    sp = types.ModuleType('sab_pedido')
    sp.PROJETO, sp.SAB, sp.CRS, sp.TRANSFORM = 'falso', 'falso/SAB_V1', 'EPSG:4326', [0.1, 0, 0, 0, -0.1, 0]
    sp.colecao = lambda area, d0, d1: Col(date.fromisoformat(d0), date.fromisoformat(d1))
    ex = types.ModuleType('extrair_dados')
    ex.VARS_R3 = [('ur', 'RH', False)]
    ex.com_retentativa = lambda f, *a, **k: f()
    ex.sst = lambda: None
    ex.DADOS = None
    sys.modules.update({'ee': ee, 'sab_pedido': sp, 'extrair_dados': ex})


# ------------------------------------------------------------------------------------------- dados sintéticos
PONTOS = [('p01', 'Paraná'), ('p02', 'Paraná'), ('p03', 'Santa Catarina'), ('p04', 'São Paulo'),
          ('p05', 'Minas Gerais'), ('p06', 'Goiás'), ('p07', 'Bahia'), ('p08', 'Ceará'), ('p09', 'Amazonas'),
          ('p10', 'Pará')]
CAIXAS = ('nino34', 'nino12', 'tropical', 'tna', 'tsa', 'atsw', 'iod_w', 'iod_e')


def montar_dados(dados, hc):
    os.makedirs(os.path.join(dados, 'brdwgd'))
    os.makedirs(os.path.join(dados, 'sab'))
    pd.DataFrame([{'id': i, 'lat': -10 - k, 'lon': -50 + k, 'uf': uf} for k, (i, uf) in enumerate(PONTOS)]).to_csv(
        os.path.join(dados, 'pontos.csv'), index=False)
    for ano in range(1981, 2026):
        br, r3 = [], []
        for pid, _ in PONTOS:
            l1, l2 = {'id': pid, 'ano': ano}, {'id': pid, 'ano': ano}
            for q in range(24):
                for v in ('pr', 'tx', 'tn'):
                    l1[f'{v}_{q:02d}'] = valor_quinzena(pid, ano, q, v)
                l1[f'n_{q:02d}'] = hc.dias_quinzena(ano, q)
                l2[f'ur_{q:02d}'] = valor_quinzena(pid, ano, q, 'ur')
                l2[f'n_{q:02d}'] = hc.dias_quinzena(ano, q)
            br.append(l1)
            r3.append(l2)
        for pasta, tab in (('brdwgd', br), ('sab', r3)):
            with gzip.open(os.path.join(dados, pasta, f'{ano}.csv.gz'), 'wt', newline='', encoding='utf-8') as f:
                pd.DataFrame(tab).to_csv(f, index=False)
    rng = np.random.default_rng(7)
    linhas = []
    for ano in range(1981, 2027):
        for mes in range(1, 13):
            dias = (pd.Timestamp(ano, mes, 1) + pd.offsets.MonthEnd(0)).day
            linhas.append({'ano': ano, 'mes': mes, 'n_dias': dias,
                           **{c: 26 + rng.normal(0, 0.7) for c in CAIXAS}})
    with open(os.path.join(dados, 'sst_mensal.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['ano', 'mes', 'n_dias'] + list(CAIXAS))
        w.writeheader()
        w.writerows(linhas)
    # escolha por célula: P1 (persistência) aprovado em tudo, para a persistência pesar na previsão
    esc = []
    for v in ('tx', 'tn', 'ur'):
        for alvo in hc.ALVOS:
            for est in hc.ESTACOES:
                for cel in list(hc.REGIOES) + ['Paraná']:
                    esc.append({'variavel': v, 'alvo': alvo, 'estacao': est, 'regiao': cel, 'metodo': 'P1',
                                'produto': 'aprovado'})
    arq = os.path.join(dados, '..', 'escolha_sintetica.csv')
    pd.DataFrame(esc).to_csv(arq, index=False)
    return os.path.abspath(arq)


# --------------------------------------------------------------------------------------------------- casos
def fonte_da_main(destino):
    os.makedirs(destino)
    hashes = {}
    for f in ('piloto.py', 'hindcast.py'):
        txt = subprocess.run(['git', 'show', f'origin/main:pesquisa/{f}'], capture_output=True, check=True).stdout
        with open(os.path.join(destino, f), 'wb') as g:
            g.write(txt)
        hashes[f] = subprocess.run(['git', 'rev-parse', f'origin/main:pesquisa/{f}'], capture_output=True, text=True,
                                   check=True).stdout.strip()
    return hashes


def emitir(pl, dia):
    ESTADO['hoje'] = dia
    try:
        pl.emitir(dia)
        return None
    except Exception as e:  # noqa: BLE001
        return f'{type(e).__name__}: {e}'


def ler_previsao(pl, emissao):
    arq = os.path.join(pl.PASTA, 'previsoes', f'{emissao}.csv')
    return pd.read_csv(arq) if os.path.exists(arq) else None


def gfs_esperado(dia, ano_q, qs):
    """Dias de previsão GFS nas duas quinzenas antes da emissão, contados no calendário do SAB_V1 falso."""
    lim = dia - timedelta(days=DIAS_GFS)
    tot = 0
    for q in qs:
        a = ano_q
        d0 = date(a, q // 2 + 1, 1 if q % 2 == 0 else 16)
        d1 = d0 + timedelta(days=dias_q(d0))
        tot += sum(1 for d in _dias(d0, d1) if d >= lim)
    return tot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fonte', default=None, help='pasta com piloto.py e hindcast.py (padrão: os da origin/main)')
    a = ap.parse_args()
    tmp = tempfile.mkdtemp(prefix='teste_piloto_virada_')
    tempdir_antes = tempfile.tempdir
    tempfile.tempdir = tmp          # o emitir da main cria uma pasta temporária e não apaga: fica dentro desta
    try:
        src = os.path.join(tmp, 'pesquisa')
        if a.fonte:
            os.makedirs(src)
            for f in ('piloto.py', 'hindcast.py'):
                shutil.copy(os.path.join(a.fonte, f), src)
            print(f'Fonte: {a.fonte}')
        else:
            h = fonte_da_main(src)
            print(f"Fonte: origin/main, piloto.py {h['piloto.py'][:8]}, hindcast.py {h['hindcast.py'][:8]} (blobs)")
        instalar_ee_falso()
        sys.path.insert(0, src)
        import hindcast as hc  # noqa: E402
        os.makedirs(os.path.join(src, 'dados'))
        arq_esc = montar_dados(os.path.join(src, 'dados'), hc)
        import piloto as pl  # noqa: E402
        pl.ESCOLHA = {'tx': arq_esc, 'tn': arq_esc, 'ur': arq_esc}
        hc.VARIAVEIS_R3 = ('ur',)

        # 1. calendário das quinzenas na virada (funções puras da main)
        d = date(2027, 1, 3)
        q = pl.quinzena_de(d)
        conferir('03/01/2027 é a quinzena 0 e a emissão é 01/01/2027', q == 0 and pl.inicio_quinzena(2027, q) == date(2027, 1, 1))
        conferir('persistência de 03/01/2027 = quinzenas 23 e 22 (de 2026)', ((q - 1) % 24, (q - 2) % 24) == (23, 22))
        conferir('alvos de 01/01/2027: Q1 16-31/01, M2 01/02-28/02, M3 01/03-31/03/2027',
                 pl.inicio_quinzena(2027, 1) == date(2027, 1, 16) and pl.fim_quinzena(2027, 1) == date(2027, 1, 31)
                 and pl.inicio_quinzena(2027, 2) == date(2027, 2, 1) and pl.fim_quinzena(2027, 3) == date(2027, 2, 28)
                 and pl.inicio_quinzena(2027, 4) == date(2027, 3, 1) and pl.fim_quinzena(2027, 5) == date(2027, 3, 31))
        conferir('alvo M3 de 16/12/2026 cai em 2027 (16/02 a 15/03/2027)',
                 pl.inicio_quinzena(2026, 23 + 4) == date(2027, 2, 16) and pl.fim_quinzena(2026, 23 + 5) == date(2027, 3, 15))
        conferir('fim_quinzena(2026, 23) = 31/12/2026', pl.fim_quinzena(2026, 23) == date(2026, 12, 31))
        anos_laco = list(range(2026, 2027 + 1))
        n_q_2027 = sum(1 for qq in range(24) if pl.inicio_quinzena(2027, qq) < min(date(2027, 1, 1), date(2028, 1, 1)))
        conferir('em 03/01/2027 o laço da emissão pede 2026 e 2027, e 2027 tem 0 quinzenas antes da emissão',
                 anos_laco == [2026, 2027] and n_q_2027 == 0, f'anos {anos_laco}, quinzenas de 2027: {n_q_2027}')

        # 2. emissão de controle, 17/12/2026 (como a rotina do dia 17)
        err = emitir(pl, date(2026, 12, 17))
        prev = ler_previsao(pl, '2026-12-16')
        conferir('controle 17/12/2026: emite sem erro', err is None and prev is not None and len(prev) > 0,
                 err or f'{len(prev)} linhas')

        # 3. o caso: 03/01/2027, código da main sem mudança
        err = emitir(pl, date(2027, 1, 3))
        prev = ler_previsao(pl, '2027-01-01')
        conferir('03/01/2027: a emissão de 01/01/2027 sai sem erro (código da main)',
                 err is None and prev is not None and len(prev) > 0, err or f'{len(prev)} linhas')

        # 4. diagnóstico (não é correção da main): o que mais quebra depois da linha do ee.Image.cat?
        #    4a: só a extração do SAB_V1 vazia de 2027 tratada (devolve id e ano de cada ponto);
        #    4b: também a extração da rodada 3 vazia de 2027 tratada do mesmo jeito (hoje ela devolve uma tabela vazia).
        orig, orig_r3 = pl.extrair_sab, pl.extrair_sab_r3

        def com_vazio(f):
            def g(ano, ate, pontos):
                if pl.inicio_quinzena(ano, 0) >= ate:
                    return pd.DataFrame({'id': pontos['id'], 'ano': ano}), []
                return f(ano, ate, pontos)
            return g
        for rotulo, so_v1 in (('4a', True), ('4b', False)):
            pl.extrair_sab = com_vazio(orig)
            pl.extrair_sab_r3 = orig_r3 if so_v1 else com_vazio(orig_r3)
            err = emitir(pl, date(2027, 1, 3))
            prev = ler_previsao(pl, '2027-01-01')
            ok = err is None and prev is not None and len(prev) > 0
            conferir(f'diagnóstico {rotulo}: com a extração vazia de 2027 tratada '
                     f'({"só a do SAB_V1" if so_v1 else "a do SAB_V1 e a da rodada 3"}), a emissão de 01/01/2027 sai',
                     ok, err or f'{len(prev)} linhas')
            if ok:
                esp = gfs_esperado(date(2027, 1, 3), 2026, (23, 22))
                obt = int(prev['dias_gfs_na_persistencia'].iloc[0])
                conferir(f'diagnóstico {rotulo}: dias_gfs_na_persistencia conta os dias GFS de dezembro de 2026',
                         obt == esp, f'esperado {esp}, saiu {obt}')
                fin = prev[['previsto', 'p_abaixo', 'p_normal', 'p_acima']].notna().all(axis=1).mean()
                conferir(f'diagnóstico {rotulo}: as previsões de 01/01/2027 são números', fin == 1.0,
                         f'{100 * fin:.0f}% das linhas com número')
                conferir(f'diagnóstico {rotulo}: alvos de 01/01/2027 com datas de 2027',
                         set(prev['inicio']) <= {'2027-01-16', '2027-02-01', '2027-03-01'},
                         ', '.join(sorted(set(prev['inicio']))))
                os.remove(os.path.join(pl.PASTA, 'previsoes', '2027-01-01.csv'))
        pl.extrair_sab, pl.extrair_sab_r3 = orig, orig_r3

        # 5. controle 17/01/2027 (código da main sem mudança)
        err = emitir(pl, date(2027, 1, 17))
        prev = ler_previsao(pl, '2027-01-16')
        conferir('controle 17/01/2027: emite sem erro', err is None and prev is not None and len(prev) > 0,
                 err or f'{len(prev)} linhas')
    finally:
        tempfile.tempdir = tempdir_antes
        shutil.rmtree(tmp, ignore_errors=True)
    falhas = [n for n, ok in RESULTADOS if not ok]
    print(f'\n{len(RESULTADOS) - len(falhas)} OK, {len(falhas)} FALHA')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
