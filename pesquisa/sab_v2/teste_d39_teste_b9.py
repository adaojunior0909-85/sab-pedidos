# [14/12/2026] Teste sintético do d39_teste_b9.py: SEM Earth Engine, sem rede, sem gravar nada (numpy e um "ee" falso).
# Rodar: python3 pesquisa/sab_v2/teste_d39_teste_b9.py
import os
import re
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import d39_teste_b9 as b9  # noqa: E402

REPO = os.path.dirname(os.path.dirname(AQUI))
falhas = []


def confere(ok, msg):
    print(('OK   ' if ok else 'FALHA ') + msg)
    if not ok:
        falhas.append(msg)


def vec_codificar(x, esc, tipo):
    lo, hi = b9.LIMITES_INT[tipo]
    q = np.floor(x / esc + 0.5)
    return np.clip(q, lo, hi), int(((q < lo) | (q > hi)).sum())


rng = np.random.default_rng(14)
# 1. tabela do script == tabela §3.1 do ESCALA_INTEIRO.md (tipo, escala, faixa)
linhas = [l for l in open(os.path.join(REPO, 'pesquisa/resultados_d39/ESCALA_INTEIRO.md'), encoding='utf-8')
          if re.match(r'\| (1|6|7|11|12|13|14|15) \|', l)]
confere(len(linhas) == 8, f'8 linhas da tabela §3.1 achadas ({len(linhas)})')
for v, l in zip(b9.VARS, linhas):
    c = [x.strip() for x in l.split('|')]
    esc = float(c[4].replace(',', '.'))
    faixa = [float(t.replace('.', '').replace(',', '.').replace('−', '-')) for t in re.split(r' a ', c[6])]
    confere(c[3] == v[2] and abs(esc - v[3]) < 1e-12 and abs(faixa[0] - v[4]) < 1e-9 and abs(faixa[1] - v[5]) < 1e-9,
            f'{v[0]}: tipo {v[2]}, escala {v[3]}, faixa {v[4]} a {v[5]} iguais à §3.1')
    lo, hi = b9.LIMITES_INT[v[2]]
    confere(abs(hi * v[3] - v[5]) < 1e-6, f'{v[0]}: faixa máxima = {hi} × escala')

# 2. ida e volta: erro ≤ meia escala, viés ~0 (arredondar, não truncar), 0 cortados dentro da faixa
for curto, banda, tipo, esc, lo, hi in b9.VARS:
    x = rng.uniform(max(lo, -60), min(hi, 60 if lo < 0 else 700), 200000)
    q, cort = vec_codificar(x, esc, tipo)
    err = q * esc - x
    confere(np.abs(err).max() <= b9.tolerancia(esc) and cort == 0 and abs(err.mean()) < esc / 50,
            f'{curto}: erro máx {np.abs(err).max():.6f} ≤ {b9.tolerancia(esc):.6f}; viés {err.mean():+.2e}; cortados {cort}')
    # a função escalar do script dá o mesmo que a vetorial
    for xi in x[:50]:
        qi, ci = b9.codificar(float(xi), esc, tipo)
        assert qi == vec_codificar(np.array([xi]), esc, tipo)[0][0] and not ci

# 3. fora da faixa: conta os cortados e nunca produz o ausente reservado
for curto, banda, tipo, esc, lo, hi in b9.VARS:
    qa, ca = b9.codificar(hi * 10 + 1, esc, tipo)
    qb, cb = b9.codificar(-1e9, esc, tipo)
    lo_i, hi_i = b9.LIMITES_INT[tipo]
    confere(ca and cb and qa == hi_i and qb == lo_i and b9.AUSENTE[tipo] not in (qa, qb),
            f'{curto}: fora da faixa corta em {lo_i}..{hi_i}, conta o corte e não gera o ausente {b9.AUSENTE[tipo]}')
confere(b9.codificar(None, 0.01, 'int16') == (None, False) and b9.codificar(float('nan'), 0.01, 'int16') == (None, False),
        'ausente (None ou nan) continua ausente, não vira número')
