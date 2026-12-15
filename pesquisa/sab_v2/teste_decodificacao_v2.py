# [15/12/2026] Teste sintético da função única de decodificação dos 16 bits do SAB_V2.
# Escrito ANTES da função (regra 5 e contrato de 14/12). SEM Earth Engine, sem rede, sem dado real, sem gravar nada.
# Rodar: python3 pesquisa/sab_v2/teste_decodificacao_v2.py
#
# Fontes do que o teste exige (o teste é o "oráculo"; a função futura tem de passar nele):
#  - Contrato da função (registro/SAB_V2_DECISOES.md, entrada de 14/12 "contrato da função única de decodificação"):
#    (1) valor = inteiro × escala + deslocamento;
#    (2) bandas <nome curto>_AAAAMMDD, sem sufixo _cod; só aceita bandas int16 ou uint16; recusa imagem já marcada
#        decodificada = true; marca a saída com decodificada = true;
#    (3) propriedades por nome curto: escala_<curto>, desloc_<curto>, units_<curto> (UDUNITS do PADRAO_NOMES_SAB_V2.md)
#        e codificacao = 'int16/uint16 escalado';
#    (4) uma tabela canônica única (tipo, escala, deslocamento, ausente, unidade); o bloco JS do painel sai dela e é
#        testado contra ela;
#    (5) confere as propriedades da imagem com a tabela e dá erro se divergirem;
#    (6) não corta, não grampeia, não preenche ausentes; mantém a máscara; o valor reservado de ausente nunca vira dado.
#  - Tabela: pesquisa/resultados_d39/ESCALA_INTEIRO.md §3.1 e §3.2, com as reaberturas de 14/12 (topo do
#    SAB_V2_DECISOES.md): mrros uint16, 0,02, deslocamento −10, ausente 65535; mrrob int16, 0,02, deslocamento 0,
#    ausente −32768.
#  - Nomes curtos e unidades: registro/PADRAO_NOMES_SAB_V2.md ("Nomes das bandas do ativo"). As 16 bandas guardadas são
#    as 20 variáveis menos as "só na exportação" (pmqs, mrro, dtr) e o def (ESCALA §3.2: "não se grava").
#  - Recusa do SAB_V1: teste sintético previsto no registro ("a imagem mensal de 31 dias e a recusa do SAB_V1").
#
# INTERFACE (decidida pelo responsável em 15/12/2026: topo do registro/SAB_V2_DECISOES.md, l.3-8, commit 82da6cf;
# o contrato de 14/12 está nas l.38-42 do mesmo arquivo). A função vive em pesquisa/sab_v2/decodificacao_v2.py e expõe
#    TABELA: dict  nome_curto -> {'tipo', 'escala', 'desloc', 'ausente', 'units'}
#    decodificar(img) -> img_nova   (imagem mensal nova em ponto flutuante, mesmos nomes de banda, decodificada = true;
#                                    aceita imagem com só parte das 16 variáveis e confere cada variável presente;
#                                    no Earth Engine um adaptador fino faz o mesmo; o adaptador diário não é testado aqui)
#    bloco_js() -> str              (texto JS do painel, gerado da TABELA)
#    ErroDecodificacao              (exceção levantada em toda recusa)
# Metadados por dia: propriedades <prop>_AAAAMMDD da imagem mensal; escala_, desloc_, units_, codificacao e decodificada
# ficam uma vez por imagem, por nome curto, nunca por dia (interface, item 9; contrato, item 3).
# Formato neutro da imagem (só para o teste, sem EE): ImagemFalsa com .id (texto), .props (dict) e .bandas
# (dict nome -> (tipo 'int16'|'uint16'|'float32', numpy.ma.MaskedArray)). O teste espera bandas 'float64' na saída
# (valor físico; tolerância 1e-9).
# Correções de 15/12 (revisão do decisor-sab, itens 10 a 14): a entrada é conferida depois de cada chamada da função;
# toda chamada ao módulo fora das recusas que der erro vira FALHA com o motivo, sem interromper o teste, que sempre
# chega à linha RESULTADO; metadado por dia de nome neutro é aceito; escala por dia nunca é usada para decodificar.
import calendar
import json
import os
import re
import sys
from dataclasses import dataclass, field

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
falhas = []
SEMENTE = 20261215
FORMA = (5, 7)   # grade sintética pequena


