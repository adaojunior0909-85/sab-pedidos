# [14/12/2026] SAB_V2, B9, escolha 16A (responsável, 14/12/2026): teste de gravação de 1 a 3 dias a 16 bits com escala
# no SAB_SIM, para medir o sizeBytes e a cota antes de escolher o formato (rodada única, etapa 1 da R1).
# Tarefa `d39_teste_b9` da fila (so_disparo): rodar pede "pode gravar" próprio (regra 3) e disparo (outro "pode").
# Já rodou em 14/12 (6 tentativas, NÃO PASSOU: grade 394 x 393 e máscara diferente; asset apagado, cota +0). A causa era a
# premissa de grade: a grade real do SAB_V1 é 452 x 391 (não 394 x 394). Esta 3ª versão LÊ a grade de SAB_V1/SAB_<dia 1>
# (dimensões e affineTransform) e usa essa mesma grade na exportação e nas medições. Escala, tipo e faixa vêm de
# pesquisa/resultados_d39/ESCALA_INTEIRO.md §3.1.
#
# O que faz, em ordem:
#   0. Lê a grade (dimensões e affineTransform) de SAB_V1/SAB_<dia 1>: é a grade da exportação e das medições.
#   1. Lê a cota do projeto (getAssetRootQuota) ANTES.
#   2. Apaga, se existir e for marcado deste teste, o asset de teste de uma rodada anterior que tenha sobrado.
#   3. LÊ (só leitura) de 1 a B9_DIAS dias (padrão 3) do SAB_V1, as 8 variáveis da fase 1, na grade INTEIRA lida da origem
#      (452 x 391): o sizeBytes só diz algo sobre a cota se a área for a do SAB_V2.
#   4. Monta UMA imagem com (8 x dias) bandas, nome <curto>_AAAAMMDD, cada banda arredondada (round) e só depois
#      cortada na faixa (clamp), em uint16 ou int16 com a escala do §3.1; guarda escala e unidade como propriedades.
#   5. Grava como SAB_SIM/TESTE_B9_16BITS e confere: bandas, tipos, grade gravada = grade lida da origem, sizeBytes, erro de
#      ida e volta (no máximo meia escala), pixels cortados pelo clamp (deve ser 0), máscara igual à da origem. O LOG traz a
#      soma de máscara de TODAS as bandas (origem → gravada) e os pixels válidos nas 4 bordas (diagnóstico; nunca reprova).
#   6. Lê a cota DEPOIS e APAGA o asset de teste; confere que sumiu e lê a cota de novo.
#   Só se B9_FLOAT32=1 (decisão do responsável, ainda aberta): repete 4 a 6 com as mesmas bandas em float32, como controle
#   do tamanho (SAB_SIM/TESTE_B9_FLOAT32). Sem essa variável, só o 16 bits.
# Escreve só pesquisa/resultados_d39/TESTE_B9.md. Nunca grava nem apaga fora de SAB_SIM/TESTE_B9_*; nunca no SAB_V1.
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_REPO = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ_REPO, 'pesquisa', 'escoamento'))

PROJETO = 'clima-492922'
RAIZ = f'projects/{PROJETO}/assets'
SAB_V1 = f'{RAIZ}/SAB_V1'
PREFIXO = f'{RAIZ}/SAB_SIM/TESTE_B9_'
ASSET_16 = PREFIXO + '16BITS'
ASSET_32 = PREFIXO + 'FLOAT32'
MARCA = 'd39_teste_b9'
SAIDA = os.path.join(RAIZ_REPO, 'pesquisa', 'resultados_d39', 'TESTE_B9.md')
# [14/12/2026, 3ª versão, correção de PREMISSA (regra 5: erro, cortes e demais critérios NÃO mudam)] A grade NÃO é fixa em
# 394 x 394 (premissa errada das versões anteriores): lida do asset de origem em main(), por ler_grade(). Conferido em
# 14/12 no Code Editor: SAB_V1 de 1961 a 2026 (195 imagens) tem a mesma grade, 452 x 391, pixel 0,0999985°, oeste -74,0, norte 5,3.
GRADE = None   # dict(largura, altura, transform, borda); preenchido em main()