confere(b9.codificar(-0.004, 0.01, 'int16')[0] == 0 and b9.codificar(0.005, 0.01, 'int16')[0] == 1,
        'meios arredondam para cima (−0,004→0; 0,005→1), não truncam')
confere(abs(b9.decodificar(b9.codificar(12.345, 0.01, 'int16')[0], 0.01) - 12.35) < 1e-9, 'decodificar(q) = q × escala')
confere(abs(b9.decodificar(1235, 0.01) - 12.35) < 1e-9 and abs(b9.decodificar(1235, 0.01) - 0.1235) > 1, 'dupla escala seria pega (abs)')

# 4. dias e nomes
confere(b9.dias_do_teste(3) == ['2026_01_01', '2026_01_02', '2026_01_03'], 'dias_do_teste(3) = 01 a 03/01/2026')
confere(b9.dias_do_teste(1) == ['2026_01_01'], 'dias_do_teste(1)')
for ruim in (0, 4):
    try:
        b9.dias_do_teste(ruim)
        confere(False, f'dias_do_teste({ruim}) deveria recusar')
    except ValueError:
        confere(True, f'dias_do_teste({ruim}) recusa (só 1 a 3 dias)')
confere(b9.nome_banda('tasmax', '2026_01_03') == 'tasmax_20260103', 'nome da banda = <curto>_AAAAMMDD')
confere(len({b9.nome_banda(v[0], d) for v in b9.VARS for d in b9.dias_do_teste(3)}) == 24, '8 variáveis × 3 dias = 24 bandas distintas')

# 5. guarda: só SAB_SIM/TESTE_B9_*
for ok_id in (b9.ASSET_16, b9.ASSET_32):
    confere(b9.guarda(ok_id) == ok_id, f'guarda aceita {ok_id.split("/")[-1]}')
for ruim in (f'{b9.RAIZ}/SAB_V1/SAB_2026_01_01', f'{b9.RAIZ}/SAB_V1', f'{b9.RAIZ}/SAB_SIM/TESTE_BANDAS_V2_2026_01',
             f'{b9.RAIZ}/SAB_SIM', f'{b9.RAIZ}/SAB_V2/TESTE_B9_X', b9.PREFIXO + 'X/SAB_V1', f'{b9.RAIZ}/SAB_SIM/E0'):
    try:
        b9.guarda(ruim)
        confere(False, f'guarda deveria recusar {ruim}')
    except RuntimeError:
        confere(True, f'guarda recusa {ruim.replace(b9.RAIZ, "…")}')


# 6. apagar com "ee" falso: só apaga com a marca certa; não apaga o que não existe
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


b9.time.sleep = lambda s: None
f = EEFalso({b9.ASSET_16: {'properties': {'teste': b9.MARCA}}})
confere(b9.apagar(f, b9.ASSET_16) == 'apagado e conferido' and f.apagados == [b9.ASSET_16], 'apagar: asset com a marca é apagado e conferido')
f = EEFalso({b9.ASSET_32: {'properties': {}}})
try:
    b9.apagar(f, b9.ASSET_32)
    confere(False, 'apagar sem marca deveria recusar')
except RuntimeError:
    confere(f.apagados == [], 'apagar: asset sem a marca NÃO é apagado')
f = EEFalso({})
confere(b9.apagar(f, b9.ASSET_16) == 'não existia' and f.apagados == [], 'apagar: asset inexistente não apaga nada')
try:
    b9.apagar(f, f'{b9.RAIZ}/SAB_V1/SAB_2026_01_01')
    confere(False, 'apagar no SAB_V1 deveria recusar')
except RuntimeError:
    confere(f.apagados == [], 'apagar: SAB_V1 recusado antes de qualquer chamada')

# 7. veredito
nomes = [b9.nome_banda(v[0], d) for d in b9.dias_do_teste(1) for v in b9.VARS]
def tipo_real(n):   # como o Earth Engine devolve: 'INT' e o intervalo do tipo
    return ('INT', 0, 65535) if next(v[2] for v in b9.VARS if n.startswith(v[0] + '_')) == 'uint16' else ('INT', -32768, 32767)