def confere(ok, msg):
    print(('OK    ' if ok else 'FALHA ') + msg)
    if not ok:
        falhas.append(msg)


# ---------------------------------------------------------------- oráculo (escrito à mão a partir das fontes acima)
LIM = {'int16': (-32767, 32767), 'uint16': (0, 65534)}          # o extremo reservado fica fora (ausente)
AUS = {'int16': -32768, 'uint16': 65535}
ESPERADO = {
    # nome curto: (tipo, escala, desloc, units, plausível mín, plausível máx)   [ESCALA §3.1/§3.2; PADRAO_NOMES]
    'pr':      ('uint16', 0.02,   0.0,  'mm d-1',     0.0,  700.0),
    'mrros':   ('uint16', 0.02, -10.0,  'mm d-1',     0.0,  700.0),   # reabertura 14/12
    'mrrob':   ('int16',  0.02,   0.0,  'mm d-1',     0.0,  300.0),   # reabertura 14/12; plausível 0 a ~300: ESCALA §3.2 (l.162)
    'tasmax':  ('int16',  0.01,   0.0,  'degC',     -15.0,   50.0),
    'tasmin':  ('int16',  0.01,   0.0,  'degC',     -15.0,   40.0),
    'tsl':     ('int16',  0.01,   0.0,  'degC',     -10.0,   60.0),
    'ts':      ('int16',  0.01,   0.0,  'degC',     -20.0,   75.0),
    'hurs':    ('uint16', 0.01,   0.0,  '%',          0.0,  100.0),
    'u2':      ('uint16', 0.01,   0.0,  'm s-1',      0.0,   25.0),
    'rsds':    ('uint16', 0.01,   0.0,  'MJ m-2 d-1', 0.0,   45.0),
    'vpd':     ('uint16', 0.001,  0.0,  'kPa',        0.0,    8.0),
    'eto':     ('uint16', 0.01,   0.0,  'mm d-1',     0.0,   15.0),
    'evspsbl': ('int16',  0.001,  0.0,  'mm d-1',    -2.0,   15.0),
    'tran':    ('int16',  0.001,  0.0,  'mm d-1',    -1.0,   12.0),
    'sm05':    ('uint16', 0.0001, 0.0,  'm3 m-3',     0.0,    0.8),
    'sm100':   ('uint16', 0.0001, 0.0,  'm3 m-3',     0.0,    0.8),
}
NAO_GRAVADAS = ['pmqs', 'mrro', 'dtr', 'def']


def codificar_oraculo(x, tipo, escala, desloc):
    """Codificação de referência (ESCALA §1, passo 2: round() e depois clamp()); devolve cortes.
    floor(x/escala + 0,5) arredonda o meio para cima; o round() do Earth Engine arredonda o meio para longe do zero.
    Diferem só em meios exatos negativos, que os valores sintéticos deste teste não produzem; a decodificação não
    arredonda, então isso não muda o que se cobra da função."""
    q = np.floor((x - desloc) / escala + 0.5)
    lo, hi = LIM[tipo]
    cortes = int(np.sum((q < lo) | (q > hi)))
    return np.clip(q, lo, hi).astype(np.int64), cortes


@dataclass
class ImagemFalsa:
    id: str
    props: dict = field(default_factory=dict)
    bandas: dict = field(default_factory=dict)


def props_corretas(nomes_curto):
    p = {'codificacao': 'int16/uint16 escalado'}
    for c in nomes_curto:
        tipo, esc, desl, units, *_ = ESPERADO[c]
        p[f'escala_{c}'] = esc
        p[f'desloc_{c}'] = desl
        p[f'units_{c}'] = units
    return p


