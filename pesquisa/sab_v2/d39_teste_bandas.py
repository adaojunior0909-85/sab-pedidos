# [11/12/2026] SAB_V2, passo 3 ("Pode começar 1, 2 e 3", 11/12 19h58, e "Pode os três", 11/12 20h22, do responsável):
# teste de quantas bandas cabem numa imagem do Earth Engine, para o formato do SAB_V2 (B9).
# Tarefa d39_teste_bandas da fila, disparada pelo encadeamento.json só depois que as 4 etapas da V1.9 no SAB_SIM ficarem
# ok (v19r_asset, v19r_conferir, v19r_tecnica, v19d_prova): uma exportação por vez, sem competir com a V1.9.
#
# O que faz:
#   1. LÊ (só leitura) janeiro de 2026 do SAB_V1, 31 dias, nas 8 variáveis da fase 1 (D39, emenda 2), numa área pequena
#      de 1° x 1° perto de Pato Branco (10 x 10 pixels da grade do SAB).
#   2. Monta UMA imagem com 248 bandas (8 x 31), nomes do padrão do SAB_V2 (<nome curto>_AAAAMMDD), cada banda em inteiro
#      com a escala proposta no ESCALA_INTEIRO.md §3 (uint16 e int16 misturados, como seria no V2).
#   3. Grava essa imagem num asset de TESTE à parte: SAB_SIM/TESTE_BANDAS_V2_2026_01 (imagem solta, fora de qualquer
#      coleção; nunca no SAB_V1 nem nas coleções do SAB_SIM). Se a variante A falhar, tenta a variante B (as mesmas 248
#      bandas em float32), para separar "limite de bandas" de "tipos misturados".
#   4. Confere o que foi gravado: número de bandas, tipo de cada banda, sizeBytes e o erro de ida e volta (inteiro x escala
#      contra o valor original em float), que deve ser no máximo meia escala.
#   5. APAGA o asset de teste e confirma que ele não existe mais.
#   Escreve só pesquisa/resultados_d39/TESTE_BANDAS.md.
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_REPO = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ_REPO, 'pesquisa', 'escoamento'))

PROJETO = 'clima-492922'
RAIZ = f'projects/{PROJETO}/assets'
SAB_V1 = f'{RAIZ}/SAB_V1'
TESTE = f'{RAIZ}/SAB_SIM/TESTE_BANDAS_V2_2026_01'
MARCA = 'd39_teste_bandas'
SAIDA = os.path.join(RAIZ_REPO, 'pesquisa', 'resultados_d39', 'TESTE_BANDAS.md')
TRANSFORM = [0.09999847412109375, 0, -73.9000015258789, 0, -0.09999847412109375, 5.400000095367432]
AREA = [-53.5, -26.6, -52.5, -25.6]          # 1° x 1° (oeste, sul, leste, norte)
DIAS = [f'2026_01_{d:02d}' for d in range(1, 32)]
# nome curto do V2, banda do SAB_V1, tipo, escala, faixa válida (ESCALA_INTEIRO.md §3)
VARS = [('pr', 'pr_mm', 'uint16', 0.02, 0, 1310.68),
        ('tasmax', 'tmax_C', 'int16', 0.01, -327.67, 327.67),
        ('tasmin', 'tmin_C', 'int16', 0.01, -327.67, 327.67),
        ('hurs', 'RH', 'uint16', 0.01, 0, 655.34),
        ('u2', 'u2', 'uint16', 0.01, 0, 655.34),
        ('rsds', 'rs', 'uint16', 0.01, 0, 655.34),
        ('vpd', 'vpd', 'uint16', 0.001, 0, 65.534),
        ('eto', 'et_potencial', 'uint16', 0.01, 0, 655.34)]


def guarda(asset_id):
    if not asset_id.startswith(f'{RAIZ}/SAB_SIM/TESTE_') or 'SAB_V1' in asset_id:
        raise RuntimeError(f'destino recusado: {asset_id}')
    return asset_id