tipos = {n: tipo_real(n) for n in nomes}
esc = {v[0]: v[3] for v in b9.VARS}
# grade real do SAB_V1 (lida em 14/12 no Code Editor): 452 x 391, pixel 0,0999985°, oeste -74,0, norte 5,3
AF = dict(scaleX=0.09999847412109375, scaleY=-0.09999847412109375, translateX=-74.0, translateY=5.300001621246338)
def asset_grade(w, h, **mudar):
    return {'bands': [{'id': 'x', 'grid': {'dimensions': {'width': w, 'height': h}, 'affineTransform': dict(AF, **mudar)}}]}
G_ORIG = b9.grade_de_asset(asset_grade(452, 391))
bom = dict(n_bandas=8, nomes=nomes, tipos_por_banda=tipos, erro_por_var={k: e / 2 for k, e in esc.items()}, cortados=0, mascara_igual=True,
           grade_origem=G_ORIG, grade_gravada=b9.grade_de_asset(asset_grade(452, 391)))
confere(b9.veredito(bom, 8, nomes, esc, True)[0], 'veredito: caso bom passa (tipo no formato real INT)')
for campo, valor, rot in (('cortados', 3, 'pixels cortados'), ('mascara_igual', False, 'máscara diferente'),
                          ('n_bandas', 7, 'bandas faltando'), ('erro_por_var', {k: e for k, e in esc.items()}, 'erro de 1 escala')):
    ruim = dict(bom, **{campo: valor})
    confere(not b9.veredito(ruim, 8, nomes, esc, True)[0], f'veredito: {rot} reprova')
confere(not b9.veredito(dict(bom, erro_por_var={}), 8, nomes, esc, True)[0], 'veredito: erro não medido reprova')
confere(not b9.veredito(dict(bom, grade_gravada=b9.grade_de_asset(asset_grade(394, 393))), 8, nomes, esc, True)[0],
        'veredito: grade gravada 394 x 393 (a do B9 que falhou) contra a origem 452 x 391 reprova')
confere(not b9.veredito(dict(bom, grade_gravada=b9.grade_de_asset(asset_grade(452, 392))), 8, nomes, esc, True)[0], 'veredito: 1 linha a mais reprova')
confere(not b9.veredito(dict(bom, grade_gravada=b9.grade_de_asset(asset_grade(452, 391, translateX=-73.9))), 8, nomes, esc, True)[0],
        'veredito: mesma dimensão com canto deslocado de 1 pixel reprova (compara o affineTransform)')
confere(not b9.veredito(dict(bom, grade_gravada=None), 8, nomes, esc, True)[0], 'veredito: grade gravada não lida reprova')
confere(not b9.veredito(dict(bom, grade_origem=None), 8, nomes, esc, True)[0], 'veredito: grade da origem não lida reprova')
confere(b9.veredito(dict(bom, grade_origem=b9.grade_de_asset(asset_grade(394, 394)), grade_gravada=b9.grade_de_asset(asset_grade(394, 394))),
                    8, nomes, esc, True)[0], 'veredito: não há 394 x 394 fixo; vale a grade lida (qualquer tamanho igual passa)')
confere('N_PIXELS' not in open(os.path.join(AQUI, 'd39_teste_b9.py'), encoding='utf-8').read().split('def veredito')[1].split('# ---- Earth Engine')[0],
        'veredito: sem 394 fixo')
troc = dict(tipos, pr_20260101=('INT', -32768, 32767), tasmax_20260101=('INT', 0, 65535))
confere(not b9.veredito(dict(bom, tipos_por_banda=troc), 8, nomes, esc, True)[0], 'veredito: tipo trocado (int16 no lugar de uint16 e o inverso) reprova')
confere(not b9.veredito(dict(bom, tipos_por_banda=dict(tipos, pr_20260101=('FLOAT', 0, 1))), 8, nomes, esc, True)[0], 'veredito: banda float reprova no 16 bits')

# 8. formato brasileiro dos números
confere(b9.dec_br(117.05, 3) == '117,050' and b9.dec_br(1234.5, 3) == '1.234,500' and b9.n_br(5123456) == '5.123.456',
        'números: 117,050; 1.234,500; 5.123.456 (sem trocar milhar por decimal)')