def borda_da_grade(w, h, t):
    """[oeste, sul, leste, norte] de uma grade de w x h pixels com affine t = [escalaX, cisX, oeste, cisY, escalaY, norte]."""
    return [t[2], t[5] + h * t[4], t[2] + w * t[0], t[5]]


def grade_de_asset(ass):
    """Grade (dimensões e affineTransform) da 1ª banda de um asset lido por ee.data.getAsset. Função pura. Zero some do JSON
    do Earth Engine, por isso cisalhamento e translação ausentes valem 0; sem dimensões ou escala, recusa."""
    g = ((ass.get('bands') or [{}])[0].get('grid')) or {}
    dim, af = g.get('dimensions') or {}, g.get('affineTransform') or {}
    if not dim.get('width') or not dim.get('height') or not af.get('scaleX') or not af.get('scaleY'):
        raise ValueError(f'grade não lida do asset: {g}')
    w, h = int(dim['width']), int(dim['height'])
    t = [float(af['scaleX']), float(af.get('shearX', 0)), float(af.get('translateX', 0)),
         float(af.get('shearY', 0)), float(af['scaleY']), float(af.get('translateY', 0))]
    return {'largura': w, 'altura': h, 'transform': t, 'borda': borda_da_grade(w, h, t)}


def grades_iguais(a, b, tol=1e-9):
    return (a['largura'], a['altura']) == (b['largura'], b['altura']) and \
        all(abs(x - y) <= tol for x, y in zip(a['transform'], b['transform']))


def ler_grade(ee, dia):
    return grade_de_asset(ee.data.getAsset(f'{SAB_V1}/SAB_{dia}'))


PRIMEIRO_DIA = '2026-01-01'       # SAB_V1 de 2026 (V1.9); 1 a 3 dias seguidos a partir daqui
MAX_DIAS = 3
# nome curto do V2, banda do SAB_V1, tipo, escala, faixa válida (ESCALA_INTEIRO.md §3.1)
VARS = [('pr', 'pr_mm', 'uint16', 0.02, 0, 1310.68),
        ('tasmax', 'tmax_C', 'int16', 0.01, -327.67, 327.67),
        ('tasmin', 'tmin_C', 'int16', 0.01, -327.67, 327.67),
        ('hurs', 'RH', 'uint16', 0.01, 0, 655.34),
        ('u2', 'u2', 'uint16', 0.01, 0, 655.34),
        ('rsds', 'rs', 'uint16', 0.01, 0, 655.34),
        ('vpd', 'vpd', 'uint16', 0.001, 0, 65.534),
        ('eto', 'et_potencial', 'uint16', 0.01, 0, 655.34)]
LIMITES_INT = {'uint16': (0, 65534), 'int16': (-32767, 32767)}   # 65535 e −32768 ficam reservados para "ausente"
AUSENTE = {'uint16': 65535, 'int16': -32768}


# ---- funções puras (testadas sem Earth Engine em teste_d39_teste_b9.py) ----------------------------------------
def dias_do_teste(n, primeiro=PRIMEIRO_DIA):
    """Datas AAAA_MM_DD de n dias seguidos (1 a MAX_DIAS), no padrão de nome das imagens do SAB_V1."""
    import datetime
    if not 1 <= n <= MAX_DIAS:
        raise ValueError(f'o teste usa de 1 a {MAX_DIAS} dias, recebi {n}')
    d0 = datetime.date.fromisoformat(primeiro)
    return [(d0 + datetime.timedelta(days=i)).strftime('%Y_%m_%d') for i in range(n)]


def nome_banda(curto, dia):
    return f'{curto}_{dia.replace("_", "")}'


def codificar(valor, escala, tipo):
    """Inteiro gravado e se foi cortado: round primeiro, clamp depois (ESCALA_INTEIRO.md §1, passo 2). Valor ausente (None
    ou nan) não vira número: fica ausente (máscara)."""
    import math
    if valor is None or (isinstance(valor, float) and math.isnan(valor)):
        return None, False
    lo, hi = LIMITES_INT[tipo]
    q = math.floor(valor / escala + 0.5)         # arredonda a meio para cima, como o round() do Earth Engine
    cortado = q < lo or q > hi
    return max(lo, min(hi, q)), cortado


