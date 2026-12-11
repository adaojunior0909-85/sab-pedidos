# [11/12/2026, item 8 do "Pode tudo" do responsável, 16h00] D39, estudo do formato em inteiro com escala
# (pesquisa/resultados_d39/ESCALA_INTEIRO.md): ler a cota e a ocupação do projeto clima-492922 no Earth Engine.
# SÓ LEITURA no Earth Engine (nenhum asset é criado, mudado ou apagado); escreve só
# pesquisa/resultados_d39/COTA_EE.md. Cada leitura tem try/except: o que a API não der fica anotado como indisponível.
# O que lê: (1) cota da raiz (número de assets e bytes, uso e limite); (2) assets da raiz, com o número de imagens de
# cada coleção e a soma de sizeBytes quando a listagem trouxer; (3) SAB_V1: número de imagens, tamanho em bytes e
# tipo de pixel de uma imagem.
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_REPO = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(RAIZ_REPO, 'pesquisa', 'escoamento'))

PROJETO = 'clima-492922'
RAIZ = f'projects/{PROJETO}/assets'
SAB_V1 = f'{RAIZ}/SAB_V1'
SAIDA = os.path.join(RAIZ_REPO, 'pesquisa', 'resultados_d39', 'COTA_EE.md')


def gb(b):
    return f'{b / 1e9:,.2f} GB'.replace(',', 'X').replace('.', ',').replace('X', '.') if b is not None else '—'


def listar(ee, pai):
    """Todos os filhos diretos de `pai` (com paginação). Devolve a lista de dicionários da API."""
    itens, token = [], None
    while True:
        req = {'parent': pai, 'pageSize': 1000}
        if token:
            req['pageToken'] = token
        r = ee.data.listAssets(req)
        itens += r.get('assets', [])
        token = r.get('nextPageToken')
        if not token:
            return itens


def n_br(n):
    return f'{n:,}'.replace(',', '.')


def tamanho(a):
    v = a.get('sizeBytes')
    return int(v) if v not in (None, '') else None


def main():
    import ee
    import escoamento_camels  # noqa: F401  (inicializa o Earth Engine no projeto do SAB)
    md = ['# Cota e ocupação do Earth Engine no projeto clima-492922 (só leitura)', '',
          'Tarefa `d39_cota_ee` (item 8 do "Pode tudo" de 11/12/2026, 16h00). Nada foi gravado no Earth Engine.', '']

    md += ['## 1. Cota da raiz', '']
    for nome, f in [('getAssetRootQuota', lambda: ee.data.getAssetRootQuota(RAIZ)),
                    ('getAsset(raiz)', lambda: ee.data.getAsset(RAIZ))]:
        try:
            r = f()
            md += [f'- `{nome}`:', '', '```', json.dumps(r, ensure_ascii=False, indent=1, default=str)[:3000], '```', '']
            if nome == 'getAssetRootQuota':
                for k, rot, fmt in [('asset_count', 'número de assets', n_br), ('asset_size', 'tamanho', gb)]:
                    try:
                        u, lim = int(r[k]['usage']), int(r[k]['limit'])
                        pct = (f'{100 * u / lim:.1f}'.replace('.', ',') + ' %') if lim else '—'
                        md.append(f'- {rot}: uso {fmt(u)} de {fmt(lim)} ({pct})')
                    except Exception as x:  # noqa: BLE001
                        md.append(f'- {rot}: campo indisponível ({type(x).__name__})')
                md.append('')
        except Exception as x:  # noqa: BLE001
            md.append(f'- `{nome}` indisponível: {type(x).__name__}: {str(x)[:300]}')
    md.append('')

    md += ['## 2. Assets da raiz', '',
           '| Asset | Tipo | Filhos | Soma de sizeBytes dos filhos | Filhos sem sizeBytes |', '|---|---|---|---|---|']
    total_assets, total_bytes = 0, 0
    try:
        topo = listar(ee, RAIZ)
        for a in sorted(topo, key=lambda x: x.get('name', '')):
            nome, tipo = a.get('name', '').replace(RAIZ + '/', ''), a.get('type', '')
            total_assets += 1
            if tipo in ('IMAGE_COLLECTION', 'FOLDER'):
                try:
                    filhos = listar(ee, a['name'])
                    soma = sum(t for t in (tamanho(f) for f in filhos) if t)
                    sem = sum(1 for f in filhos if tamanho(f) is None)
                    total_assets += len(filhos)
                    total_bytes += soma
                    md.append(f'| `{nome}` | {tipo} | {n_br(len(filhos))} | {gb(soma)} | {n_br(sem)} |')
                    for f in sorted(filhos, key=lambda x: x.get('name', '')):  # um nível a mais: coleções de pastas
                        if tipo != 'FOLDER' or f.get('type') != 'IMAGE_COLLECTION':
                            continue
                        sub = f.get('name', '').replace(RAIZ + '/', '')
                        try:
                            netos = listar(ee, f['name'])
                            s2 = sum(t for t in (tamanho(g) for g in netos) if t)
                            total_assets += len(netos)
                            total_bytes += s2
                            md.append(f'| `{sub}` | IMAGE_COLLECTION | {n_br(len(netos))} | {gb(s2)} | '
                                      f'{n_br(sum(1 for g in netos if tamanho(g) is None))} |')
                        except Exception as x:  # noqa: BLE001
                            md.append(f'| `{sub}` | IMAGE_COLLECTION | erro: {type(x).__name__}: {str(x)[:120]} | — | — |')
                except Exception as x:  # noqa: BLE001
                    md.append(f'| `{nome}` | {tipo} | erro: {type(x).__name__}: {str(x)[:120]} | — | — |')
            else:
                t = tamanho(a)
                total_bytes += t or 0
                md.append(f'| `{nome}` | {tipo} | — | {gb(t)} | {"1" if t is None else "0"} |')
        md += ['', f'- Assets contados (raiz + dois níveis): {n_br(total_assets)}',
               f'- Soma de sizeBytes lida: {gb(total_bytes)} (1 GB = 10⁹ bytes; abaixo de dois níveis nada foi aberto)', '']
    except Exception as x:  # noqa: BLE001
        md += [f'- listagem indisponível: {type(x).__name__}: {str(x)[:300]}', '']

    md += ['## 3. SAB_V1', '']
    try:
        n = ee.ImageCollection(SAB_V1).size().getInfo()
        md.append(f'- imagens na coleção: {n_br(n)}')
    except Exception as x:  # noqa: BLE001
        md.append(f'- número de imagens indisponível: {type(x).__name__}: {str(x)[:300]}')
    try:
        img = ee.ImageCollection(SAB_V1).sort('system:time_start', False).first()
        iid = img.get('system:id').getInfo()
        info = ee.data.getAsset(iid)
        md.append(f'- imagem lida: `{iid}`; sizeBytes: {n_br(tamanho(info)) if tamanho(info) is not None else "—"} bytes ({gb(tamanho(info))})')
        tipos = img.bandTypes().getInfo()
        md += ['', '| Banda | Tipo do pixel |', '|---|---|']
        md += [f'| {b} | `{json.dumps(t, ensure_ascii=False)}` |' for b, t in tipos.items()]
    except Exception as x:  # noqa: BLE001
        md.append(f'- imagem indisponível: {type(x).__name__}: {str(x)[:300]}')
    md.append('')

    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    open(SAIDA, 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print('\n'.join(md), flush=True)


if __name__ == '__main__':
    main()
