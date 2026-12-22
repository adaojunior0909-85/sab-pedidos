# SAB_V2: cota do Earth Engine (B9), SÓ LEITURA. Célula única do Colab, item (11) do "pode" do responsável de 21/12/2026
# 23:25:54 UTC: "Célula do Colab, só leitura, que lê a cota do Earth Engine (B9), para eu rodar."
# Lê o uso e o limite do projeto clima-492922 (número de assets e tamanho), conta as imagens de cada coleção e diz se a
# gravação de 1961–2025 cabe. Não cria, não muda e não apaga nada, nem no Earth Engine nem no Drive. No fim, imprime um RESUMO.
# Base: pesquisa/sab_v2/d39_cota_ee.py; a última leitura guardada é a de 16/12/2026, em resultados_d39/TESTE_BANDAS_496.md l.32
# (28.611 assets e 117,079 GB; limites de 50.000 assets e 268,44 GB no COTA_EE.md).
#
# A conta de quanto o SAB_V2 ocupa é ESTIMATIVA (não é medida do SAB_V2): 57.005.100 bytes é o tamanho medido em 16/12 de
# uma imagem de teste com 16 bandas × 31 dias, feita com janeiro de 2026 do SAB_V1 (TESTE_BANDAS_496.md). Três contas: o histórico
# só em imagens mensais (decisão de 16/12, ~05h06); as mensais com uma cópia de cada mensal (ainda sem decisão: a BK-2 fala das
# diárias); e o que daria passar por diárias e guardar a cópia BK-2 de todas (o tamanho das diárias é suposto igual ao da mensal).
# A leitura vale para a hora em que roda: antes de qualquer gravação, rode de novo.

import calendar
import datetime

PROJETO = 'clima-492922'
RAIZ = f'projects/{PROJETO}/assets'
ULTIMA = {'assets': 28611, 'bytes': 117079000000}            # TESTE_BANDAS_496.md l.32 (117,079 GB)
BYTES_496 = 57005100                                         # TESTE_BANDAS_496.md: 496 bandas (16 × 31)
ANOS = range(1961, 2026)
MESES = 12 * len(ANOS)
DIAS = sum(calendar.monthrange(a, m)[1] for a in ANOS for m in range(1, 13))
BYTES_V2 = sum(BYTES_496 * calendar.monthrange(a, m)[1] / 31 for a in ANOS for m in range(1, 13))


def milhar(n):
    return f'{n:,}'.replace(',', '.')


def gb(b):
    return f'{b / 1e9:,.2f} GB'.replace(',', 'X').replace('.', ',').replace('X', '.')


def filhos(ee, pai):
    """Todos os filhos diretos, página por página."""
    itens, token = [], None
    while True:
        r = ee.data.listAssets({'parent': pai, 'pageSize': 1000, **({'pageToken': token} if token else {})})
        itens += r.get('assets', [])
        token = r.get('nextPageToken')
        if not token:
            return itens


def contar(ee):
    """[(nome, imagens, bytes)] das coleções da raiz e das pastas da raiz; o que não abrir entra com o erro."""
    out = []

    def anda(pai, nivel):
        for a in sorted(filhos(ee, pai), key=lambda x: x.get('name', '')):
            nome, tipo = a.get('name', ''), a.get('type', '')
            if tipo == 'IMAGE_COLLECTION':
                try:
                    f = filhos(ee, nome)
                    out.append((nome.replace(RAIZ + '/', ''), len(f), sum(int(x.get('sizeBytes') or 0) for x in f)))
                except Exception as e:  # noqa: BLE001
                    out.append((nome.replace(RAIZ + '/', ''), None, f'{type(e).__name__}: {str(e)[:80]}'))
            elif tipo == 'FOLDER' and nivel < 2:
                try:
                    anda(nome, nivel + 1)
                except Exception as e:  # noqa: BLE001
                    out.append((nome.replace(RAIZ + '/', '') + ' (pasta)', None, f'{type(e).__name__}: {str(e)[:80]}'))
    anda(RAIZ, 0)
    return out


def quadro(q, colecoes, agora):
    n, nl = int(q['asset_count']['usage']), int(q['asset_count']['limit'])
    b, bl = int(q['asset_size']['usage']), int(q['asset_size']['limit'])
    L = ['', '================ RESUMO (cole esta parte na conversa) ================',
         f'Cota do Earth Engine, projeto {PROJETO}, lida em {agora} UTC (só leitura)',
         f'Assets: {milhar(n)} de {milhar(nl)}; livres {milhar(nl - n)} (na última leitura: {milhar(ULTIMA["assets"])} usados)',
         f'Tamanho: {gb(b)} de {gb(bl)}; livres {gb(bl - b)} (na última leitura: {gb(ULTIMA["bytes"])} usados)', '',
         'SAB_V2 de 1961–2025, estimativa pelo tamanho da imagem de teste de 16/12:']
    casos = (('só as imagens mensais', MESES + 1, BYTES_V2),
             ('mensais com uma cópia de cada mensal (ainda sem decisão)', 2 * MESES + 1 + len(ANOS), 2 * BYTES_V2),
             ('passando por diárias, com a cópia BK-2 de todas guardada', MESES + 1 + len(ANOS) + DIAS + 31,
              2 * BYTES_V2 + BYTES_496))
    for nome, assets, tam in casos:
        cabe = assets <= nl - n and tam <= bl - b
        falta = [f'{milhar(assets - (nl - n))} assets'] if assets > nl - n else []
        falta += [gb(tam - (bl - b))] if tam > bl - b else []
        L.append(f'  {nome}: {milhar(assets)} assets e cerca de {gb(tam)}: ' + (
            f'cabe, sobrando {milhar(nl - n - assets)} assets e {gb(bl - b - tam)}' if cabe
            else f'NÃO CABE, faltam {" e ".join(falta)}'))
    L += ['', 'Coleções (imagens; tamanho):']
    for nome, k, t in colecoes:
        L.append(f'  {nome}: ' + (f'{milhar(k)}; {gb(t)}' if k is not None else f'não abriu ({t})'))
    return L


def main():
    import ee
    ee.Authenticate()
    ee.Initialize(project=PROJETO)
    q = ee.data.getAssetRootQuota(RAIZ)
    try:
        colecoes = contar(ee)
    except Exception as e:  # noqa: BLE001
        colecoes = [('lista das coleções', None, f'{type(e).__name__}: {str(e)[:80]}')]
    print('\n'.join(quadro(q, colecoes, datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M'))))


if __name__ == '__main__':
    main()