def decodificar(q, escala, desloc=0.0):
    return None if q is None else q * escala + desloc


def tolerancia(escala):
    """Erro máximo de ida e volta: meia escala, com 1% de folga e 1e-9 para a conta em ponto flutuante."""
    return escala / 2 * 1.01 + 1e-9


def guarda(asset_id):
    """Só grava ou apaga em SAB_SIM/TESTE_B9_*; qualquer outro destino é recusado."""
    if not asset_id.startswith(PREFIXO) or 'SAB_V1' in asset_id or '/' in asset_id[len(PREFIXO):]:
        raise RuntimeError(f'destino recusado: {asset_id}')
    return asset_id


def veredito(c, n_esperado, nomes_esperados, escalas, inteiro):
    """(ok, motivos). c: bandas, nomes, tipos_por_banda, erro_por_var, cortados, mascara_igual."""
    motivos = []
    if c['n_bandas'] != n_esperado:
        motivos.append(f'bandas {c["n_bandas"]} de {n_esperado}')
    if c['nomes'] != nomes_esperados:
        motivos.append('nomes ou ordem diferentes')
    go, gg = c.get('grade_origem'), c.get('grade_gravada')
    if not go or not gg:
        motivos.append('grade da origem ou da gravada não lida')
    elif not grades_iguais(go, gg):
        motivos.append(f'grade gravada {gg["largura"]} x {gg["altura"]} {gg["transform"]} diferente da lida da origem '
                       f'{go["largura"]} x {go["altura"]} {go["transform"]}')
    if inteiro:
        # o Earth Engine devolve 'INT' em maiúsculas; uint16 tem máximo 65535, int16 tem máximo 32767
        for n, (tipo, lo, hi) in c['tipos_por_banda'].items():
            esperado = next(v[2] for v in VARS if n.startswith(v[0] + '_'))
            if str(tipo).upper() != 'INT' or (esperado == 'uint16') != (hi > 32767):
                motivos.append(f'tipo da banda {n}: {tipo} [{lo}, {hi}]')
                break
    for curto, esc in escalas.items():
        e = c['erro_por_var'].get(curto)
        lim = tolerancia(esc) if inteiro else 1e-6
        if e is None or e > lim:
            motivos.append(f'erro de {curto}: {e} acima de {lim:.6f}')
    if inteiro and c['cortados'] != 0:
        motivos.append(f'{c["cortados"]} pixels cortados pelo clamp (deve ser 0)')
    if not c['mascara_igual']:
        motivos.append('máscara diferente da origem')
    return (not motivos), motivos


# ---- Earth Engine (só aqui há leitura e gravação; nada disto roda nos testes sintéticos) -----------------------
def existe(ee, asset_id):
    try:
        return ee.data.getAsset(asset_id)
    except ee.EEException as e:   # só "não existe" vira None; outro erro sobe e a tarefa falha
        if 'not found' in str(e).lower() or 'does not exist' in str(e).lower():
            return None
        raise


def apagar(ee, asset_id):
    a = existe(ee, guarda(asset_id))
    if a is None:
        return 'não existia'
    if (a.get('properties') or {}).get('teste') != MARCA:
        raise RuntimeError(f'{asset_id} existe e não é deste teste: não apago')
    ee.data.deleteAsset(asset_id)
    time.sleep(5)
    return 'apagado e conferido' if existe(ee, asset_id) is None else 'FALHOU: ainda existe'


def cota(ee):
    """(número de assets, bytes) lidos agora, ou (None, None)."""
    try:
        r = ee.data.getAssetRootQuota(RAIZ)
        return int(r['asset_count']['usage']), int(r['asset_size']['usage'])
    except Exception:  # noqa: BLE001
        return None, None


