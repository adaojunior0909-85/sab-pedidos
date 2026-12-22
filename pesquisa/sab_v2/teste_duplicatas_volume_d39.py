# [22/12/2026] Teste da versão de volume das duplicatas do D39 (duplicatas_volume_d39.py) e do formato compacto
# (compacto_d39.py), escrito ANTES do código da versão (regra 5), pelo "pode" do responsável de 22/12/2026 10:13:33 UTC, item
# (25). Critério (R-1 (a)): a saída tem de ser IGUAL à do duplicatas_d39.duplicatas de hoje, as três tabelas, na mesma ordem e
# com os mesmos números (sem tolerância). O duplicatas_d39.py é o gabarito.
#
# Casos: (a) os 18 do teste_duplicatas_d39.py e os 12 do teste_duplicatas_d39_precipitacao.py; (b) quatro redes sintéticas
# aleatórias, densas, com estações repetidas entre redes, códigos OMM e ICAO iguais longe, séries que faltam, horas, status,
# vento medido e valores ausentes; (c) formato compacto de ida e volta, e data repetida; (d) escala: 24.000 estações com séries
# curtas em menos de 60 s. Semente SÓ DE TESTE. Sem Earth Engine, sem rede, sem dado real, sem gravar nada.
#
# [22/12/2026, nota datada] Depois da revisão do decisor-sab (1 ❌, só no teste): a conferência de que a entrada não muda passou
# a olhar as séries, o vento medido e o cadastro byte a byte; e entrou o caso BORDA (distância igual ao limite). O código não
# mudou.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_duplicatas_volume_d39.py  (saída 0 só se tudo passar)
import copy
import math
import os
import random
import sys
import time
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as K                                                              # noqa: E402
import duplicatas_d39 as REF                                                          # noqa: E402
import teste_duplicatas_d39 as T1                                                     # noqa: E402
import teste_duplicatas_d39_precipitacao as T2                                        # noqa: E402

SEMENTE = 314159265                                   # só de teste
P, TX, UR, VT, RS = T1.P, T1.TX, T1.UR, T1.VT, T1.RS
REGRAS = T2.REGRAS
falhas, feitos = [], 0


def diferenca(a, b):
    for t in ('séries_retiradas', 'pareamento', 'contagens'):
        if a[t] != b[t]:
            if len(a[t]) != len(b[t]):
                return f'{t}: {len(b[t])} linhas em vez de {len(a[t])}'
            i = next(i for i, (x, y) in enumerate(zip(a[t], b[t])) if x != y)
            return f'{t}, linha {i}: ' + str({c: (a[t][i].get(c), b[t][i].get(c)) for c in a[t][i]
                                              if a[t][i].get(c) != b[t][i].get(c)})
        if [list(x) for x in a[t]] != [list(x) for x in b[t]]:
            return f'{t}: ordem das colunas diferente'
    return None


def confere(ident, diario, cadastro, fichas, vento, regras, minimo=None):
    global feitos
    feitos += 1
    import duplicatas_volume_d39 as V
    try:
        esp = REF.duplicatas(copy.deepcopy(diario), cadastro, fichas, vento, regras)
        if minimo:
            minimo(esp)
        s, w = K.compactar(diario), K.compactar_vento(vento)
        antes = copy.deepcopy((cadastro, fichas, regras)), [{k: tuple(x.copy() for x in v) for k, v in t.items()} for t in (s, w)]
        obt = V.duplicatas(s, cadastro, fichas, w, regras)
        p = diferenca(esp, obt)
        if repr((cadastro, fichas, regras)) != repr(antes[0]) or any(
                x.tobytes() != y.tobytes() for t, u in zip((s, w), antes[1]) for k, v in t.items() for x, y in zip(v, u[k])):
            p = 'a entrada mudou'
    except Exception as e:                                                            # noqa: BLE001
        p = f'{type(e).__name__}: {e}'
    print(f'{"FALHOU" if p else "PASSOU"}  [{ident}]' + (f'\n        {p[:400]}' if p else ''))
    if p:
        falhas.append(ident)