confere(b9.txt_cota(28603, 117.05e9) == '28.603 assets; 117,050 GB' and b9.txt_cota(28603, None) == '28.603 assets; bytes indisponíveis',
        'texto da cota: ordem certa e o número de assets não some se os bytes falham')

# 9. grade lida da origem (3ª versão, 14/12): nada de 394 x 394 fixo; borda, transform e exportação saem da grade lida
import inspect
src = open(os.path.join(AQUI, 'd39_teste_b9.py'), encoding='utf-8').read()
confere(not re.search(r'\b394\b', re.sub(r'#.*', '', src)), 'código sem o número 394 (só comentários o citam)')
confere(not hasattr(b9, 'N_PIXELS') and not hasattr(b9, 'TRANSFORM') and not hasattr(b9, 'BORDA'), 'sem N_PIXELS, TRANSFORM nem BORDA fixos no módulo')
confere(G_ORIG['largura'] == 452 and G_ORIG['altura'] == 391, 'grade_de_asset lê 452 x 391')
confere(G_ORIG['transform'] == [0.09999847412109375, 0.0, -74.0, 0.0, -0.09999847412109375, 5.300001621246338], 'grade_de_asset monta o transform [escalaX, 0, oeste, 0, escalaY, norte] (cisalhamento ausente = 0)')
oeste, sul, leste, norte = G_ORIG['borda']
confere(abs(oeste + 74.0) < 1e-12 and abs(norte - 5.300001621246338) < 1e-12 and abs((leste - oeste) / 0.09999847412109375 - 452) < 1e-9
        and abs((norte - sul) / 0.09999847412109375 - 391) < 1e-9, f'borda = 452 x 391 pixels exatos ({leste:.4f}, {sul:.4f})')
for ruim, rot in ((dict(bands=[]), 'sem bandas'), ({'bands': [{'id': 'x', 'grid': {'dimensions': {'width': 0, 'height': 5}, 'affineTransform': AF}}]}, 'largura 0'),
                  ({'bands': [{'id': 'x', 'grid': {'dimensions': {'width': 5, 'height': 5}}}]}, 'sem affineTransform')):
    try:
        b9.grade_de_asset(ruim)
        confere(False, f'grade_de_asset deveria recusar ({rot})')
    except ValueError:
        confere(True, f'grade_de_asset recusa asset {rot}')
confere(b9.grades_iguais(G_ORIG, b9.grade_de_asset(asset_grade(452, 391))) and not b9.grades_iguais(G_ORIG, b9.grade_de_asset(asset_grade(451, 391))),
        'grades_iguais compara dimensões')
src_exp, src_conf, src_mont, src_diag = (inspect.getsource(f) for f in (b9.exportar, b9.conferir, b9.montar, b9.diagnostico))
confere("regiao_exportacao(GRADE['borda'], GRADE['transform'])" in src_exp and "GRADE['transform']" in src_exp and 'TRANSFORM' not in src_exp
        and "Rectangle(GRADE['borda']" not in src_exp, 'exportar usa a região recuada (regiao_exportacao) e o transform da grade lida')
# região recuada: 0,25 pixel para dentro de cada borda; 452 x 391 pelas regras "toca" e "centro dentro"
import math
reg = b9.regiao_exportacao(G_ORIG['borda'], G_ORIG['transform'])
tx = 0.09999847412109375
confere(all(abs(a - b) < 1e-9 for a, b in zip(reg, [oeste + tx / 4, sul + tx / 4, leste - tx / 4, norte - tx / 4])), 'região de exportação = borda recuada em 0,25 pixel nos 4 lados')
confere(reg[0] > oeste and reg[1] > sul and reg[2] < leste and reg[3] < norte, 'região de exportação fica estritamente dentro da borda')
cx0, cx1 = (reg[0] - oeste) / tx, (reg[2] - oeste) / tx
cy0, cy1 = (norte - reg[3]) / tx, (norte - reg[1]) / tx
toca = (math.ceil(cx1) - math.floor(cx0), math.ceil(cy1) - math.floor(cy0))
centro = (math.floor(cx1 + .5) - math.floor(cx0 + .5), math.floor(cy1 + .5) - math.floor(cy0 + .5))
confere(toca == (452, 391) and centro == (452, 391), f'região recuada dá 452 x 391 pela regra "toca" {toca} e pela "centro" {centro}')
confere("GRADE['borda']" not in src_exp.replace("regiao_exportacao(GRADE['borda']", ''), 'exportar não usa a borda exata como região')
confere("GRADE['borda']" in src_conf and "GRADE['transform']" in src_conf, 'conferir (reduceRegion) usa a borda e o transform da grade lida')
confere('unmask' not in src_mont.split('"""', 2)[2], 'montar: sem unmask (a máscara da origem é mantida)')
confere('ler_grade(ee, DIAS_USADOS[0])' in inspect.getsource(b9.main) and 'SAB_V1' in inspect.getsource(b9.ler_grade),
        'main lê a grade de SAB_V1/SAB_<dia 1> antes de exportar')