def montar(ee, dias, inteiro):
    """Devolve (imagem original em float, imagem a gravar, nomes, bandas cortadas). Sem unmask: a máscara da origem é mantida
    e a região de exportação e de medição é a grade lida da própria origem."""
    orig, cod, nomes, cortes = [], [], [], []
    for dia in dias:
        img = ee.Image(f'{SAB_V1}/SAB_{dia}')
        for curto, banda, tipo, esc, lo, hi in VARS:
            nome = nome_banda(curto, dia)
            x = img.select(banda).toFloat()
            orig.append(x.rename(nome))
            if inteiro:
                qlo, qhi = LIMITES_INT[tipo]
                r = x.divide(esc).add(0.5).floor()                      # round, depois clamp
                cortes.append(r.lt(qlo).Or(r.gt(qhi)).rename(nome))
                q = r.max(qlo).min(qhi)
                q = q.toUint16() if tipo == 'uint16' else q.toInt16()
            else:
                q = x
            cod.append(q.rename(nome))
            nomes.append(nome)
    props = {}
    for curto, banda, tipo, esc, lo, hi in VARS:
        props[f'escala_{curto}'] = esc if inteiro else 1.0
        props[f'desloc_{curto}'] = 0
    props['codificacao'] = 'int16/uint16 escalado' if inteiro else 'float32'
    props['teste'] = MARCA
    props['apagar_ao_final'] = 'sim'
    return ee.Image.cat(orig), ee.Image.cat(cod).set(props), nomes, (ee.Image.cat(cortes) if cortes else None)


def regiao_exportacao(borda, transform):
    """[oeste, sul, leste, norte] da REGIÃO da exportação: 0,25 pixel para dentro de cada borda da grade lida (como no 0cb43d8).
    Com a região exatamente sobre a borda, o Earth Engine gravou uma coluna a mais a leste (453 x 391, 14/12). O recuo de 1/4 de
    pixel dá 452 x 391 tanto pela regra "toca o pixel" quanto pela "centro dentro". Só a exportação usa; medições na borda exata."""
    tx, ty = abs(transform[0]) / 4, abs(transform[4]) / 4
    return [borda[0] + tx, borda[1] + ty, borda[2] - tx, borda[3] - ty]


def exportar(ee, img, destino, variante):
    regiao = ee.Geometry.Rectangle(regiao_exportacao(GRADE['borda'], GRADE['transform']), 'EPSG:4326', False)
    t = ee.batch.Export.image.toAsset(image=img, description=f'TESTE_B9_{variante}', assetId=guarda(destino),
                                      region=regiao, crs='EPSG:4326', crsTransform=GRADE['transform'], maxPixels=1e9,
                                      pyramidingPolicy={'.default': 'mean'})
    t.start()
    inicio = time.time()
    try:
        while time.time() - inicio < 40 * 60:
            s = t.status()
            if s.get('state') in ('COMPLETED', 'FAILED', 'CANCELLED'):
                return s
            time.sleep(20)
        motivo = 'TEMPO ESGOTADO (40 min)'
    except Exception as e:  # noqa: BLE001
        motivo = f'ERRO ao acompanhar: {e}'
    try:
        t.cancel()
    except Exception:  # noqa: BLE001
        pass
    fim = time.time()
    while time.time() - fim < 10 * 60:
        try:
            st = t.status().get('state')
        except Exception:  # noqa: BLE001
            st = None
        if st in ('COMPLETED', 'FAILED', 'CANCELLED'):
            return {'state': f'{motivo}; cancelada, estado final {st}', 'final': True}
        time.sleep(20)
    return {'state': f'{motivo}; cancelada sem estado final em 10 min', 'final': False}


def linhas_borda(grade=None):
    """Quatro faixas de 1 pixel, uma em cada borda da grade (oeste, leste, norte, sul): [oeste, sul, leste, norte]."""
    g = grade or GRADE
    w, s_, e, n = g['borda']
    tx, ty = abs(g['transform'][0]), abs(g['transform'][4])
    return {'oeste': [w, s_, w + tx, n], 'leste': [e - tx, s_, e, n], 'norte': [w, n - ty, e, n], 'sul': [w, s_, e, s_ + ty]}


