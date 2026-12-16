# [16/12/2026] SAB_V2: teste de 496 bandas numa imagem da GRADE INTEIRA (16 variáveis x 31 dias), no SAB_SIM, apagado no fim.
# Pedido do responsável (16/12/2026, ~08h26 de Brasília): "Pode escrever o script do teste de 496 bandas na grade inteira
# (asset de teste no SAB_SIM, apagado no fim), adaptando o d39_teste_bandas.py, com revisão do decisor-sab antes do commit
# no validacoes-2; sem disparar a fila." Ponto em aberto no registro/SAB_V2_DECISOES.md (decisão de 16/12 ~05h06, linha
# "Ficam em aberto, cada um com 'pode' próprio: o teste de 496 bandas na grade inteira no SAB_SIM").
# Tarefa `d39_teste_bandas_496` da fila (so_disparo). Rodar pede "pode gravar" próprio (regra 3: grava um asset de teste no
# SAB_SIM) e o "pode" do disparo (regra 7). Este arquivo só foi escrito; nada roda sem esses dois "pode".
#
# De onde vem cada parte:
#   - d39_teste_bandas.py (12/12, 248 bandas numa área de 1° x 1°): o fluxo de variantes, a marca do teste, o apagar no fim.
#   - d39_teste_b9.py (14/12, 3ª versão, PASSOU): a grade LIDA do SAB_V1 (452 x 391), a região de exportação recuada 1/4 de
#     pixel, round e depois clamp, 65535 e -32768 reservados para "ausente", máscara igual à da origem, cota antes e depois.
#     As funções puras de grade e de texto são importadas de lá, sem cópia.
#   - pesquisa/sab_v2/decodificacao_v2.py (15/12): a TABELA canônica das 16 bandas (tipo, escala, deslocamento). O teste
#     codifica com q = round((x - desloc) / escala) e confere com q * escala + desloc, a mesma conta da decodificação.
#   - Plano B (decisão de 16/12 ~05h35, item 4 da auditoria): se 496 não couberem, duas imagens por mês de até 248 bandas, as
#     8 variáveis da grade numa e as 8 do ERA5-Land calibrado na outra.
#
# O que faz, em ordem:
#   0. Lê a grade (dimensões e affineTransform) de SAB_V1/SAB_2026_01_01 e a cota do projeto ANTES.
#   1. Apaga, se existir e tiver a marca deste teste, um asset de teste que tenha sobrado de rodada anterior.
#   2. LÊ (só leitura) janeiro de 2026 do SAB_V1 (31 dias, as 16 bandas guardadas), na grade inteira lida da origem.
#   3. Variante A: UMA imagem com 496 bandas (16 x 31), nome <curto>_AAAAMMDD, inteiro de 16 bits com a escala da TABELA.
#      Grava como SAB_SIM/TESTE_496_A e confere: número, nomes e ordem das bandas, tipo de cada banda, grade gravada = grade
#      lida, erro de ida e volta (no máximo meia escala, com 1% de folga), pixels cortados pelo clamp (0), máscara igual à da
#      origem, sizeBytes e cota com o asset presente. Apaga e confere que sumiu.
#   4. Classifica a A (revisão do decisor-sab de 16/12): COUBE (gravou as 496 e passou em tudo); NÃO COUBE (exportação FAILED
#      ou menos de 496 bandas gravadas); COUBE, MAS REPROVOU em outro critério (496 gravadas, mas erro, corte, tipo, grade ou
#      máscara fora); INCONCLUSIVO (tempo esgotado, cancelada, erro de leitura ou de conferência). Só NÃO COUBE prova que 496
#      bandas não cabem (decisão de 16/12 ~05h35: "se 496 bandas não couberem").
#   5. Só se a A for NÃO COUBE: variantes B1 e B2, o plano B (248 bandas cada): B1 com as 8 variáveis da grade e B2 com as 8
#      do ERA5-Land calibrado, em SAB_SIM/TESTE_496_B1 e _B2, com as mesmas conferências; cada uma apagada no fim.
#   6. Lê a cota DEPOIS de apagar.
# Escreve só pesquisa/resultados_d39/TESTE_BANDAS_496.md. Nunca grava nem apaga fora de SAB_SIM/TESTE_496_*; nunca no SAB_V1
# nem no SAB_V2. Saída 0 quando o teste chegou a uma conclusão (qualquer classe menos INCONCLUSIVO, sem asset sobrando):
# o resultado é determinístico e a fila repetiria até 3 vezes uma tarefa que sai com 1. Saída 1 (a fila marca falha) só
# com INCONCLUSIVO, erro, dia ou banda faltando no SAB_V1, ou asset de teste que sobrou.
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_REPO = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(RAIZ_REPO, 'pesquisa', 'escoamento'))