# 9b. diagnóstico: as 4 faixas de borda cobrem exatamente 1 pixel de cada lado da grade lida
b9.GRADE = G_ORIG
t = 0.09999847412109375
lb = b9.linhas_borda()
confere(set(lb) == {'oeste', 'leste', 'norte', 'sul'}, 'diagnóstico: 4 bordas (oeste, leste, norte, sul)')
confere(abs((lb['oeste'][2] - lb['oeste'][0]) - t) < 1e-9 and abs((lb['norte'][3] - lb['norte'][1]) - t) < 1e-9
        and abs((lb['leste'][2] - lb['leste'][0]) - t) < 1e-9 and abs((lb['sul'][3] - lb['sul'][1]) - t) < 1e-9, 'diagnóstico: cada faixa tem 1 pixel de espessura')
confere(lb['oeste'][0] == oeste and lb['leste'][2] == leste and lb['norte'][3] == norte and lb['sul'][1] == sul, 'diagnóstico: cada faixa encosta na borda da grade lida')
c_diag = dict(dif_mascara={'pr_20260101': (70797.0, 70798.0)},
              soma_mascara={'pr_20260101': (70797.0, 70798.0), 'tasmax_20260101': (70797.0, 70797.0)},
              diag={'grade_origem': ({'width': 452, 'height': 391}, G_ORIG['transform']),
                    'grade_gravada': ({'width': 452, 'height': 391}, G_ORIG['transform']),
                    'bordas': {'oeste': (10.0, 10.0), 'leste': (0.0, None), 'norte': (None, None), 'sul': (3.0, 2.5)}})
txt = '\n'.join(b9.texto_diagnostico(c_diag))
confere('Grade da origem' in txt and 'Grade da gravada' in txt and 'affineTransform' in txt, 'diagnóstico: LOG traz a grade (dimensões e affineTransform) da origem e da gravada')
confere('1 banda(s)' in txt and 'pr_20260101 70797 → 70798 (+1)' in txt, 'diagnóstico: LOG traz as bandas que diferem pela parte inteira, com a diferença')
confere('Soma de máscara de todas as bandas' in txt and 'tasmax_20260101 70797 → 70797 (+0)' in txt, 'diagnóstico: LOG traz a soma de máscara de TODAS as bandas (também as iguais)')
confere(all(f'borda {l}' in txt for l in ('oeste', 'leste', 'norte', 'sul')), 'diagnóstico: LOG traz os pixels válidos nas 4 bordas')
confere('0 banda(s)' in '\n'.join(b9.texto_diagnostico(dict(dif_mascara={}, diag={}))), 'diagnóstico: sem diferença, diz 0 bandas')
confere('não lida' in '\n'.join(b9.texto_diagnostico(dict(dif_mascara={}, diag={'erro_grade': 'x', 'erro_bordas': 'y'}))),
        'diagnóstico: erro ao ler vira texto, não derruba')