def diagnostico(ee, destino, a, orig, gravada, nomes, kw):
    """Só para o LOG (nunca reprova): grade da origem e do asset gravado e pixels válidos nas 4 bordas, origem × gravada.
    Qualquer erro vira texto; o diagnóstico não derruba o teste."""
    d = {}
    try:
        for rot, g in (('origem', GRADE), ('gravada', grade_de_asset(a))):
            d[f'grade_{rot}'] = ({'width': g['largura'], 'height': g['altura']}, g['transform'])
    except Exception as e:  # noqa: BLE001
        d['erro_grade'] = f'{type(e).__name__}: {e}'
    try:
        banda = nomes[0]
        d['bordas'] = {}
        for lado, ret in linhas_borda().items():
            k2 = dict(kw, geometry=ee.Geometry.Rectangle(ret, 'EPSG:4326', False))
            o = orig.select([banda]).mask().reduceRegion(ee.Reducer.sum(), **k2).getInfo().get(banda)
            g_ = gravada.select([banda]).mask().reduceRegion(ee.Reducer.sum(), **k2).getInfo().get(banda)
            d['bordas'][lado] = (o, g_)
    except Exception as e:  # noqa: BLE001
        d['erro_bordas'] = f'{type(e).__name__}: {e}'
    return d


def texto_diagnostico(c):
    """Linhas do LOG com o diagnóstico (função pura, testada sem Earth Engine)."""
    d = c.get('diag') or {}
    L = []
    for rot in ('origem', 'gravada'):
        if f'grade_{rot}' in d:
            dim, af = d[f'grade_{rot}']
            L.append(f'- Grade da {rot}: dimensões {dim}; affineTransform {af}')
    if 'erro_grade' in d:
        L.append(f'- Grade: não lida ({d["erro_grade"]})')
    dm = c.get('dif_mascara') or {}
    L.append(f'- Máscara: {len(dm)} banda(s) com soma de pixels válidos diferente pela parte inteira (origem → gravada)' +
             (': ' + ', '.join(f'{n} {o:g} → {g:g} ({g - o:+g})' for n, (o, g) in sorted(dm.items())) if dm else ''))
    sm = c.get('soma_mascara') or {}
    if sm:
        L.append('- Soma de máscara de todas as bandas (origem → gravada, diferença): ' +
                 '; '.join(f'{n} {o:g} → {g:g} ({g - o:+g})' for n, (o, g) in sorted(sm.items())))
    for lado, (o, g) in (d.get('bordas') or {}).items():
        L.append(f'- Pixels válidos na borda {lado} (1ª banda): origem {o if o is None else format(o, "g")} → gravada '
                 f'{g if g is None else format(g, "g")}')
    if 'erro_bordas' in d:
        L.append(f'- Bordas: não lidas ({d["erro_bordas"]})')
    return L