from d39_teste_b9 import (grade_de_asset, grades_iguais, regiao_exportacao, n_br, dec_br,  # noqa: E402
                          LIMITES_INT)
from decodificacao_v2 import TABELA  # noqa: E402

PROJETO = 'clima-492922'
RAIZ = f'projects/{PROJETO}/assets'
SAB_V1 = f'{RAIZ}/SAB_V1'
PREFIXO = f'{RAIZ}/SAB_SIM/TESTE_496_'
MARCA = 'd39_teste_bandas_496'
SAIDA = os.path.join(RAIZ_REPO, 'pesquisa', 'resultados_d39', 'TESTE_BANDAS_496.md')
ANO, MES, N_DIAS = 2026, 1, 31             # janeiro de 2026: o mês de 31 dias mais recente já fechado no SAB_V1

# Nome curto do SAB_V2 (registro/PADRAO_NOMES_SAB_V2.md) -> banda do SAB_V1 (ORDEM_BANDAS do motor V1.7d, sab-motor).
# A ordem das 16 é a da TABELA da decodificação. GRADE = as 8 da grade (BR-DWGD ou D39); ERA5 = as 8 do ERA5-Land calibrado.
BANDA_V1 = {'pr': 'pr_mm', 'mrros': 'runoff_sup_mm', 'mrrob': 'runoff_sub_mm', 'tasmax': 'tmax_C', 'tasmin': 'tmin_C',
            'tsl': 'tsolo_C', 'ts': 'tfolha_C', 'hurs': 'RH', 'u2': 'u2', 'rsds': 'rs', 'vpd': 'vpd',
            'eto': 'et_potencial', 'evspsbl': 'et_real', 'tran': 'transpiracao_mm',
            'sm05': 'soil_moisture_0_5cm_m3_m3', 'sm100': 'soil_moisture_0_100cm_m3_m3'}