def existe(ee, asset_id):
    try:
        return ee.data.getAsset(asset_id)
    except ee.EEException as e:   # só "não existe" vira None; outro erro sobe e a tarefa falha
        if 'not found' in str(e).lower() or 'does not exist' in str(e).lower():
            return None
        raise


def apagar(ee, asset_id):
    a = existe(ee, asset_id)
    if a is None:
        return 'não existia'
    if (a.get('properties') or {}).get('teste') != MARCA:
        raise RuntimeError(f'{asset_id} existe e não é deste teste: não apago')
    ee.data.deleteAsset(guarda(asset_id))
    time.sleep(5)
    return 'apagado e conferido' if existe(ee, asset_id) is None else 'FALHOU: ainda existe'


def montar(ee, inteiro):
    orig, cod, nomes = [], [], []
    for dia in DIAS:
        img = ee.Image(f'{SAB_V1}/SAB_{dia}')
        for curto, banda, tipo, esc, lo, hi in VARS:
            nome = f'{curto}_{dia.replace("_", "")}'
            x = img.select(banda).toFloat()
            orig.append(x.rename(nome))
            if inteiro:
                q = x.clamp(lo, hi).divide(esc).round()
                q = q.toUint16() if tipo == 'uint16' else q.toInt16()
            else:
                q = x
            cod.append(q.rename(nome))
            nomes.append(nome)
    return ee.Image.cat(orig), ee.Image.cat(cod), nomes