def conferir(ee, destino, orig, cortes, nomes, inteiro):
    a = ee.data.getAsset(destino)
    bandas = a.get('bands') or []
    tipos = {}
    for b in bandas:
        dt = b.get('dataType') or {}
        r = dt.get('range') or {}
        tipos[b.get('id')] = (dt.get('precision', '?'), r.get('min', 0), r.get('max', 0))
    gravada = ee.Image(destino)
    esc = {nome_banda(c, d): (e if inteiro else 1.0) for d in DIAS_USADOS for c, _, _, e, _, _ in VARS}
    escalas = ee.Image.constant([esc[n] for n in nomes]).rename(nomes)
    erro = gravada.select(nomes).toFloat().multiply(escalas).subtract(orig.select(nomes)).abs()
    regiao = ee.Geometry.Rectangle(GRADE['borda'], 'EPSG:4326', False)
    kw = dict(geometry=regiao, crs='EPSG:4326', crsTransform=GRADE['transform'], maxPixels=1e9)
    mx = erro.reduceRegion(ee.Reducer.max(), **kw).getInfo()
    por_var = {}
    for n, v in mx.items():
        c = n.split('_')[0]
        if v is not None:
            por_var[c] = max(por_var.get(c, 0.0), v)
    n_cortados = 0
    if cortes is not None:
        s = cortes.reduceRegion(ee.Reducer.sum(), **kw).getInfo()
        n_cortados = int(sum(v or 0 for v in s.values()))
    # máscara: pixels válidos da origem e da gravada, banda a banda (soma de máscaras)
    v0 = orig.select(nomes).mask().reduceRegion(ee.Reducer.sum(), **kw).getInfo()
    v1 = gravada.select(nomes).mask().reduceRegion(ee.Reducer.sum(), **kw).getInfo()
    mascara_igual = all(int(v0.get(n) or 0) == int(v1.get(n) or 0) for n in nomes)   # int(), como no commit 0cb43d8 (regra 5)
    n_validos = sum(int(v or 0) for v in v0.values())
    soma_mascara = {n: (v0.get(n) or 0, v1.get(n) or 0) for n in nomes}
    dif_mascara = {n: v for n, v in soma_mascara.items() if int(v[0]) != int(v[1])}   # mesmo critério (int) de mascara_igual
    try:
        grade_gravada = grade_de_asset(a)
    except ValueError:
        grade_gravada = None
    diag = diagnostico(ee, destino, a, orig, gravada, nomes, kw)
    return dict(n_bandas=len(bandas), nomes=[b.get('id') for b in bandas], tipos_por_banda=tipos,
                size=int(a.get('sizeBytes', 0) or 0), erro_por_var=por_var, cortados=n_cortados,
                mascara_igual=mascara_igual, n_validos=n_validos, dif_mascara=dif_mascara, soma_mascara=soma_mascara,
                diag=diag, grade_origem=GRADE, grade_gravada=grade_gravada,
                px=(grade_gravada['largura'], grade_gravada['altura']) if grade_gravada else (0, 0))


def n_br(n):
    return f'{n:,}'.replace(',', '.')


def dec_br(x, casas):
    """Decimal brasileiro com milhar em ponto: 117,050 e 1.234,500 (sem trocar um separador pelo outro)."""
    t = f'{x:,.{casas}f}'
    return t.replace(',', '\0').replace('.', ',').replace('\0', '.')


def txt_cota(a, b):
    ta = f'{n_br(a)} assets' if a is not None else 'assets indisponíveis'
    tb = f'{dec_br(b / 1e9, 3)} GB' if b is not None else 'bytes indisponíveis'
    return f'{ta}; {tb}'


