# [16/12/2026] Teste sintético do d39_teste_bandas_496.py: SEM Earth Engine, sem rede, sem gravar nada (numpy e um "ee" falso).
# Rodar: python3 pesquisa/sab_v2/teste_d39_teste_bandas_496.py
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import d39_teste_bandas_496 as t  # noqa: E402
import decodificacao_v2 as dv  # noqa: E402

falhas = []


def confere(ok, msg):
    print(('OK   ' if ok else 'FALHA ') + msg)
    if not ok:
        falhas.append(msg)


# 1. as 16 bandas: mesma lista da TABELA, cada uma com banda do SAB_V1, nas duas metades do plano B sem repetir
confere(len(t.TODAS) == 16 and t.TODAS == list(dv.TABELA), '16 bandas, na ordem da TABELA da decodificação')
confere(set(t.BANDA_V1) == set(dv.TABELA) and len(set(t.BANDA_V1.values())) == 16, 'cada banda do V2 tem uma banda própria do SAB_V1')
confere(sorted(t.GRUPO_GRADE + t.GRUPO_ERA5) == sorted(t.TODAS) and not set(t.GRUPO_GRADE) & set(t.GRUPO_ERA5),
        'plano B: as duas metades cobrem as 16, sem repetir')
confere(len(t.GRUPO_GRADE) == 8 and len(t.GRUPO_ERA5) == 8, 'plano B: 8 + 8 variáveis')
confere(set(t.GRUPO_GRADE) == {'pr', 'tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'vpd', 'eto'},
        'metade B1 = as 8 variáveis da grade (as mesmas do teste de 12/12 e do B9)')
ordem_motor = ['pr_mm', 'tmax_C', 'tmin_C', 'RH', 'et_potencial', 'et_real', 'vpd', 'rs', 'u2', 'tsolo_C', 'tfolha_C',
               'transpiracao_mm', 'runoff_sup_mm', 'runoff_sub_mm', 'soil_moisture_0_5cm_m3_m3', 'soil_moisture_0_100cm_m3_m3']
confere(sorted(t.BANDA_V1.values()) == sorted(ordem_motor), 'bandas do SAB_V1 = ORDEM_BANDAS do motor V1.7d (16)')

# 2. dias e nomes
dias = t.dias_do_mes()
confere(len(dias) == 31 and dias[0] == '2026_01_01' and dias[-1] == '2026_01_31', '31 dias, 01 a 31/01/2026')
nomes = t.nomes_da_variante(t.TODAS, dias)
confere(len(nomes) == 496 and len(set(nomes)) == 496, '16 × 31 = 496 bandas distintas')
confere(nomes[0] == 'pr_20260101' and nomes[16] == 'pr_20260102' and nomes[-1] == 'sm100_20260131',
        'ordem: dia a dia e, em cada dia, as 16 na ordem da TABELA')
confere(all(n.rsplit('_', 1)[0] in dv.TABELA for n in nomes), 'o nome curto sai certo de <curto>_AAAAMMDD (sm05, sm100, evspsbl)')
confere(len(t.nomes_da_variante(t.GRUPO_GRADE, dias)) == 248 and len(t.nomes_da_variante(t.GRUPO_ERA5, dias)) == 248,
        'B1 e B2: 248 bandas cada')
confere(all(dv._BANDA.match(n) for n in nomes), 'todos os nomes passam no padrão da decodificação')

# 3. ida e volta com deslocamento: erro ≤ meia escala, viés ~0, nenhum corte na faixa plausível
rng = np.random.default_rng(16)
plaus = {'pr': (0, 700), 'mrros': (0, 700), 'mrrob': (0, 300), 'tasmax': (-15, 50), 'tasmin': (-15, 40),
         'tsl': (-10, 60), 'ts': (-20, 75), 'hurs': (0, 100), 'u2': (0, 25), 'rsds': (0, 45), 'vpd': (0, 8),
         'eto': (0, 15), 'evspsbl': (-2, 15), 'tran': (-1, 12), 'sm05': (0, 0.8), 'sm100': (0, 0.8)}
for curto, (lo, hi) in plaus.items():
    tab = dv.TABELA[curto]
    lim_lo, lim_hi = t.LIMITES_INT[tab['tipo']]
    x = rng.uniform(lo, hi, 100000)
    q = np.floor((x - tab['desloc']) / tab['escala'] + 0.5)
    cort = int(((q < lim_lo) | (q > lim_hi)).sum())
    err = np.clip(q, lim_lo, lim_hi) * tab['escala'] + tab['desloc'] - x
    confere(np.abs(err).max() <= t.tolerancia(curto) and cort == 0 and abs(err.mean()) < tab['escala'] / 50,
            f'{curto}: erro máx {np.abs(err).max():.6f} ≤ {t.tolerancia(curto):.6f}; cortados {cort}')
    for xi in x[:30]:                       # a função escalar dá o mesmo que a vetorial e a decodificação devolve o valor
        qi, ci = t.codificar(float(xi), curto)
        assert not ci and abs(t.decodificar(qi, curto) - xi) <= t.tolerancia(curto)
confere(t.codificar(-10.0, 'mrros') == (0, False) and abs(t.decodificar(0, 'mrros') + 10.0) < 1e-12,
        'mrros: deslocamento −10 (q = 0 vale −10 mm, como na TABELA)')
confere(t.codificar(None, 'pr') == (None, False) and t.codificar(float('nan'), 'tasmax') == (None, False),
        'ausente continua ausente')
q, c = t.codificar(1e9, 'pr')
confere(c and q == 65534, 'fora da faixa: corta em 65534 (65535 fica para ausente) e conta o corte')
q, c = t.codificar(-1e9, 'tasmin')
confere(c and q == -32767, 'fora da faixa: corta em −32767 (−32768 fica para ausente)')

# 4. a conta do teste é a mesma da decodificação de 15/12 (decodificar uma imagem falsa codificada pelo teste)
class Img:
    pass


img = Img()
img.id = 'SAB_SIM/TESTE_496_A'
img.props = {'codificacao': dv.CODIFICACAO}
for curto in t.TODAS:
    img.props.update({f'escala_{curto}': dv.TABELA[curto]['escala'], f'desloc_{curto}': dv.TABELA[curto]['desloc'],
                      f'units_{curto}': dv.TABELA[curto]['units']})
vals = {}
img.bandas = {}
for curto in t.TODAS:
    lo, hi = plaus[curto]
    x = rng.uniform(lo, hi, (3, 4))
    qq = np.array([[t.codificar(float(v), curto)[0] for v in linha] for linha in x])
    img.bandas[f'{curto}_20260101'] = (dv.TABELA[curto]['tipo'], qq.astype(dv.TABELA[curto]['tipo']))
    vals[f'{curto}_20260101'] = x
try:
    saida = dv.decodificar(img)
    pior = max(float(np.abs(np.asarray(saida.bandas[n][1]) - vals[n]).max() / t.tolerancia(n.rsplit('_', 1)[0]))
               for n in vals)
    confere(pior <= 1.0, f'decodificacao_v2 devolve os valores do teste dentro da meia escala (pior razão {pior:.3f})')
except Exception as e:  # noqa: BLE001
    confere(False, f'decodificacao_v2 recusou a imagem do teste: {type(e).__name__}: {e}')

# 5. guarda: só SAB_SIM/TESTE_496_A, _B1, _B2
for v in ('A', 'B1', 'B2'):
    confere(t.guarda(t.PREFIXO + v) == t.PREFIXO + v, f'guarda aceita TESTE_496_{v}')
for ruim in (f'{t.RAIZ}/SAB_V1/SAB_2026_01_01', f'{t.RAIZ}/SAB_V1', f'{t.RAIZ}/SAB_V2', f'{t.RAIZ}/SAB_V2/SAB_V2_2026_01',
             f'{t.RAIZ}/SAB_SIM', t.PREFIXO + 'X', t.PREFIXO + 'A/SAB_V1', f'{t.RAIZ}/SAB_SIM/TESTE_B9_16BITS',
             f'{t.RAIZ}/SAB_SIM/TESTE_BANDAS_V2_2026_01'):
    try:
        t.guarda(ruim)
        confere(False, f'guarda deveria recusar {ruim}')
    except RuntimeError:
        confere(True, f'guarda recusa {ruim.replace(t.RAIZ, "…")}')


# 6. apagar com "ee" falso: só apaga com a marca certa
class EEFalso:
    class EEException(Exception):
        pass

    def __init__(self, assets):
        self.assets, self.apagados = assets, []
        self.data = self

    def getAsset(self, i):
        if i not in self.assets:
            raise self.EEException('Asset not found')
        return self.assets[i]

    def deleteAsset(self, i):
        self.apagados.append(i)
        self.assets.pop(i)


t.time.sleep = lambda s: None
A = t.PREFIXO + 'A'
f = EEFalso({A: {'properties': {'teste': t.MARCA}}})
confere(t.apagar(f, A) == 'apagado e conferido' and f.apagados == [A], 'apagar: asset com a marca é apagado e conferido')
f = EEFalso({A: {'properties': {'teste': 'd39_teste_b9'}}})
try:
    t.apagar(f, A)
    confere(False, 'apagar com marca de outro teste deveria recusar')
except RuntimeError:
    confere(f.apagados == [], 'apagar: asset com marca de outro teste NÃO é apagado')
confere(t.apagar(EEFalso({}), A) == 'não existia', 'apagar: o que não existe não é apagado')

# 7. veredito e plano B
g = {'largura': 452, 'altura': 391, 'transform': [0.09999847412109375, 0, -74.0, 0, -0.09999847412109375, 5.300001621246338]}
nb = t.nomes_da_variante(t.TODAS, dias)
tipos = {n: ('INT', 0, 65535) if dv.TABELA[n.rsplit('_', 1)[0]]['tipo'] == 'uint16' else ('INT', -32768, 32767) for n in nb}
bom = dict(n_bandas=496, nomes=nb, tipos_por_banda=tipos, erro_por_var={c: dv.TABELA[c]['escala'] / 2 for c in t.TODAS},
           cortados=0, mascara_igual=True, grade_origem=g, grade_gravada=dict(g))
confere(t.veredito(bom, nb, t.TODAS) == (True, []), 'veredito: tudo certo passa')
for chave, val, msg in (('n_bandas', 495, 'uma banda a menos'), ('nomes', list(reversed(nb)), 'ordem trocada'),
                        ('cortados', 3, 'pixels cortados'), ('mascara_igual', False, 'máscara diferente'),
                        ('grade_gravada', dict(g, largura=453), 'grade 453 x 391'),
                        ('erro_por_var', dict(bom['erro_por_var'], sm100=0.0001), 'erro de sm100 acima da meia escala'),
                        ('tipos_por_banda', dict(tipos, sm05_20260101=('INT', -32768, 32767)), 'sm05 gravada como int16')):
    c = dict(bom, **{chave: val})
    ok, motivos = t.veredito(c, nb, t.TODAS)
    confere(not ok and motivos, f'veredito reprova: {msg}')
sem = dict(bom, erro_por_var={c: 0 for c in t.TODAS if c != 'tran'})
confere(not t.veredito(sem, nb, t.TODAS)[0], 'veredito reprova: variável sem erro medido (tran)')
# 8. classe da variante (revisão do decisor-sab de 16/12): só NÃO COUBE prova que 496 não cabem
C = t.classificar
confere(C('COMPLETED', 496, 496, True, False) == t.COUBE, 'COMPLETED, 496 gravadas, tudo ok: COUBE')
confere(C('COMPLETED', 496, 496, False, False) == t.REPROVOU, 'COMPLETED, 496 gravadas, reprovou em outro critério: COUBE, MAS REPROVOU')
confere(C('COMPLETED', 400, 496, False, False) == t.NAO_COUBE, 'COMPLETED com menos de 496 bandas: NÃO COUBE')
confere(C('FAILED', None, 496, False, False) == t.NAO_COUBE, 'exportação FAILED: NÃO COUBE')
confere(C('TEMPO ESGOTADO (60 min); cancelada, estado final COMPLETED', None, 496, False, False) == t.INCONCLUSIVO,
        'tempo esgotado (mesmo com estado final COMPLETED): INCONCLUSIVO')
confere(C('CANCELLED', None, 496, False, False) == t.INCONCLUSIVO, 'cancelada: INCONCLUSIVO')
confere(C('COMPLETED', None, 496, False, True) == t.INCONCLUSIVO, 'erro na conferência (getInfo): INCONCLUSIVO')
confere(C(None, None, 496, False, True) == t.INCONCLUSIVO, 'erro antes da exportação: INCONCLUSIVO')
confere(C('COMPLETED', None, 496, True, False) == t.INCONCLUSIVO, 'asset não lido: INCONCLUSIVO')

# 9. plano B só com NÃO COUBE
for classe, roda in ((t.COUBE, False), (t.REPROVOU, False), (t.INCONCLUSIVO, False), (t.NAO_COUBE, True)):
    confere(t.precisa_plano_b({'classe': classe, 'sobrou': False}) == roda, f'A {classe}: plano B {"roda" if roda else "não roda"}')
confere(not t.precisa_plano_b({'classe': t.NAO_COUBE, 'sobrou': True}), 'A NÃO COUBE, mas deixou asset: plano B não roda')

# 10. código de saída: 0 quando concluiu, 1 com INCONCLUSIVO, erro ou asset que sobrou
R = lambda c, so=False: {'classe': c, 'sobrou': so}  # noqa: E731
confere(t.codigo_saida({'A': R(t.COUBE)}) == 0, 'saída 0: COUBE')
confere(t.codigo_saida({'A': R(t.REPROVOU)}) == 0, 'saída 0: COUBE, MAS REPROVOU (concluiu; repetir não muda nada)')
confere(t.codigo_saida({'A': R(t.NAO_COUBE), 'B1': R(t.COUBE), 'B2': R(t.COUBE)}) == 0, 'saída 0: NÃO COUBE com B1 e B2 COUBE')
confere(t.codigo_saida({'A': R(t.NAO_COUBE), 'B1': R(t.COUBE), 'B2': R(t.REPROVOU)}) == 0, 'saída 0: NÃO COUBE, B2 reprovou (concluiu)')
confere(t.codigo_saida({'A': R(t.INCONCLUSIVO)}) == 1, 'saída 1: A INCONCLUSIVO')
confere(t.codigo_saida({'A': R(t.NAO_COUBE), 'B1': R(t.INCONCLUSIVO)}) == 1, 'saída 1: B1 INCONCLUSIVO')
confere(t.codigo_saida({'A': R(t.COUBE, True)}) == 1, 'saída 1: asset que sobrou')
confere(t.codigo_saida({}, True) == 1 and t.codigo_saida({}) == 1, 'saída 1: erro geral ou nada rodou')

# 11. resumo: "NÃO COUBE" só com prova
confere(t.resumo({'A': R(t.COUBE)}).startswith('COUBE:'), 'resumo COUBE')
confere('NÃO COUBE' not in t.resumo({'A': R(t.REPROVOU)}) and 'não aciona o plano B' in t.resumo({'A': R(t.REPROVOU)}),
        'resumo de COUBE, MAS REPROVOU não diz "não coube"')
confere('NÃO COUBE' not in t.resumo({'A': R(t.INCONCLUSIVO)}) and t.resumo({'A': R(t.INCONCLUSIVO)}).startswith('INCONCLUSIVO'),
        'resumo de INCONCLUSIVO não diz "não coube"')
confere('passou nas duas metades' in t.resumo({'A': R(t.NAO_COUBE), 'B1': R(t.COUBE), 'B2': R(t.COUBE)}), 'resumo NÃO COUBE com plano B ok')
confere('não passou' in t.resumo({'A': R(t.NAO_COUBE), 'B1': R(t.COUBE), 'B2': R(t.REPROVOU)}), 'resumo NÃO COUBE com plano B reprovado')

confere('não rodou' in t.resumo({'A': R(t.NAO_COUBE), 'B1': R(t.INCONCLUSIVO, True)}), 'resumo: B2 que não rodou aparece como "não rodou"')
confere('plano B não rodou' in t.resumo({'A': R(t.NAO_COUBE, True)}), 'resumo: A com asset sobrando diz que o plano B não rodou')

# 12. origem: os 31 dias com as 16 bandas
cheio = {d: list(t.BANDA_V1.values()) for d in dias}
confere(t.faltas_na_origem(cheio, dias) == [], 'origem completa: nenhuma falta')
falta = dict(cheio, **{'2026_01_15': None, '2026_01_20': [b for b in cheio['2026_01_20'] if b != 'tfolha_C']})
ff = t.faltas_na_origem(falta, dias)
confere(len(ff) == 2 and 'SAB_2026_01_15: não existe' in ff and any('tfolha_C' in x for x in ff),
        'origem incompleta: aponta o dia que falta e a banda que falta')

# 13. montar() com um "ee" falso que faz as contas em numpy e mede a profundidade da descrição da imagem
#     [16/12 ~11h34] a 1ª rodada parou em RecursionError ao montar as 496 bandas: este bloco cobre isso.
class FI:
    """Imagem falsa: lista de (nome, array, tipo) e a profundidade da expressão que a gerou."""
    def __init__(self, bandas, prof):
        self.b, self.prof = bandas, prof

    def _bin(self, outro, f, tipo=None):
        if isinstance(outro, FI):
            assert len(outro.b) == len(self.b), 'bandas em número diferente'
            vs = [o[1] for o in outro.b]
            p = max(self.prof, outro.prof)
        else:
            vs = [np.full_like(self.b[0][1], outro, dtype=float)] * len(self.b)
            p = self.prof
        return FI([(n, f(a, v), tipo or tp) for (n, a, tp), v in zip(self.b, vs)], p + 1)

    def _un(self, f, tipo):
        return FI([(n, f(a), tipo or tp) for n, a, tp in self.b], self.prof + 1)

    def select(self, nomes, novos=None):
        nomes = [nomes] if isinstance(nomes, str) else nomes
        novos = [novos] if isinstance(novos, str) else novos
        d = {n: (a, tp) for n, a, tp in self.b}
        return FI([((novos or nomes)[k], d[n][0], d[n][1]) for k, n in enumerate(nomes)], self.prof + 1)

    def rename(self, nomes):
        nomes = [nomes] if isinstance(nomes, str) else nomes
        assert len(nomes) == len(self.b)
        return FI([(nomes[k], a, tp) for k, (_, a, tp) in enumerate(self.b)], self.prof + 1)

    def toFloat(self): return self._un(lambda a: a.astype(float), 'float')
    def toUint16(self): return self._un(lambda a: a.astype(float), 'uint16')
    def toInt16(self): return self._un(lambda a: a.astype(float), 'int16')
    def floor(self): return self._un(np.floor, None)
    def subtract(self, o): return self._bin(o, lambda a, v: a - v)
    def divide(self, o): return self._bin(o, lambda a, v: a / v)
    def add(self, o): return self._bin(o, lambda a, v: a + v)
    def max(self, o): return self._bin(o, np.maximum)
    def min(self, o): return self._bin(o, np.minimum)
    def lt(self, o): return self._bin(o, lambda a, v: (a < v).astype(float), 'bool')
    def gt(self, o): return self._bin(o, lambda a, v: (a > v).astype(float), 'bool')
    def Or(self, o): return self._bin(o, lambda a, v: ((a > 0) | (v > 0)).astype(float), 'bool')
    def set(self, props): self.props = props; return self


rng = np.random.default_rng(16)
FORMA = (3, 4)
ORIGEM = {}
for d in dias:
    for c in t.TODAS:
        tb = dv.TABELA[c]
        lo_, hi_ = t.LIMITES_INT[tb['tipo']]
        base = rng.uniform(lo_ * tb['escala'] + tb['desloc'], hi_ * tb['escala'] + tb['desloc'], FORMA)
        base[0, 0] = (hi_ + 50) * tb['escala'] + tb['desloc']        # acima do limite: tem de ser cortado
        ORIGEM[(d, t.BANDA_V1[c])] = base


class FakeImageMod:
    def __call__(self, caminho):
        dia = caminho.rsplit('SAB_', 1)[1]
        return FI([(b, ORIGEM[(dia, b)], 'float') for b in t.BANDA_V1.values()], 0)

    def constant(self, vals):
        return FI([(f'constant_{k}', np.full(FORMA, float(v)), 'float') for k, v in enumerate(vals)], 0)

    def cat(self, imgs):
        # como o cliente real do Earth Engine: um addBands dentro do outro (foi isso que estourou a recursão)
        r = imgs[0]
        for i in imgs[1:]:
            r = FI(r.b + i.b, max(r.prof, i.prof) + 1)
        return r


class FakeColl:
    def __init__(self, imgs): self.imgs = imgs
    def toBands(self):
        return FI([(f'{k}_{n}', a, tp) for k, i in enumerate(self.imgs) for n, a, tp in i.b], max(i.prof for i in self.imgs) + 1)


class FakeEE2:
    Image = FakeImageMod()
    class ImageCollection:
        @staticmethod
        def fromImages(imgs): return FakeColl(imgs)


for var in ('A', 'B1', 'B2'):
    cs = t.VARIANTES[var]
    o, g, ns, k = t.montar(FakeEE2, cs, dias)
    esperado = t.nomes_da_variante(cs, dias)
    confere(ns == esperado and [x[0] for x in g.b] == esperado and [x[0] for x in o.b] == esperado
            and [x[0] for x in k.b] == esperado, f'montar {var}: {len(esperado)} bandas, nomes e ordem iguais nas 3 imagens')
    confere(all(tp == dv.TABELA[n.rsplit('_', 1)[0]]['tipo'] for n, _, tp in g.b), f'montar {var}: tipo de cada banda = TABELA')
    confere(max(o.prof, g.prof, k.prof) <= 20, f'montar {var}: descrição rasa (profundidade {max(o.prof, g.prof, k.prof)}, limite 20)')
    ok_val, ok_corte = True, True
    for (n, a, _), (_, kc, _) in zip(g.b, k.b):
        c, d = n.rsplit('_', 1)
        x = ORIGEM[(f'{d[:4]}_{d[4:6]}_{d[6:]}', t.BANDA_V1[c])]
        for (ii, jj), v in np.ndenumerate(x):
            q, cortado = t.codificar(float(v), c)
            ok_val &= a[ii, jj] == q
            ok_corte &= bool(kc[ii, jj]) == cortado
    confere(ok_val, f'montar {var}: cada valor gravado = codificar() (round e clamp)')
    confere(ok_corte, f'montar {var}: bandas de corte marcam só os valores fora do limite')
    confere(getattr(g, 'props', {}).get('teste') == t.MARCA, f'montar {var}: imagem leva a marca do teste')

print()
print(f'{len(falhas)} falha(s)' if falhas else 'TUDO OK')
sys.exit(1 if falhas else 0)