def exportar(ee, img, variante):
    regiao = ee.Geometry.Rectangle(AREA, 'EPSG:4326', False)
    img = img.set({'teste': MARCA, 'variante': variante, 'apagar_ao_final': 'sim'})
    t = ee.batch.Export.image.toAsset(image=img, description=f'TESTE_BANDAS_{variante}', assetId=guarda(TESTE),
                                      region=regiao, crs='EPSG:4326', crsTransform=TRANSFORM, maxPixels=1e8,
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
    except Exception as e:
        motivo = f'ERRO ao acompanhar: {e}'
    # não terminou: cancela e espera um estado final, para o apagar e a variante seguinte não colidirem
    try:
        t.cancel()
    except Exception:
        pass
    fim = time.time()
    while time.time() - fim < 10 * 60:
        try:
            st = t.status().get('state')
        except Exception:
            st = None
        if st in ('COMPLETED', 'FAILED', 'CANCELLED'):
            return {'state': f'{motivo}; cancelada, estado final {st}', 'final': True}
        time.sleep(20)
    return {'state': f'{motivo}; cancelada sem estado final em 10 min', 'final': False}


def conferir(ee, orig, nomes, inteiro):
    a = ee.data.getAsset(TESTE)
    bandas = a.get('bands') or []
    tipos = {}
    for b in bandas:
        p = (b.get('dataType') or {}).get('precision', '?')
        r = (b.get('dataType') or {}).get('range') or {}
        chave = f'{p} [{r.get("min", "?")}, {r.get("max", "?")}]'
        tipos[chave] = tipos.get(chave, 0) + 1
    gravada = ee.Image(TESTE)
    esc = {f'{c}_{d.replace("_", "")}': (e if inteiro else 1.0) for d in DIAS for c, _, _, e, _, _ in VARS}
    escalas = ee.Image.constant([esc[n] for n in nomes]).rename(nomes)
    erro = gravada.select(nomes).toFloat().multiply(escalas).subtract(orig.select(nomes)).abs()
    regiao = ee.Geometry.Rectangle(AREA, 'EPSG:4326', False)
    mx = erro.reduceRegion(ee.Reducer.max(), regiao, crs='EPSG:4326', crsTransform=TRANSFORM, maxPixels=1e8).getInfo()
    por_var = {}
    for n, v in mx.items():
        c = n.split('_')[0]
        if v is not None:
            por_var[c] = max(por_var.get(c, 0.0), v)
    dim = ((bandas[0].get('grid') or {}).get('dimensions') or {}) if bandas else {}
    return dict(n_bandas=len(bandas), tipos=tipos, size=int(a.get('sizeBytes', 0) or 0), erro=por_var,
                px=(int(dim.get('width', 0)), int(dim.get('height', 0))),
                nomes_ok=[b.get('id') for b in bandas] == nomes)


def main():
    import ee
    import escoamento_camels  # noqa: F401  (inicializa o Earth Engine no projeto do SAB)
    md = ['# Teste de bandas por imagem para o SAB_V2 (B9)', '',
          f'Rodado em {time.strftime("%d/%m/%Y %H:%M UTC", time.gmtime())}. Área de cerca de 1° x 1° ({AREA}), janeiro de 2026 '
          f'lido do SAB_V1 (só leitura), 8 variáveis x 31 dias = {8 * 31} bandas numa imagem. Asset de teste: '
          f'`SAB_SIM/TESTE_BANDAS_V2_2026_01`, apagado no fim.', '']
    sobrou, erro = False, False
    meia = {x[0]: x[3] / 2 for x in VARS}
    try:
        md.append(f'Antes: {apagar(ee, TESTE)}.')
        for variante, inteiro in (('A_inteiro_misto', True), ('B_float32', False)):
            s = {}
            try:
                orig, img, nomes = montar(ee, inteiro)
                s = exportar(ee, img, variante)
                md += ['', f'## Variante {variante}', '', f'- Exportação: {s.get("state")} {s.get("error_message", "")}'.rstrip()]
                if s.get('final') is False:   # a tarefa pode ainda gravar o asset depois: não tenta a B e sai com 1
                    sobrou = True
                    md.append('- A exportação pode ainda gravar o asset: conferir e apagar SAB_SIM/TESTE_BANDAS_V2_2026_01 antes de rodar de novo.')
                if s.get('state') == 'COMPLETED':
                    c = conferir(ee, orig, nomes, inteiro)
                    px = c['px']
                    tol = {k: (meia[k] * 1.01 + 1e-6 if inteiro else 1e-6) for k in c['erro']}
                    ok = c['n_bandas'] == len(nomes) and c['nomes_ok'] and set(c['erro']) == set(meia) and all(v <= tol[k] for k, v in c['erro'].items())
                    md += [f'- Bandas gravadas: {c["n_bandas"]} de {len(nomes)}; nomes e ordem iguais: {"sim" if c["nomes_ok"] else "NÃO"}',
                           f'- Tipos gravados: {c["tipos"]}',
                           f'- Grade gravada: {px[0]} x {px[1]} pixels',
                           f'- sizeBytes: {c["size"]:,} bytes (cru em 16 bits: {px[0] * px[1] * len(nomes) * 2:,} bytes)',
                           '- Maior erro de ida e volta por variável (limite: meia escala com folga de 1%): ' +
                           ', '.join(f'{k} {v:.5f} (limite {tol[k]:.5f})' for k, v in sorted(c['erro'].items())),
                           f'- Veredito: {"CABE: 248 bandas gravadas e lidas de volta dentro do limite" if ok else "NÃO PASSOU (ver acima)"}']
            except Exception as e:
                erro = True
                md += ['', f'## Variante {variante}', '', f'- ERRO: {type(e).__name__}: {e}']
            finally:
                try:
                    situ = apagar(ee, TESTE)
                except Exception as e:
                    situ = f'FALHOU ao apagar: {e}'
                md.append(f'- Asset de teste: {situ}.')
                if situ.startswith('FALHOU'):
                    sobrou = True
            if s.get('state') == 'COMPLETED' or s.get('final') is False:
                break
    except Exception as e:
        erro = True
        md.append(f'- ERRO geral: {type(e).__name__}: {e}')
    finally:
        os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
        open(SAIDA, 'w', encoding='utf-8').write('\n'.join(md) + '\n')
        print('\n'.join(md))
    if sobrou or erro:               # a fila marca falha; um novo disparo começa apagando o asset de teste
        sys.exit(1)


if __name__ == '__main__':
    main()