def main():
    global DIAS_USADOS, GRADE
    import ee
    import escoamento_camels  # noqa: F401  (inicializa o Earth Engine no projeto do SAB)
    n_dias = int(os.environ.get('B9_DIAS', '3'))
    com_float = os.environ.get('B9_FLOAT32', '0') == '1'
    DIAS_USADOS = dias_do_teste(n_dias)
    md = ['# Teste B9 (escolha 16A): 16 bits com escala no SAB_SIM', '',
          f'Rodado em {time.strftime("%d/%m/%Y %H:%M UTC", time.gmtime())}. {n_dias} dia(s) do SAB_V1 ({DIAS_USADOS[0]} a '
          f'{DIAS_USADOS[-1]}), 8 variáveis, grade inteira lida da origem (exportação e medições nela), numa imagem de {8 * n_dias} bandas. '
          f'Leitura do SAB_V1 só leitura; grava só `SAB_SIM/TESTE_B9_*`, apagado no fim. Float32 de controle: '
          f'{"sim" if com_float else "não"}.', '']
    sobrou = erro = False
    escalas = {v[0]: v[3] for v in VARS}
    a0, b0 = cota(ee)
    md += ['## Cota', '', f'- antes: {txt_cota(a0, b0)}']
    tamanhos = {}
    try:
        GRADE = ler_grade(ee, DIAS_USADOS[0])   # sem a grade da origem nada é exportado
        md.append(f'- grade lida de `SAB_V1/SAB_{DIAS_USADOS[0]}`: {GRADE["largura"]} x {GRADE["altura"]} pixels; '
                  f'affineTransform {GRADE["transform"]}; borda [oeste, sul, leste, norte] {GRADE["borda"]}')
        for destino in (ASSET_16, ASSET_32):
            md.append(f'- limpeza prévia de `{destino.split("/")[-1]}`: {apagar(ee, destino)}')
        variantes = [('16BITS', True, ASSET_16)] + ([('FLOAT32', False, ASSET_32)] if com_float else [])
        for variante, inteiro, destino in variantes:
            s = {}
            md += ['', f'## Variante {variante}', '']
            try:
                orig, img, nomes, cortes = montar(ee, DIAS_USADOS, inteiro)
                s = exportar(ee, img, destino, variante)
                md.append(f'- Exportação: {s.get("state")} {s.get("error_message", "")}'.rstrip())
                if s.get('state') != 'COMPLETED':
                    erro = True
                if s.get('final') is False:
                    sobrou = True
                    md.append(f'- A exportação pode ainda gravar o asset: conferir e apagar {destino} antes de rodar de novo.')
                if s.get('state') == 'COMPLETED':
                    c = conferir(ee, destino, orig, cortes, nomes, inteiro)
                    ok, motivos = veredito(c, len(nomes), nomes, escalas, inteiro)
                    tamanhos[variante] = c['size']
                    am, bm = cota(ee)            # com o asset de teste presente (a cota pode demorar a refletir)
                    md.append(f'- cota com o asset presente ({variante}): {txt_cota(am, bm)}')
                    if not ok:
                        erro = True
                    cru = c['px'][0] * c['px'][1] * len(nomes) * (2 if inteiro else 4)
                    md += [f'- Bandas gravadas: {c["n_bandas"]} de {len(nomes)}; grade {c["px"][0]} x {c["px"][1]}',
                           f'- sizeBytes: {n_br(c["size"])} bytes = {dec_br(c["size"] / 1e9, 4)} GB '
                           f'(cru: {n_br(cru)} bytes; razão {dec_br(c["size"] / cru, 3)})',
                           f'- Pixels válidos (soma das bandas): {n_br(c["n_validos"])}; sizeBytes por pixel válido: '
                           f'{dec_br(c["size"] / max(c["n_validos"], 1), 3)} bytes',
                           '- Maior erro de ida e volta por variável: ' +
                           ', '.join(f'{k} {v:.6f}' for k, v in sorted(c['erro_por_var'].items())),
                           f'- Pixels cortados pelo clamp: {c["cortados"]}; máscara igual à da origem: {"sim" if c["mascara_igual"] else "NÃO"}',
                           *texto_diagnostico(c),
                           f'- Veredito: {"PASSOU" if ok else "NÃO PASSOU: " + "; ".join(motivos)}']
            except Exception as e:  # noqa: BLE001
                erro = True
                md.append(f'- ERRO: {type(e).__name__}: {e}')
            finally:
                try:
                    situ = apagar(ee, destino)
                except Exception as e:  # noqa: BLE001
                    situ = f'FALHOU ao apagar: {e}'
                md.append(f'- Asset de teste: {situ}.')
                if situ.startswith('FALHOU'):
                    sobrou = True
            if s.get('final') is False:
                break
        if len(tamanhos) == 2:
            md += ['', f'- Razão 16 bits ÷ float32 (sizeBytes): {dec_br(tamanhos["16BITS"] / max(tamanhos["FLOAT32"], 1), 3)}']
    except Exception as e:  # noqa: BLE001
        erro = True
        md.append(f'- ERRO geral: {type(e).__name__}: {e}')
    finally:
        a1, b1 = cota(ee)
        md += ['', '## Cota depois de apagar (a cota do Earth Engine pode demorar a refletir o apagar)', '',
               f'- depois: {txt_cota(a1, b1)}']
        if None not in (a0, a1, b0, b1):
            d = (b1 - b0) / 1e9
            md.append(f'- diferença (depois − antes): {a1 - a0:+d} assets e {"+" if d >= 0 else "−"}{dec_br(abs(d), 3)} GB')
        os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
        open(SAIDA, 'w', encoding='utf-8').write('\n'.join(md) + '\n')
        print('\n'.join(md))
    if sobrou or erro:               # a fila marca falha; um novo disparo começa apagando o asset de teste
        sys.exit(1)


DIAS_USADOS = []

if __name__ == '__main__':
    main()