# 9c. máscara comparada com int() (régua do commit 0cb43d8, regra 5) e LOG coerente com o critério
confere(int(70797.9) != int(70798.0) and int(70797.6) == int(70797.0), 'máscara: int() como no 0cb43d8')
confere('int(v0.get(n)' in src_conf and 'round(v0.get(n)' not in src_conf, 'conferir usa int() na máscara (não round())')
confere('int(v[0]) != int(v[1])' in src_conf and 'round(v[0])' not in src_conf, 'conferir: dif_mascara usa o mesmo critério (int) de mascara_igual, sem contradição no LOG')
confere('soma_mascara' in src_conf and 'diagnostico(' in src_conf, 'conferir devolve a soma de máscara de todas as bandas e o diagnóstico')

# 9d. diagnostico() com Earth Engine falso que falha: nunca derruba, vira texto
class EEQuebrado:
    class EEException(Exception):
        pass
    data = None
    def __getattr__(self, n):
        raise RuntimeError('Earth Engine indisponível (falso)')
d = b9.diagnostico(EEQuebrado(), 'x', asset_grade(452, 391), None, None, ['pr_20260101'], {})
confere('erro_bordas' in d and 'Earth Engine indisponível' in d['erro_bordas'], 'diagnostico: Earth Engine falhando vira texto em erro_bordas (não levanta)')
confere('grade_origem' in d and 'grade_gravada' in d, 'diagnostico: a grade (origem e gravada) sai mesmo com o Earth Engine falhando nas bordas')
d2 = b9.diagnostico(EEQuebrado(), 'x', {'bands': []}, None, None, ['pr_20260101'], {})
confere('erro_grade' in d2 and 'grade_origem' not in d2, 'diagnostico: asset gravado sem grade vira erro_grade (não levanta)')
# ler_grade usa o caminho SAB_V1/SAB_<dia 1>
pedidos = []
class EELeitor:
    class _D:
        def getAsset(self, i):
            pedidos.append(i)
            return asset_grade(452, 391)
    data = _D()
confere(b9.ler_grade(EELeitor(), '2026_01_01')['largura'] == 452 and pedidos == [f'{b9.SAB_V1}/SAB_2026_01_01'], 'ler_grade lê SAB_V1/SAB_<dia 1>')

# 10. main() com Earth Engine falso: ordem cota, grava, cota, apaga, cota; saída 1 na falha; só 16 bits sem B9_FLOAT32
import io
import types
import contextlib


LER_GRADE_REAL = b9.ler_grade


def rodar_main(estado_export, float32=False, ok_veredito=True):
    chamadas = []
    sys.modules['ee'] = types.ModuleType('ee')
    sys.modules['escoamento_camels'] = types.ModuleType('escoamento_camels')
    b9.cota = lambda ee: (chamadas.append('cota'), (28603, 117050000000))[1]
    b9.ler_grade = lambda ee, dia: (chamadas.append('grade_' + dia), G_ORIG)[1]
    b9.montar = lambda ee, dias, inteiro: (chamadas.append('montar_' + ('16' if inteiro else '32')), ('o', 'i', [b9.nome_banda(v[0], dias[0]) for v in b9.VARS], None))[1]
    b9.exportar = lambda ee, img, destino, variante: (chamadas.append('grava_' + variante), {'state': estado_export, 'final': True})[1]
    b9.apagar = lambda ee, destino: (chamadas.append('apaga'), 'apagado e conferido')[1]
    nm = [b9.nome_banda(v[0], '2026_01_01') for v in b9.VARS]
    b9.conferir = lambda *a: dict(bom, nomes=nm, tipos_por_banda={n: tipo_real(n) for n in nm}, size=1000, n_validos=10,
                                  px=(452, 391), dif_mascara={}, soma_mascara={nm[0]: (5.0, 5.0)}, diag=c_diag['diag'],
                                  cortados=0 if ok_veredito else 5,
                                  erro_por_var=bom['erro_por_var'] if a[5] else {k: 0.0 for k in esc})
    os.environ['B9_DIAS'] = '1'
    os.environ['B9_FLOAT32'] = '1' if float32 else '0'
    b9.SAIDA = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'TESTE_B9_sintetico.md')
    cod = 0
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            b9.main()
        except SystemExit as e:
            cod = e.code or 0
    return chamadas, cod


