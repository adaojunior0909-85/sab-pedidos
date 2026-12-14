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
bom = dict(n_bandas=8, nomes=nomes, tipos_por_banda=tipos, erro_por_var={k: e / 2 for k, e in esc.items()}, cortados=0, mascara_igual=True, px=(394, 394))
confere(b9.veredito(bom, 8, nomes, esc, True)[0], 'veredito: caso bom passa (tipo no formato real INT)')
for campo, valor, rot in (('cortados', 3, 'pixels cortados'), ('mascara_igual', False, 'máscara diferente'),
                          ('n_bandas', 7, 'bandas faltando'), ('erro_por_var', {k: e for k, e in esc.items()}, 'erro de 1 escala')):
    ruim = dict(bom, **{campo: valor})
    confere(not b9.veredito(ruim, 8, nomes, esc, True)[0], f'veredito: {rot} reprova')
confere(not b9.veredito(dict(bom, erro_por_var={}), 8, nomes, esc, True)[0], 'veredito: erro não medido reprova')
confere(not b9.veredito(dict(bom, px=(395, 394)), 8, nomes, esc, True)[0], 'veredito: grade 395 x 394 reprova')
troc = dict(tipos, pr_20260101=('INT', -32768, 32767), tasmax_20260101=('INT', 0, 65535))
confere(not b9.veredito(dict(bom, tipos_por_banda=troc), 8, nomes, esc, True)[0], 'veredito: tipo trocado (int16 no lugar de uint16 e o inverso) reprova')
confere(not b9.veredito(dict(bom, tipos_por_banda=dict(tipos, pr_20260101=('FLOAT', 0, 1))), 8, nomes, esc, True)[0], 'veredito: banda float reprova no 16 bits')

# 8. formato brasileiro dos números
confere(b9.dec_br(117.05, 3) == '117,050' and b9.dec_br(1234.5, 3) == '1.234,500' and b9.n_br(5123456) == '5.123.456',
        'números: 117,050; 1.234,500; 5.123.456 (sem trocar milhar por decimal)')
confere(b9.txt_cota(28603, 117.05e9) == '28.603 assets; 117,050 GB' and b9.txt_cota(28603, None) == '28.603 assets; bytes indisponíveis',
        'texto da cota: ordem certa e o número de assets não some se os bytes falham')

# 9. grade: a região da exportação fica 0,25 pixel para dentro de cada borda da grade 394 x 394; as medições usam a BORDA exata
t = abs(b9.TRANSFORM[0])
larg = (b9.REGIAO[2] - b9.REGIAO[0]) / t
alt = (b9.REGIAO[3] - b9.REGIAO[1]) / abs(b9.TRANSFORM[4])
confere(abs(larg - 393.5) < 1e-6 and abs(alt - 393.5) < 1e-6, f'região = {larg:.4f} x {alt:.4f} pixels (393,5 = grade menos meio pixel)')
oeste, norte = b9.TRANSFORM[2], b9.TRANSFORM[5]
leste, sul = oeste + 394 * t, norte - 394 * abs(b9.TRANSFORM[4])
confere(all(abs(d - t / 4) < 1e-9 for d in (b9.REGIAO[0] - oeste, b9.REGIAO[1] - sul, leste - b9.REGIAO[2], norte - b9.REGIAO[3])),
        'região a 0,25 pixel de cada uma das 4 bordas')
cx = [oeste + (i + 0.5) * t for i in range(394)]
cy = [norte - (j + 0.5) * t for j in range(394)]
confere(all(b9.REGIAO[0] < x < b9.REGIAO[2] for x in cx) and all(b9.REGIAO[1] < y < b9.REGIAO[3] for y in cy),
        'os 394 x 394 centros de pixel estão estritamente dentro da região')
confere(all(abs(a - b) < 1e-9 for a, b in zip(b9.BORDA, [oeste, sul, leste, norte])), 'BORDA = borda exata da grade 394 x 394')
# a exportação usa REGIAO e as medições (conferir) usam BORDA
import inspect
src_exp, src_conf = inspect.getsource(b9.exportar), inspect.getsource(b9.conferir)
confere('Rectangle(REGIAO,' in src_exp and 'BORDA' not in src_exp, 'exportar usa REGIAO (0,25 pixel para dentro)')
confere('Rectangle(BORDA,' in src_conf and 'REGIAO' not in src_conf, 'conferir (reduceRegion) usa a BORDA exata')

# 10. main() com Earth Engine falso: ordem cota, grava, cota, apaga, cota; saída 1 na falha; só 16 bits sem B9_FLOAT32
import io
import types
import contextlib


def rodar_main(estado_export, float32=False, ok_veredito=True):
    chamadas = []
    sys.modules['ee'] = types.ModuleType('ee')
    sys.modules['escoamento_camels'] = types.ModuleType('escoamento_camels')
    b9.cota = lambda ee: (chamadas.append('cota'), (28603, 117050000000))[1]
    b9.montar = lambda ee, dias, inteiro: (chamadas.append('montar_' + ('16' if inteiro else '32')), ('o', 'i', [b9.nome_banda(v[0], dias[0]) for v in b9.VARS], None))[1]
    b9.exportar = lambda ee, img, destino, variante: (chamadas.append('grava_' + variante), {'state': estado_export, 'final': True})[1]
    b9.apagar = lambda ee, destino: (chamadas.append('apaga'), 'apagado e conferido')[1]
    nm = [b9.nome_banda(v[0], '2026_01_01') for v in b9.VARS]
    b9.conferir = lambda *a: dict(bom, nomes=nm, tipos_por_banda={n: tipo_real(n) for n in nm}, size=1000, n_validos=10,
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
confere(cod == 0 and [c for c in ch if c != 'montar_16'] == ['cota', 'apaga', 'apaga', 'grava_16BITS', 'cota', 'apaga', 'cota'],
        f'main: ordem cota, limpeza, grava, cota com asset, apaga, cota; saída 0 ({ch}, código {cod})')
confere('grava_FLOAT32' not in ch, 'main: sem B9_FLOAT32 não grava float32')
ch, cod = rodar_main('FAILED')
confere(cod == 1 and 'apaga' in ch, f'main: exportação FAILED sai com código 1 e ainda apaga (código {cod})')
ch, cod = rodar_main('COMPLETED', ok_veredito=False)
confere(cod == 1, f'main: veredito NÃO PASSOU sai com código 1 (código {cod})')
ch, cod = rodar_main('COMPLETED', float32=True)
confere('grava_FLOAT32' in ch and cod == 0, f'main: com B9_FLOAT32=1 grava também o float32 (código {cod})')

print('\n' + ('TODOS OS TESTES PASSARAM' if not falhas else f'{len(falhas)} FALHA(S)'))
sys.exit(1 if falhas else 0)