GRUPO_GRADE = ['pr', 'tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'vpd', 'eto']
GRUPO_ERA5 = ['mrros', 'mrrob', 'tsl', 'ts', 'evspsbl', 'tran', 'sm05', 'sm100']
TODAS = list(TABELA)
VARIANTES = {'A': TODAS, 'B1': GRUPO_GRADE, 'B2': GRUPO_ERA5}
GRADE = None   # dict(largura, altura, transform, borda); preenchido em main()


# ---- funções puras (testadas sem Earth Engine em teste_d39_teste_bandas_496.py) --------------------------------
def dias_do_mes(ano=ANO, mes=MES, n=N_DIAS):
    """Datas AAAA_MM_DD dos n dias do mês, no padrão das imagens do SAB_V1."""
    return [f'{ano:04d}_{mes:02d}_{d:02d}' for d in range(1, n + 1)]


def nome_banda(curto, dia):
    return f'{curto}_{dia.replace("_", "")}'


def nomes_da_variante(curtos, dias):
    """Ordem das bandas na imagem: dia a dia e, em cada dia, as variáveis na ordem da TABELA."""
    return [nome_banda(c, d) for d in dias for c in curtos]


def codificar(valor, curto):
    """Inteiro gravado e se foi cortado: q = round((x - desloc) / escala), arredondando a meio para cima como o Earth
    Engine, e só depois o clamp nos limites sem os valores reservados para ausente. Ausente (None ou nan) fica ausente."""
    import math
    if valor is None or (isinstance(valor, float) and math.isnan(valor)):
        return None, False
    t = TABELA[curto]
    lo, hi = LIMITES_INT[t['tipo']]
    q = math.floor((valor - t['desloc']) / t['escala'] + 0.5)
    cortado = q < lo or q > hi
    return max(lo, min(hi, q)), cortado


def decodificar(q, curto):
    t = TABELA[curto]
    return None if q is None else q * t['escala'] + t['desloc']


def tolerancia(curto):
    """Erro máximo de ida e volta: meia escala, com 1% de folga e 1e-9 para a conta em ponto flutuante (como no B9)."""
    return TABELA[curto]['escala'] / 2 * 1.01 + 1e-9


def guarda(asset_id):
    """Só grava ou apaga em SAB_SIM/TESTE_496_<variante>; qualquer outro destino é recusado."""
    resto = asset_id[len(PREFIXO):] if asset_id.startswith(PREFIXO) else None
    if resto not in VARIANTES or 'SAB_V1' in asset_id or 'SAB_V2' in asset_id:
        raise RuntimeError(f'destino recusado: {asset_id}')
    return asset_id


def tipo_ok(curto, precisao, hi):
    """O Earth Engine devolve 'INT' em maiúsculas; uint16 tem máximo 65535 e int16 tem máximo 32767."""
    return str(precisao).upper() == 'INT' and ((TABELA[curto]['tipo'] == 'uint16') == (hi > 32767))


def veredito(c, nomes_esperados, curtos):
    """(ok, motivos). c: n_bandas, nomes, tipos_por_banda, erro_por_var, cortados, mascara_igual, grades."""
    motivos = []
    if c['n_bandas'] != len(nomes_esperados):
        motivos.append(f'bandas {c["n_bandas"]} de {len(nomes_esperados)}')
    if c['nomes'] != nomes_esperados:
        motivos.append('nomes ou ordem diferentes')
    go, gg = c.get('grade_origem'), c.get('grade_gravada')
    if not go or not gg:
        motivos.append('grade da origem ou da gravada não lida')
    elif not grades_iguais(go, gg):
        motivos.append(f'grade gravada {gg["largura"]} x {gg["altura"]} diferente da lida da origem '
                       f'{go["largura"]} x {go["altura"]}')
    for n, (prec, lo, hi) in c['tipos_por_banda'].items():
        if not tipo_ok(n.rsplit('_', 1)[0], prec, hi):
            motivos.append(f'tipo da banda {n}: {prec} [{lo}, {hi}]')
            break
    for curto in curtos:
        e = c['erro_por_var'].get(curto)
        if e is None or e > tolerancia(curto):
            motivos.append(f'erro de {curto}: {e} acima de {tolerancia(curto):.6f}')
    if c['cortados'] != 0:
        motivos.append(f'{c["cortados"]} pixels cortados pelo clamp (deve ser 0)')
    if not c['mascara_igual']:
        motivos.append('máscara diferente da origem')
    return (not motivos), motivos


COUBE, NAO_COUBE, REPROVOU, INCONCLUSIVO = 'COUBE', 'NÃO COUBE', 'COUBE, MAS REPROVOU', 'INCONCLUSIVO'


def classificar(estado, n_gravadas, n_esperado, ok, erro):
    """Classe de uma variante (revisão do decisor-sab de 16/12). estado: o 'state' da exportação (texto exato do Earth
    Engine); n_gravadas: bandas no asset gravado (None se não lido); ok: veredito de todas as conferências; erro: exceção."""
    if erro:
        return INCONCLUSIVO
    if estado == 'FAILED':
        return NAO_COUBE
    if estado != 'COMPLETED' or n_gravadas is None:
        return INCONCLUSIVO          # tempo esgotado, cancelada ou asset não lido: não prova nada
    if n_gravadas < n_esperado:
        return NAO_COUBE
    return COUBE if ok else REPROVOU


def precisa_plano_b(resultado_a):
    """O plano B (B1 e B2) só roda se a A for NÃO COUBE e não sobrou asset da A."""
    return resultado_a.get('classe') == NAO_COUBE and not resultado_a.get('sobrou')


def codigo_saida(resultados, erro_geral=False):
    """0 quando o teste chegou a uma conclusão; 1 com erro geral, asset que sobrou ou variante INCONCLUSIVA."""
    if erro_geral or not resultados or any(r.get('sobrou') for r in resultados.values()):
        return 1
    return 1 if any(r.get('classe') == INCONCLUSIVO for r in resultados.values()) else 0


def faltas_na_origem(bandas_por_dia, dias):
    """Dias sem imagem no SAB_V1 ou sem alguma das 16 bandas. bandas_por_dia: dia -> lista de bandas (None se não existe)."""
    faltas = []
    for d in dias:
        b = bandas_por_dia.get(d)
        if b is None:
            faltas.append(f'SAB_{d}: não existe')
            continue
        sem = [BANDA_V1[c] for c in TODAS if BANDA_V1[c] not in b]
        if sem:
            faltas.append(f'SAB_{d}: sem {", ".join(sem)}')
    return faltas


def resumo(resultados):
    """Linha do resultado final, pela classe da A (e do B1 e B2 quando rodaram)."""
    a = resultados['A']['classe']
    if a == COUBE:
        return 'COUBE: 496 bandas numa imagem da grade inteira, gravadas e lidas de volta dentro de todos os limites.'
    if a == REPROVOU:
        return ('COUBE, MAS REPROVOU: as 496 bandas foram gravadas, mas alguma conferência ficou fora (ver acima). Não prova que '
                'não cabem e não aciona o plano B; a causa precisa ser vista antes de gravar.')
    if a == INCONCLUSIVO:
        return 'INCONCLUSIVO: a A não chegou a um resultado (tempo, cancelamento ou erro). Não decide nada; rodar de novo.'
    if resultados['A'].get('sobrou'):
        return 'NÃO COUBE em uma imagem, mas o asset da A pode ter sobrado: o plano B não rodou; conferir e rodar de novo.'
    b = [resultados.get(v, {}).get('classe') or 'não rodou' for v in ('B1', 'B2')]
    if b == [COUBE, COUBE]:
        return 'NÃO COUBE em uma imagem; o plano B (duas imagens de 248 bandas) passou nas duas metades.'
    return f'NÃO COUBE em uma imagem; o plano B não passou nas duas metades (B1: {b[0]}; B2: {b[1]}).'


# ---- Earth Engine (só aqui há leitura e gravação; nada disto roda no teste sintético) ---------------------------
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
    try:
        r = ee.data.getAssetRootQuota(RAIZ)
        return int(r['asset_count']['usage']), int(r['asset_size']['usage'])
    except Exception:  # noqa: BLE001
        return None, None


def txt_cota(a, b):
    ta = f'{n_br(a)} assets' if a is not None else 'assets indisponíveis'
    tb = f'{dec_br(b / 1e9, 3)} GB' if b is not None else 'bytes indisponíveis'
    return f'{ta}; {tb}'


def montar(ee, curtos, dias):
    """(original em float, imagem a gravar, nomes, bandas de corte). Sem unmask: a máscara da origem é mantida.
    [16/12 ~11h34, "pode corrigir" do responsável] A 1ª rodada (09h26) parou em RecursionError: as 496 bandas eram
    montadas uma a uma, cada uma com a sua cadeia de contas, e juntadas por ee.Image.cat (um addBands dentro do outro),
    o que deixava a descrição da imagem funda demais. Agora cada dia é feito com as suas bandas de uma vez (escala,
    deslocamento e limites como imagens de constantes, uma por banda) e os 31 dias são juntados numa só operação
    (ImageCollection.toBands), na mesma ordem de nomes (dia a dia e, em cada dia, a ordem de `curtos`)."""
    tabs = [TABELA[c] for c in curtos]
    esc = ee.Image.constant([t['escala'] for t in tabs]).rename(curtos)
    des = ee.Image.constant([t['desloc'] for t in tabs]).rename(curtos)
    qlo = ee.Image.constant([LIMITES_INT[t['tipo']][0] for t in tabs]).rename(curtos)
    qhi = ee.Image.constant([LIMITES_INT[t['tipo']][1] for t in tabs]).rename(curtos)
    u16 = [c for c in curtos if TABELA[c]['tipo'] == 'uint16']
    i16 = [c for c in curtos if TABELA[c]['tipo'] != 'uint16']
    orig, cod, cortes = [], [], []
    for dia in dias:
        x = ee.Image(f'{SAB_V1}/SAB_{dia}').select([BANDA_V1[c] for c in curtos], curtos).toFloat()
        r = x.subtract(des).divide(esc).add(0.5).floor()                    # round, depois clamp
        q = r.max(qlo).min(qhi)
        partes = ([q.select(u16).toUint16()] if u16 else []) + ([q.select(i16).toInt16()] if i16 else [])
        orig.append(x)
        cod.append(ee.Image.cat(partes).select(curtos))
        cortes.append(r.lt(qlo).Or(r.gt(qhi)))
    nomes = nomes_da_variante(curtos, dias)
    props = {'codificacao': 'int16/uint16 escalado', 'teste': MARCA, 'apagar_ao_final': 'sim'}
    for curto in curtos:
        t = TABELA[curto]
        props.update({f'escala_{curto}': t['escala'], f'desloc_{curto}': t['desloc'], f'units_{curto}': t['units']})

    def junta(imagens):
        return ee.ImageCollection.fromImages(imagens).toBands().rename(nomes)
    return junta(orig), junta(cod).set(props), nomes, junta(cortes)


def exportar(ee, img, destino, variante):
    regiao = ee.Geometry.Rectangle(regiao_exportacao(GRADE['borda'], GRADE['transform']), 'EPSG:4326', False)
    t = ee.batch.Export.image.toAsset(image=img, description=f'TESTE_496_{variante}', assetId=guarda(destino),
                                      region=regiao, crs='EPSG:4326', crsTransform=GRADE['transform'], maxPixels=1e9,
                                      pyramidingPolicy={'.default': 'mean'})
    t.start()
    inicio = time.time()
    try:
        while time.time() - inicio < 60 * 60:
            s = t.status()
            if s.get('state') in ('COMPLETED', 'FAILED', 'CANCELLED'):
                return s
            time.sleep(20)
        motivo = 'TEMPO ESGOTADO (60 min)'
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


def conferir(ee, destino, orig, cortes, nomes, curtos):
    a = ee.data.getAsset(destino)
    bandas = a.get('bands') or []
    tipos = {}
    for b in bandas:
        dt = b.get('dataType') or {}
        r = dt.get('range') or {}
        tipos[b.get('id')] = (dt.get('precision', '?'), r.get('min', 0), r.get('max', 0))
    gravada = ee.Image(destino)
    kw = dict(geometry=ee.Geometry.Rectangle(GRADE['borda'], 'EPSG:4326', False), crs='EPSG:4326',
              crsTransform=GRADE['transform'], maxPixels=1e9, tileScale=4)
    por_var, n_cortados, v0, v1 = {}, 0, {}, {}
    gravados = set(b.get('id') for b in bandas)
    for curto in curtos:              # uma variável por vez (31 bandas por chamada), para não esgotar o tempo do getInfo
        ns = [n for n in nomes if n.rsplit('_', 1)[0] == curto and n in gravados]
        if not ns:
            continue
        t = TABELA[curto]
        erro = gravada.select(ns).toFloat().multiply(t['escala']).add(t['desloc']).subtract(orig.select(ns)).abs()
        mx = erro.reduceRegion(ee.Reducer.max(), **kw).getInfo()
        vals = [v for v in mx.values() if v is not None]
        if vals:
            por_var[curto] = max(vals)
        s = cortes.select(ns).reduceRegion(ee.Reducer.sum(), **kw).getInfo()
        n_cortados += int(sum(v or 0 for v in s.values()))
        v0.update(orig.select(ns).mask().reduceRegion(ee.Reducer.sum(), **kw).getInfo())
        v1.update(gravada.select(ns).mask().reduceRegion(ee.Reducer.sum(), **kw).getInfo())
    dif = {n: (v0.get(n) or 0, v1.get(n) or 0) for n in nomes if int(v0.get(n) or 0) != int(v1.get(n) or 0)}
    try:
        gg = grade_de_asset(a)
    except ValueError:
        gg = None
    return dict(n_bandas=len(bandas), nomes=[b.get('id') for b in bandas], tipos_por_banda=tipos,
                size=int(a.get('sizeBytes', 0) or 0), erro_por_var=por_var, cortados=n_cortados,
                mascara_igual=not dif, dif_mascara=dif, n_validos=sum(int(v or 0) for v in v0.values()),
                grade_origem=GRADE, grade_gravada=gg, px=(gg['largura'], gg['altura']) if gg else (0, 0))


def rodar_variante(ee, variante, dias, md):
    """Grava, confere e apaga uma variante. Devolve dict(classe, ok, sobrou, erro, size)."""
    curtos = VARIANTES[variante]
    destino = PREFIXO + variante
    r = {'classe': INCONCLUSIVO, 'ok': False, 'sobrou': False, 'erro': False, 'size': None}
    estado, n_gravadas = None, None
    md += ['', f'## Variante {variante}: {len(curtos)} variáveis x {len(dias)} dias = {len(curtos) * len(dias)} bandas', '',
           f'- Variáveis: {", ".join(curtos)}']
    try:
        md.append(f'- Limpeza prévia de `{destino.split("/")[-1]}`: {apagar(ee, destino)}')
        orig, img, nomes, cortes = montar(ee, curtos, dias)
        s = exportar(ee, img, destino, variante)
        estado = s.get('state')
        md.append(f'- Exportação: {s.get("state")} {s.get("error_message", "")}'.rstrip())
        if s.get('final') is False:
            r['sobrou'] = True
            md.append(f'- A exportação pode ainda gravar o asset: conferir e apagar {destino} antes de rodar de novo.')
        if s.get('state') == 'COMPLETED':
            c = conferir(ee, destino, orig, cortes, nomes, curtos)
            n_gravadas = c['n_bandas']
            ok, motivos = veredito(c, nomes, curtos)
            am, bm = cota(ee)
            cru = c['px'][0] * c['px'][1] * len(nomes) * 2
            r.update(ok=ok, size=c['size'])
            md += [f'- Cota com o asset presente: {txt_cota(am, bm)}',
                   f'- Bandas gravadas: {c["n_bandas"]} de {len(nomes)}; grade {c["px"][0]} x {c["px"][1]} '
                   f'(lida da origem: {GRADE["largura"]} x {GRADE["altura"]})',
                   f'- sizeBytes: {n_br(c["size"])} bytes = {dec_br(c["size"] / 1e9, 4)} GB (cru em 16 bits: {n_br(cru)} '
                   f'bytes; razão {dec_br(c["size"] / max(cru, 1), 3)})',
                   f'- Pixels válidos (soma das bandas): {n_br(c["n_validos"])}',
                   '- Maior erro de ida e volta por variável (limite: meia escala com folga de 1%): ' +
                   ', '.join(f'{k} {v:.6f} (limite {tolerancia(k):.6f})' for k, v in sorted(c['erro_por_var'].items())),
                   f'- Pixels cortados pelo clamp: {c["cortados"]}; máscara igual à da origem: '
                   f'{"sim" if c["mascara_igual"] else "NÃO (" + str(len(c["dif_mascara"])) + " bandas)"}',
                   f'- Veredito: {"PASSOU" if ok else "NÃO PASSOU: " + "; ".join(motivos)}']
    except Exception as e:  # noqa: BLE001
        r['erro'] = True
        md.append(f'- ERRO: {type(e).__name__}: {e}')
    finally:
        try:
            situ = apagar(ee, destino)
        except Exception as e:  # noqa: BLE001
            situ = f'FALHOU ao apagar: {e}'
        md.append(f'- Asset de teste: {situ}.')
        if situ.startswith('FALHOU'):
            r['sobrou'] = True
    r['classe'] = classificar(estado, n_gravadas, len(curtos) * len(dias), r['ok'], r['erro'])
    md.append(f'- Classe: {r["classe"]}')
    return r


def main():
    global GRADE
    import ee
    import escoamento_camels  # noqa: F401  (inicializa o Earth Engine no projeto do SAB)
    dias = dias_do_mes()
    md = ['# Teste de 496 bandas numa imagem da grade inteira (SAB_V2)', '',
          f'Rodado em {time.strftime("%d/%m/%Y %H:%M UTC", time.gmtime())}. Janeiro de {ANO} lido do SAB_V1 (só leitura), '
          f'16 bandas guardadas x {len(dias)} dias, inteiro de 16 bits com a TABELA de `decodificacao_v2.py`. Grava só '
          f'`SAB_SIM/TESTE_496_*`, apagado no fim. Plano B (B1 e B2, 248 bandas cada) só se a A for NÃO COUBE.', '']
    a0, b0 = cota(ee)
    md += ['## Cota e grade', '', f'- Cota antes: {txt_cota(a0, b0)}']
    erro_geral = False
    resultados = {}
    try:
        GRADE = grade_de_asset(ee.data.getAsset(f'{SAB_V1}/SAB_{dias[0]}'))
        md.append(f'- Grade lida de `SAB_V1/SAB_{dias[0]}`: {GRADE["largura"]} x {GRADE["altura"]} pixels; '
                  f'affineTransform {GRADE["transform"]}')
        bandas_por_dia = {}
        for d in dias:               # os 31 dias de janeiro com as 16 bandas, antes de exportar qualquer coisa
            a = existe(ee, f'{SAB_V1}/SAB_{d}')
            bandas_por_dia[d] = None if a is None else [b.get('id') for b in (a.get('bands') or [])]
        faltas = faltas_na_origem(bandas_por_dia, dias)
        if faltas:
            raise RuntimeError('SAB_V1 incompleto em janeiro de 2026, nada foi exportado: ' + '; '.join(faltas))
        md.append(f'- SAB_V1: os {len(dias)} dias de janeiro de {ANO} existem, com as 16 bandas.')
        resultados['A'] = rodar_variante(ee, 'A', dias, md)
        if precisa_plano_b(resultados['A']):
            for v in ('B1', 'B2'):
                resultados[v] = rodar_variante(ee, v, dias, md)
                if resultados[v]['sobrou']:
                    break
        md += ['', '## Resultado', '', f'- {resumo(resultados)}']
    except Exception as e:  # noqa: BLE001
        erro_geral = True
        md.append(f'- ERRO geral: {type(e).__name__}: {e}')
    finally:
        a1, b1 = cota(ee)
        md += ['', '## Cota depois de apagar (a cota do Earth Engine pode demorar a refletir o apagar)', '',
               f'- Depois: {txt_cota(a1, b1)}']
        if None not in (a0, a1, b0, b1):
            d = (b1 - b0) / 1e9
            md.append(f'- Diferença (depois − antes): {a1 - a0:+d} assets e {"+" if d >= 0 else "−"}{dec_br(abs(d), 3)} GB')
        os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
        open(SAIDA, 'w', encoding='utf-8').write('\n'.join(md) + '\n')
        print('\n'.join(md))
    sys.exit(codigo_saida(resultados, erro_geral))   # 1: a fila marca falha; um novo disparo começa apagando o asset


if __name__ == '__main__':
    main()