def rede_aleatoria(semente, n, lado, dias):
    """n estações num quadrado de `lado` graus; parte é cópia de outra (a ≤ 1 km, mesma série, com ruído ou deslocada)."""
    rng = random.Random(semente)
    redes = [T1.INMET_C, T1.INMET_A, T1.ANA_C, T1.ANA_T, T1.GHCN_D, T1.GHCNH]
    cad, di, ven = [], [], []
    base = {}
    d0 = date(2001, 1, 1)
    for i in range(n):
        r = rng.choice(redes)
        pai = rng.choice(list(base)) if base and rng.random() < 0.45 else None
        if pai:
            la, lo = base[pai]['pos'][0] + rng.uniform(-0.008, 0.008), base[pai]['pos'][1] + rng.uniform(-0.008, 0.008)
        else:
            la, lo = -20 + rng.uniform(0, lado), -45 + rng.uniform(0, lado)
        cod = f'{rng.randrange(10 ** 7):07d}' if rng.random() < 0.9 else f'É{i}'
        k = (r, cod)
        if k in base:
            continue
        cad.append({'estação': cod, 'rede': r, 'latitude': la, 'longitude': lo, 'altitude': 100.0, 'UF': '', 'região': '',
                    'trocas_de_metadado': [], 'operadora': 'INMET' if r in (T1.ANA_C, T1.ANA_T) and rng.random() < 0.3 else None,
                    'código_OMM': rng.choice(['', None, math.nan, '83001', '83002']) if rng.random() < 0.2 else '',
                    'código_ICAO': 'SBXX' if rng.random() < 0.03 else ''})
        s = {}
        for var, casa, f in ((P, 1, lambda: max(0.0, rng.gauss(0, 8))), (TX, 1, lambda: rng.gauss(28, 3)),
                             (UR, 0, lambda: rng.uniform(30, 99)), (RS, 3, lambda: rng.uniform(5, 28)),
                             (VT, 1, lambda: rng.uniform(0, 5))):
            if var != P and rng.random() < 0.5:
                continue
            ini = rng.choice([0, 0, 0, 40])
            if pai and var in base[pai]['s'] and rng.random() < 0.8:
                tipo = rng.random()
                fonte = base[pai]['s'][var]
                ds = 1 if tipo > 0.9 else 0
                s[var] = {d + ds: (v if tipo < 0.5 else round(v + rng.gauss(0, 0.05 if tipo < 0.75 else 2), casa + 1))
                          for d, v in fonte.items()}
            else:
                s[var] = {d: round(f(), casa) for d in range(ini, dias) if rng.random() > 0.01}
        base[k] = {'pos': (la, lo), 's': s}
        for var, vs in s.items():
            for d, v in vs.items():
                h = None if r in (T1.INMET_C, T1.ANA_C, T1.GHCN_D) else rng.choice([24, 24, 24, 24, 24, 22, 21])
                st = rng.choice([1, 1, 1, 2, 4]) if r == T1.ANA_C else None
                if var == VT:
                    ven.append({'estação': cod, 'rede': r, 'data': d0 + timedelta(days=d), 'velocidade_medida': v,
                                'altura_m': rng.choice([10.0, None])})
                    if rng.random() < 0.02:
                        continue
                    if i % 7 == 0:
                        continue                                       # só no vento_medido (VM-1)
                    v = v * 0.748
                di.append({'estação': cod, 'rede': r, 'data': d0 + timedelta(days=d), 'variável': var,
                           'valor': rng.choice([None, math.nan]) if rng.random() < 0.003 else (
                               -1.0 if r == T1.ANA_C and var == P and rng.random() < 0.002 else v),
                           'status_ana': st, 'horas_com_dado': h})
    cad = [c for j, c in enumerate(cad) if j % 29 != 5]                # estação do diário sem linha no cadastro
    return di, cad, ven


def fichas_todas():
    f = [x for x in T1.FICHAS if x['variável'] != RS]
    return f + [{'rede': T1.INMET_A, 'variável': RS, 'unidade': 'kJ m-2', 'passo': 1.0},
                {'rede': T1.GHCNH, 'variável': RS, 'unidade': 'MJ m-2', 'passo': 0.01}]        # as outras, sem passo