ch, cod = rodar_main('COMPLETED')
confere(cod == 0 and [c for c in ch if c != 'montar_16'] == ['cota', 'grade_2026_01_01', 'apaga', 'apaga', 'grava_16BITS', 'cota', 'apaga', 'cota'],
        f'main: ordem cota, limpeza, grava, cota com asset, apaga, cota; saída 0 ({ch}, código {cod})')
confere('grava_FLOAT32' not in ch, 'main: sem B9_FLOAT32 não grava float32')
rel = open(b9.SAIDA, encoding='utf-8').read()
confere('452 x 391' in rel and 'Grade da origem' in rel and 'Soma de máscara de todas as bandas' in rel and 'borda oeste' in rel,
        'main: o TESTE_B9.md traz a grade lida, o diagnóstico (grade, soma de máscara de todas as bandas, bordas)')
confere('PASSOU' in rel and 'NÃO PASSOU' not in rel, 'main: o veredito do caso bom é PASSOU (ignora diag e dif_mascara)')
# o diagnóstico nunca reprova: dif_mascara não vazia com mascara_igual verdadeiro e o erro de leitura da grade não mudam o veredito
ok_a = b9.veredito(dict(bom, dif_mascara={'x': (1, 2)}, diag={'erro_grade': 'x'}), 8, nomes, esc, True)[0]
confere(ok_a, 'veredito ignora diag e dif_mascara (só mascara_igual decide)')
# main com a grade que não lê: ler_grade REAL, Earth Engine falso cujo getAsset falha em SAB_V1/SAB_<dia 1>
sys.modules['ee'] = types.ModuleType('ee')
sys.modules['escoamento_camels'] = types.ModuleType('escoamento_camels')
reg = []
class _DQuebrada:
    def getAsset(self, i):
        reg.append('getAsset ' + i)
        raise RuntimeError('asset não lido (falso)')
sys.modules['ee'].data = _DQuebrada()
b9.ler_grade = LER_GRADE_REAL
b9.cota = lambda ee: (reg.append('cota'), (28603, 117050000000))[1]
b9.montar = lambda *a: (reg.append('montar'), None)[1]
b9.exportar = lambda *a: (reg.append('exportar'), None)[1]
b9.apagar = lambda ee, d: (reg.append('apagar'), 'x')[1]
b9.conferir = lambda *a: (reg.append('conferir'), None)[1]
os.environ['B9_DIAS'] = '1'
os.environ['B9_FLOAT32'] = '0'
b9.SAIDA = os.path.join(os.environ.get('TMPDIR', '/tmp'), 'TESTE_B9_sintetico_sem_grade.md')
cod_sg = 0
with contextlib.redirect_stdout(io.StringIO()):
    try:
        b9.main()
    except SystemExit as e:
        cod_sg = e.code
confere(cod_sg == 1, 'main: sem conseguir ler a grade da origem sai com código 1')
confere(reg.count('getAsset ' + f'{b9.SAB_V1}/SAB_2026_01_01') == 1, f'main: o ler_grade real pediu SAB_V1/SAB_<dia 1> ({reg})')
confere(not any(x in reg for x in ('montar', 'exportar', 'apagar', 'conferir')), f'main: sem a grade, montar, exportar, apagar e conferir não foram chamados ({reg})')
confere('ERRO geral' in open(b9.SAIDA, encoding='utf-8').read(), 'main: o relatório registra o erro de leitura da grade')
ch, cod = rodar_main('FAILED')
confere(cod == 1 and 'apaga' in ch, f'main: exportação FAILED sai com código 1 e ainda apaga (código {cod})')
ch, cod = rodar_main('COMPLETED', ok_veredito=False)
confere(cod == 1, f'main: veredito NÃO PASSOU sai com código 1 (código {cod})')
ch, cod = rodar_main('COMPLETED', float32=True)
confere('grava_FLOAT32' in ch and cod == 0, f'main: com B9_FLOAT32=1 grava também o float32 (código {cod})')

print('\n' + ('TODOS OS TESTES PASSARAM' if not falhas else f'{len(falhas)} FALHA(S)'))
sys.exit(1 if falhas else 0)