def imagem_sintetica(ano, mes, dias=None, curtos=None, rng=None, ausente_frac=0.1):
    """Imagem mensal SAB_V2_AAAA_MM com bandas <curto>_AAAAMMDD, valores plausíveis codificados pelo oráculo."""
    rng = rng or np.random.default_rng(SEMENTE)
    curtos = curtos or list(ESPERADO)
    ndias = dias or calendar.monthrange(ano, mes)[1]
    img = ImagemFalsa(id=f'projects/clima-492922/assets/SAB_V2/SAB_V2_{ano:04d}_{mes:02d}',
                      props=props_corretas(curtos))
    fisico = {}
    for d in range(1, ndias + 1):
        for c in curtos:
            tipo, esc, desl, _u, lo, hi = ESPERADO[c]
            x = rng.uniform(lo, hi, FORMA)
            x.flat[0], x.flat[1] = lo, hi                       # extremos plausíveis sempre presentes
            q, cortes = codificar_oraculo(x, tipo, esc, desl)
            assert cortes == 0, f'oráculo cortou {c}'
            mask = rng.random(FORMA) < ausente_frac
            mask.flat[0] = mask.flat[1] = False
            bruto = np.where(mask, AUS[tipo], q)                # ausente reservado nos pixels mascarados
            nome = f'{c}_{ano:04d}{mes:02d}{d:02d}'
            img.bandas[nome] = (tipo, np.ma.MaskedArray(bruto, mask=mask))
            fisico[nome] = np.ma.MaskedArray(x, mask=mask)
    return img, fisico


def copia(img):
    return ImagemFalsa(img.id, dict(img.props),
                       {k: (t, np.ma.MaskedArray(v.data.copy(), mask=np.ma.getmaskarray(v).copy()))
                        for k, (t, v) in img.bandas.items()})


# ---------------------------------------------------------------- 0. o próprio oráculo (passa sem a função)
print('--- 0. oráculo (fontes) ---')
confere(len(ESPERADO) == 16, '16 bandas guardadas (20 variáveis menos pmqs, mrro, dtr e def)')
for c, (tipo, esc, desl, _u, lo, hi) in ESPERADO.items():
    vmax = LIM[tipo][1] * esc + desl
    vmin = LIM[tipo][0] * esc + desl
    confere(vmin <= lo and vmax >= hi, f'{c}: faixa representável [{vmin:g}; {vmax:g}] cobre o plausível [{lo:g}; {hi:g}]')
confere(abs((LIM['uint16'][1] * 0.02 - 10) - 1300.68) < 1e-9, 'mrros: máximo 1.300,68 mm (registro de 14/12)')
confere(abs(LIM['int16'][1] * 0.02 - 655.34) < 1e-9, 'mrrob: máximo 655,34 mm (registro de 14/12)')
confere(ESPERADO['mrros'][0] == 'uint16' and ESPERADO['mrros'][2] == -10.0, 'mrros: uint16, deslocamento −10')
confere(ESPERADO['mrrob'][0] == 'int16' and ESPERADO['mrrob'][2] == 0.0, 'mrrob: int16, deslocamento 0')

# ---------------------------------------------------------------- 1 a 8. a função (falha enquanto não existir)
try:
    import decodificacao_v2 as dv          # noqa: E402  (ainda NÃO existe: o teste vem antes do código)
except (Exception, SystemExit) as e:               # (11) ImportError ou erro dentro do módulo: FALHA, o teste segue
    dv = None
    confere(False, f'função não existe ainda: import decodificacao_v2 falhou ({e}); itens 1 a 8 não puderam rodar')

