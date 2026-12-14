# [14/12/2026] SAB_V2, B9, escolha 16A (responsável, 14/12/2026): teste de gravação de 1 a 3 dias a 16 bits com escala
# no SAB_SIM, para medir o sizeBytes e a cota antes de escolher o formato (rodada única, etapa 1 da R1).
# ESTE ARQUIVO SÓ FOI ESCRITO. Não foi rodado, não está na fila e não gravou nada. Rodar pede "pode gravar" próprio
# (regra 3) e entrada na fila (outro "pode"). Escala, tipo e faixa vêm de pesquisa/resultados_d39/ESCALA_INTEIRO.md §3.1.
#
# O que faz, em ordem:
#   1. Lê a cota do projeto (getAssetRootQuota) ANTES.
#   2. Apaga, se existir e for marcado deste teste, o asset de teste de uma rodada anterior que tenha sobrado.
#   3. LÊ (só leitura) de 1 a B9_DIAS dias (padrão 3) do SAB_V1, as 8 variáveis da fase 1, na grade INTEIRA (394 x 394):
#      o sizeBytes só diz algo sobre a cota se a área for a do SAB_V2.
#   4. Monta UMA imagem com (8 x dias) bandas, nome <curto>_AAAAMMDD, cada banda arredondada (round) e só depois
#      cortada na faixa (clamp), em uint16 ou int16 com a escala do §3.1; guarda escala e unidade como propriedades.
#   5. Grava como SAB_SIM/TESTE_B9_16BITS e confere: bandas, tipos, sizeBytes, erro de ida e volta (no máximo meia escala),
#      pixels cortados pelo clamp (deve ser 0), máscara igual à da origem.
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
# grade do SAB (a mesma do d39_teste_bandas.py): 394 x 394 pixels de 0,1°
TRANSFORM = [0.09999847412109375, 0, -73.9000015258789, 0, -0.09999847412109375, 5.400000095367432]
N_PIXELS = 394
# [14/12/2026, após a falha do 1º disparo: a grade gravada saiu 394 x 393] A região da EXPORTAÇÃO não pode cair sobre as bordas
# exatas da grade (a última linha se perdeu) nem sobre o centro dos pixels de borda (empate). Fica 0,25 pixel para dentro de cada
# lado. As MEDIÇÕES (reduceRegion) usam a BORDA exata da grade: região encolhida daria peso parcial aos pixels de borda.
_T = 0.09999847412109375
BORDA = [-73.9000015258789, 5.400000095367432 - _T * N_PIXELS, -73.9000015258789 + _T * N_PIXELS, 5.400000095367432]  # oeste, sul, leste, norte
REGIAO = [BORDA[0] + _T / 4, BORDA[1] + _T / 4, BORDA[2] - _T / 4, BORDA[3] - _T / 4]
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
    if tuple(c.get('px', (N_PIXELS, N_PIXELS))) != (N_PIXELS, N_PIXELS):
        motivos.append(f'grade {c["px"]} em vez de {N_PIXELS} x {N_PIXELS}')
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
    """Devolve (imagem original em float, imagem a gravar, nomes, bandas cortadas). Máscara mantida; nada de unmask()."""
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


def exportar(ee, img, destino, variante):
    regiao = ee.Geometry.Rectangle(REGIAO, 'EPSG:4326', False)
    t = ee.batch.Export.image.toAsset(image=img, description=f'TESTE_B9_{variante}', assetId=guarda(destino),
                                      region=regiao, crs='EPSG:4326', crsTransform=TRANSFORM, maxPixels=1e9,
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
    regiao = ee.Geometry.Rectangle(BORDA, 'EPSG:4326', False)
    kw = dict(geometry=regiao, crs='EPSG:4326', crsTransform=TRANSFORM, maxPixels=1e9)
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
    mascara_igual = all(int(v0.get(n) or 0) == int(v1.get(n) or 0) for n in nomes)
    n_validos = sum(int(v or 0) for v in v0.values())
    dim = ((bandas[0].get('grid') or {}).get('dimensions') or {}) if bandas else {}
    return dict(n_bandas=len(bandas), nomes=[b.get('id') for b in bandas], tipos_por_banda=tipos,
                size=int(a.get('sizeBytes', 0) or 0), erro_por_var=por_var, cortados=n_cortados,
                mascara_igual=mascara_igual, n_validos=n_validos,
                px=(int(dim.get('width', 0)), int(dim.get('height', 0))))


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
    global DIAS_USADOS
    import ee
    import escoamento_camels  # noqa: F401  (inicializa o Earth Engine no projeto do SAB)
    n_dias = int(os.environ.get('B9_DIAS', '3'))
    com_float = os.environ.get('B9_FLOAT32', '0') == '1'
    DIAS_USADOS = dias_do_teste(n_dias)
    md = ['# Teste B9 (escolha 16A): 16 bits com escala no SAB_SIM', '',
          f'Rodado em {time.strftime("%d/%m/%Y %H:%M UTC", time.gmtime())}. {n_dias} dia(s) do SAB_V1 ({DIAS_USADOS[0]} a '
          f'{DIAS_USADOS[-1]}), 8 variáveis, grade inteira {N_PIXELS} x {N_PIXELS}, numa imagem de {8 * n_dias} bandas. '
          f'Leitura do SAB_V1 só leitura; grava só `SAB_SIM/TESTE_B9_*`, apagado no fim. Float32 de controle: '
          f'{"sim" if com_float else "não"}.', '']
    sobrou = erro = False
    escalas = {v[0]: v[3] for v in VARS}
    a0, b0 = cota(ee)
    md += ['## Cota', '', f'- antes: {txt_cota(a0, b0)}']
    tamanhos = {}
    try:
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