def main():
    global feitos
    for c in T1.CASOS:
        confere(c['id'], c['diario'], c['cadastro'], c['fichas'], c['vento'], T1.REGRAS)
    for c in T2.CASOS:
        confere(c['id'], c['diario'], c['cadastro'], c['fichas'], c['vento'], c['regras'])

    def tem_de_tudo(esp):
        dec = {p['decisao'] for p in esp['pareamento']}
        assert dec == {'DUPLICATA_IDENTICOS', 'DUPLICATA_R', 'NAO_DUPLICATA', 'INCONCLUSIVO', 'VERIFICAR_COORDENADA'}, dec
        assert esp['séries_retiradas'] and any(p['fonte_original'] == 'A_DECIDIR' for p in esp['pareamento'])
    for i, (n, lado, dias) in enumerate([(120, 0.3, 420), (200, 1.0, 420), (60, 0.05, 420), (150, 0.4, 380)]):
        di, ca, ve = rede_aleatoria(SEMENTE + i, n, lado, dias)
        confere(f'ALEATÓRIA-{i + 1}: {len(ca)} estações, {len(di)} linhas', di, ca, fichas_todas(), ve, REGRAS,
                tem_de_tudo if i < 2 else None)
    di, ca, ve = rede_aleatoria(SEMENTE + 9, 40, 0.1, 400)
    random.Random(SEMENTE).shuffle(di)
    confere('FORA DE ORDEM: linhas do diário embaralhadas', di, ca, fichas_todas(), ve, REGRAS)
    confere('VAZIO', [], [], [], [], REGRAS)
    ca = [T1.estacao('0000001', T1.ANA_C, T1.LAT0), T1.estacao('83001', T1.INMET_C, T1.LAT1)]
    di = T1._ano_ciclo('0000001', P, T1._c10, rede=T1.ANA_C, status=1) + T1._ano_ciclo('83001', P, T1._c10)
    r = copy.deepcopy(REGRAS)
    r['duplicatas']['distância_máxima_km'] = REF._haversine(T1.LAT0, T1.LON0, T1.LAT1, T1.LON0, r['raio_da_terra_km'])
    r['duplicatas']['faixas_informativas_km'] = [r['duplicatas']['distância_máxima_km'], 10.0]
    confere('BORDA: distância igual ao limite entra', di, ca, T1.FICHAS, [], r,
            lambda esp: None if len(esp['pareamento']) == 1 else 1 / 0)

    # (c) formato compacto
    feitos += 1
    s = K.compactar(di)
    volta = [l for k in s for l in K.linhas_da_serie(k, s[k])]
    ch = lambda l: (l['rede'], l['estação'], l['variável'], l['data'])               # noqa: E731
    lim = lambda l: {**l, 'valor': None if K._vazio(l['valor']) else l['valor']}     # noqa: E731
    ok = sorted(map(lim, di), key=ch) == sorted(volta, key=ch)
    try:
        K.compactar(di[:5] + di[:1])
        ok = False
    except ValueError:
        pass
    print(f'{"PASSOU" if ok else "FALHOU"}  [COMPACTO] ida e volta igual; data repetida é ValueError')
    if not ok:
        falhas.append('COMPACTO')

    # (d) escala: 24.000 estações, séries de 30 dias (os pares saem INCONCLUSIVO): mede a procura dos pares
    feitos += 1
    import duplicatas_volume_d39 as V
    import numpy as np
    rng = random.Random(SEMENTE + 5)
    ca, se = [], {}
    dia = np.arange(730000, 730030, dtype=np.int32)
    for i in range(24000):
        if i % 10 == 0 and i:
            la, lo = ca[i - 1]['latitude'] + 0.003, ca[i - 1]['longitude']
        else:
            la, lo = rng.uniform(-33, 4), rng.uniform(-73, -35)
        r = (T1.ANA_C, T1.INMET_C, T1.GHCN_D)[i % 3]
        ca.append({'estação': f'{i:06d}', 'rede': r, 'latitude': la, 'longitude': lo, 'operadora': '', 'código_OMM': '',
                   'código_ICAO': ''})
        se[(r, f'{i:06d}', P)] = K.Serie(dia, np.full(30, 1.0 + i % 7), np.full(30, K.AUSENTE, np.int16),
                                         np.full(30, K.AUSENTE, np.int16))
    t = time.time()
    try:
        o = V.duplicatas(se, ca, [], {}, REGRAS)
        n = len(o['pareamento'])
        dt = time.time() - t
        ok = n >= 2399 and dt < 60 and len(o['contagens']) == 3
        msg = f'{n} pares em {dt:.1f} s'
    except Exception as e:                                                            # noqa: BLE001
        ok, msg = False, f'{type(e).__name__}: {e}'
    print(f'{"PASSOU" if ok else "FALHOU"}  [ESCALA] 24.000 estações: {msg}')
    if not ok:
        falhas.append('ESCALA')
    print(f'\nCasos: {feitos}; passaram: {feitos - len(falhas)}; falharam: {len(falhas)}')
    print(f'RESULTADO: {"PASSOU" if not falhas else "NÃO PASSOU"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