if dv is not None:
    Erro = getattr(dv, 'ErroDecodificacao', None)
    confere(isinstance(Erro, type) and issubclass(Erro, Exception), 'módulo expõe a exceção ErroDecodificacao')
    if Erro is None:
        class Erro(Exception):          # nenhuma exceção real será desta classe: toda recusa vira FALHA
            pass

    def estado(im):
        return (im.id, json.dumps(im.props, sort_keys=True, default=str),
                {k: (t, v.data.copy(), np.ma.getmaskarray(v).copy()) for k, (t, v) in im.bandas.items()})

    def igual(a, b):
        return (a[0] == b[0] and a[1] == b[1] and a[2].keys() == b[2].keys()
                and all(a[2][k][0] == b[2][k][0] and np.array_equal(a[2][k][1], b[2][k][1])
                        and np.array_equal(a[2][k][2], b[2][k][2]) for k in a[2]))

    class _Falhou(Exception):
        """Chamada ao módulo que já virou FALHA; só encerra a seção em que ocorreu."""

    def chama(img, rotulo):
        """(10)(11) decodificar fora das recusas: confere a entrada depois da chamada; erro vira FALHA com o motivo."""
        antes = estado(img)
        try:
            out = dv.decodificar(img)
        except (Exception, SystemExit) as e:
            confere(False, f'{rotulo}: decodificar levantou {type(e).__name__}: {e}')
            raise _Falhou()
        finally:
            confere(igual(antes, estado(img)), f'{rotulo}: a entrada não foi alterada (dados, máscaras, tipos, props e id)')
        if not (hasattr(out, 'bandas') and hasattr(out, 'props') and isinstance(out.bandas, dict)
                and isinstance(out.props, dict)):
            confere(False, f'{rotulo}: decodificar não devolveu uma imagem (.bandas e .props)')
            raise _Falhou()
        return out

    def secao(titulo, corpo):
        """(11) toda seção roda até o fim ou vira FALHA com o motivo; o teste sempre chega à linha RESULTADO."""
        print(titulo)
        try:
            corpo()
        except _Falhou:
            pass
        except (Exception, SystemExit) as e:
            confere(False, f'{titulo.strip("- ")}: erro ao conferir a saída do módulo ({type(e).__name__}: {e})')

    def recusa(img, msg):
        antes = estado(img)
        try:
            dv.decodificar(img)
            confere(False, msg + ' (a função aceitou)')
        except Erro:
            confere(True, msg)
        except (Exception, SystemExit) as e:          # outra exceção não é recusa pelo contrato
            confere(False, msg + f' (exceção {type(e).__name__}, não ErroDecodificacao)')
        confere(igual(antes, estado(img)), msg + ': a entrada não foi alterada')

    img, fis = imagem_sintetica(2026, 1)          # oráculo, sem a função
    confere(len(img.bandas) == 16 * 31, 'imagem mensal de janeiro com 16 × 31 = 496 bandas')

    def s4():
        T = getattr(dv, 'TABELA', {})
        confere(isinstance(T, dict) and set(T) == set(ESPERADO), 'TABELA tem exatamente as 16 bandas guardadas')
        for c, (tipo, esc, desl, units, *_r) in ESPERADO.items():
            t = T.get(c, {}) if isinstance(T, dict) else {}
            confere(t.get('tipo') == tipo and t.get('escala') == esc and t.get('desloc') == desl
                    and t.get('ausente') == AUS[tipo] and t.get('units') == units,
                    f'TABELA[{c}] = {tipo}, {esc}, {desl}, ausente {AUS[tipo]}, {units}')
        for c in NAO_GRAVADAS:
            confere(c not in T, f'{c} não está na TABELA (só na exportação / não se grava)')
        try:
            js = dv.bloco_js()
        except (Exception, SystemExit) as e:
            confere(False, f'bloco_js levantou {type(e).__name__}: {e}')
            return
        m = re.search(r'=\s*(\{.*\})\s*;?\s*$', js.strip(), re.S) if isinstance(js, str) else None
        try:
            tab_js = json.loads(m.group(1)) if m else None
        except ValueError:
            tab_js = None
        confere(tab_js is not None, 'bloco JS do painel tem um objeto JSON legível')
        confere(tab_js == {c: dict(T[c]) for c in T} if tab_js is not None else False,
                'bloco JS do painel = TABELA (gerado e testado contra ela)')
    secao('--- 4. tabela canônica única ---', s4)

    def s1():
        entrada = copia(img)
        out = chama(img, 'janeiro, 16 × 31')
        confere(set(out.bandas) == set(img.bandas), 'saída mantém os nomes <curto>_AAAAMMDD (sem _cod)')
        confere(out.props.get('decodificada') is True, 'saída marcada decodificada = true')
        pior, mascara_ok, aus_vira_dado, formula_ok = 0.0, True, False, True
        for nome, (tipo, q) in entrada.bandas.items():
            c = nome.rsplit('_', 1)[0]
            _t, esc, desl, *_r = ESPERADO[c]
            v = out.bandas[nome][1]
            mk = np.ma.getmaskarray(q)
            mascara_ok &= np.array_equal(np.ma.getmaskarray(v), mk)
            aus_vira_dado |= bool(np.any(~np.ma.getmaskarray(v) & (q.data == AUS[tipo])))
            ok = ~mk
            formula_ok &= bool(np.allclose(v.data[ok], q.data[ok] * esc + desl, rtol=0, atol=1e-9))
            pior = max(pior, float(np.max(np.abs(v.data[ok] - fis[nome].data[ok]) / (esc / 2))))
        confere(formula_ok, '(1) valor = inteiro × escala + deslocamento, em todas as bandas')
        confere(pior <= 1.0 + 1e-6, f'ida e volta até a meia escala (pior = {pior:.4f} meia escala)')
        confere(mascara_ok, '(6) máscara de cada banda mantida')
        confere(not aus_vira_dado, '(6) o valor reservado de ausente nunca vira dado')
    secao('--- 1, 2, 6, 7. imagem mensal de 31 dias: ida e volta, nomes, máscara ---', s1)

    def s6a():
        x = copia(img)
        n = 'mrros_20260101'
        t, q = x.bandas[n]
        q.data.flat[2], q.mask.flat[2] = 0, False               # inteiro 0 = −10 mm: fora do plausível, mas não se corta
        q.data.flat[3], q.mask.flat[3] = 65534, False           # máximo representável = 1.300,68 mm
        o = chama(x, 'mrros nos extremos').bandas[n][1]
        confere(abs(o.data.flat[2] + 10.0) < 1e-9 and not np.ma.getmaskarray(o).flat[2], 'mrros 0 → −10 mm, sem corte em zero')
        confere(abs(o.data.flat[3] - 1300.68) < 1e-9, 'mrros 65534 → 1.300,68 mm, sem grampo')
        x = copia(img)
        n = 'mrrob_20260101'
        t, q = x.bandas[n]
        q.data.flat[2], q.mask.flat[2] = -32767, False
        o = chama(x, 'mrrob negativo').bandas[n][1]
        confere(abs(o.data.flat[2] + 655.34) < 1e-9, 'mrrob −32767 → −655,34 mm (int16, negativo aceito)')
        for n, tipo in [('pr_20260101', 'uint16'), ('tasmax_20260101', 'int16')]:
            x = copia(img)
            t, q = x.bandas[n]
            q.data.flat[4], q.mask.flat[4] = AUS[tipo], False   # ausente reservado sem máscara na entrada
            esperado_mask = np.ma.getmaskarray(q) | (q.data == AUS[tipo])
            o = chama(x, f'{n} com ausente reservado sem máscara').bandas[n][1]   # (10) entrada conferida aqui também
            confere(bool(np.ma.getmaskarray(o).flat[4]), f'{n} ({tipo}): ausente reservado {AUS[tipo]} sem máscara sai mascarado, não vira dado')
            confere(np.array_equal(np.ma.getmaskarray(o), esperado_mask),
                    f'{n}: nenhum ausente é preenchido (máscara de saída = máscara da entrada OU valor reservado)')
    secao('--- 6. não corta, não grampeia, não preenche ---', s6a)

    def s6b():
        x = copia(img)
        for c, (tipo, esc, desl, *_r) in ESPERADO.items():
            n = f'{c}_20260102'
            t, q = x.bandas[n]
            lo, hi = LIM[tipo]
            q.data.flat[2], q.mask.flat[2] = lo, False
            q.data.flat[3], q.mask.flat[3] = hi, False
            if tipo == 'uint16':
                q.data.flat[5], q.mask.flat[5] = 0, False
        o = chama(x, 'extremos representáveis')
        for c, (tipo, esc, desl, *_r) in ESPERADO.items():
            v = o.bandas[f'{c}_20260102'][1]
            lo, hi = LIM[tipo]
            ok = (abs(v.data.flat[2] - (lo * esc + desl)) < 1e-9 and abs(v.data.flat[3] - (hi * esc + desl)) < 1e-9
                  and not np.ma.getmaskarray(v).flat[2] and not np.ma.getmaskarray(v).flat[3])
            confere(ok, f'{c}: {lo} → {lo * esc + desl:g} e {hi} → {hi * esc + desl:g}, ambos dado válido')
    secao('--- 6. extremos representáveis de todas as bandas, sem corte nem grampo ---', s6b)

    def s2():
        x = copia(img); t, q = x.bandas['tasmax_20260101']
        x.bandas['tasmax_20260101'] = ('float32', np.ma.MaskedArray(q.data.astype('float32'), q.mask))
        recusa(x, 'recusa banda float32 (só int16 ou uint16)')
        x = copia(img); x.props['decodificada'] = True
        recusa(x, 'recusa imagem já marcada decodificada = true')
        x = copia(img); x.bandas['pr_20260101_cod'] = x.bandas.pop('pr_20260101')
        recusa(x, 'recusa banda com sufixo _cod')
        x = copia(img); x.bandas['pmqs_20260101'] = x.bandas['pr_20260101']
        recusa(x, 'recusa banda de variável não gravada (pmqs)')
        x = copia(img); x.bandas['pr_2026011'] = x.bandas.pop('pr_20260101')
        recusa(x, 'recusa nome de banda fora de <curto>_AAAAMMDD')
    secao('--- 2. recusas de tipo, de estado e de nome ---', s2)

    def s35():
        for chave, valor, msg in [
            ('escala_pr', 0.01, 'escala_pr diferente da tabela'),
            ('desloc_mrros', 0.0, 'desloc_mrros diferente da tabela (−10)'),
            ('units_tasmax', 'K', 'units_tasmax diferente da tabela (degC)'),
            ('codificacao', 'int16 escalado', "codificacao = 'int16 escalado' (texto antigo do ESCALA_INTEIRO.md)"),
        ]:
            x = copia(img); x.props[chave] = valor
            recusa(x, 'erro: ' + msg)
        x = copia(img); del x.props['escala_hurs']
        recusa(x, 'erro: falta escala_hurs')
        x = copia(img); x.props['escala_tasmax_20260101'] = 0.01; del x.props['escala_tasmax']
        recusa(x, 'erro: propriedade por banda (escala_<banda>) no lugar de escala_<curto>')
        x = copia(img); t, q = x.bandas['mrrob_20260101']
        x.bandas['mrrob_20260101'] = ('uint16', q)
        recusa(x, 'erro: mrrob gravado como uint16 (a tabela diz int16)')
    secao('--- 3, 5. propriedades da imagem × tabela ---', s35)

    def s9():
        # (13) metadado por dia de nome neutro: aceito e decodificado igual à imagem sem ele.
        base = chama(copia(img), 'imagem sem metadado por dia')
        x = copia(img)
        x.props['fonte_20260101'] = 'ERA5-Land calibrado'
        x.props['nvalidos_20260115'] = 1234
        o = chama(x, 'imagem com metadados por dia neutros')
        mesmo = set(o.bandas) == set(base.bandas)
        for k in base.bandas:
            if not mesmo:
                break
            vb, vo = base.bandas[k][1], o.bandas[k][1]
            mb, mo = np.ma.getmaskarray(vb), np.ma.getmaskarray(vo)
            mesmo = np.array_equal(mb, mo) and np.array_equal(np.asarray(vb.data)[~mb], np.asarray(vo.data)[~mo])
        confere(mesmo, '(13) metadados por dia neutros (fonte_20260101, nvalidos_20260115): aceitos, saída igual à da imagem sem eles')
        # (14) escala por dia diferente da escala_<curto> correta: recusa, ou decodifica pela escala_<curto>; nunca pela do dia.
        x = copia(img)
        x.props['escala_tasmax_20260101'] = 0.02                # a correta (escala_tasmax) fica 0.01
        n = 'tasmax_20260101'
        q = x.bandas[n][1]
        antes = estado(x)
        try:
            o = dv.decodificar(x)
        except Erro:
            confere(True, '(14) escala_tasmax_20260101 ≠ escala_tasmax: recusada com ErroDecodificacao')
        except (Exception, SystemExit) as e:
            confere(False, f'(14) escala por dia: exceção {type(e).__name__}, não ErroDecodificacao ({e})')
        else:
            v = o.bandas[n][1]
            ok = ~np.ma.getmaskarray(q)
            pela_curto = bool(np.allclose(np.asarray(v.data)[ok], q.data[ok] * 0.01, rtol=0, atol=1e-9))
            confere(pela_curto, '(14) escala_tasmax_20260101 ≠ escala_tasmax: aceita e decodificada pela escala_tasmax, nunca pela do dia')
        confere(igual(antes, estado(x)), '(14) escala por dia: a entrada não foi alterada')
    secao('--- 9. metadados por dia (interface de 15/12, item 9) ---', s9)

    def s8():
        # Sem recusa só pelo id (revisão de 15/12): não está no contrato, e no EE uma imagem calculada pode ficar sem id.
        v1 = ImagemFalsa('projects/clima-492922/assets/SAB_V1/SAB_2026_01_01', {},
                         {'pr_mm': ('float32', np.ma.MaskedArray(np.zeros(FORMA, 'float32')))})
        recusa(v1, 'recusa imagem do SAB_V1 (float32, nomes antigos, sem propriedades)')
    secao('--- 8. recusa do SAB_V1 ---', s8)

    def s7a():
        fase1 = ['pr', 'tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'vpd', 'eto']
        img3, fis3 = imagem_sintetica(2026, 3, curtos=fase1)
        out3 = chama(img3, 'março, fase 1')
        confere(len(out3.bandas) == 8 * 31 and out3.props.get('decodificada') is True,
                'março de 2026, fase 1: 8 × 31 = 248 bandas decodificadas')
        pior3 = max(float(np.max(np.abs(out3.bandas[k][1].data[~np.ma.getmaskarray(f)] - f.data[~np.ma.getmaskarray(f)])
                                 / (ESPERADO[k.rsplit('_', 1)[0]][1] / 2))) for k, f in fis3.items())
        confere(pior3 <= 1.0 + 1e-6, f'fase 1: ida e volta até a meia escala (pior = {pior3:.4f})')
    secao('--- 7. imagem só com as 8 bandas da fase 1 (ESCALA §3.1) ---', s7a)

    def s7b():
        img2, _f2 = imagem_sintetica(2027, 2)
        out2 = chama(img2, 'fevereiro de 2027')
        confere(len(out2.bandas) == 16 * 28 and out2.props.get('decodificada') is True, 'fevereiro de 2027: 448 bandas decodificadas')
    secao('--- 7. outro mês (fevereiro, 28 dias) ---', s7b)

print()
print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} falha(s))"}')
sys.exit(1 if falhas else 0)
