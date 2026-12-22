# SAB_V2 / D39: altitude SRTM das estações (AE-1), SÓ LEITURA no Earth Engine. Célula única do Colab, item (12) do "pode" do
# responsável de 21/12/2026 23:25:54 UTC: "Script da altitude SRTM das estações, incluindo os 2.894 postos de chuva do
# BR-DWGD que vieram sem altitude." Quem roda é o responsável.
#
# Protocolo (pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md): AE-1 (l.667-668), SRTM 30 m (USGS/SRTMGL1_003) no ponto da coordenada
# do cadastro; mais de 100 m de diferença vai para verificação (l.58), com o aviso "altitude não verificada", sem trocar a
# altitude do cadastro (l.528-532); estação sem altitude no cadastro usa o SRTM no ponto, com o aviso "altitude do modelo".
#
# De onde vêm as estações:
#  1. cadastro das redes: as partes que a célula do sorteio grava em MyDrive/SAB_D39_rede_guardada/partes_b2ac3a1_v2. Se ela
#     ainda não terminou, entram só as partes já gravadas e o RESUMO avisa (rode de novo depois; nada se perde);
#  2. postos de chuva do BR-DWGD: o pr.npz da pasta "SAB INMET/brdwgd" (1,35 GB, baixado para o disco do Colab, com o SHA-256
#     conferido, e apagado no fim). Só os arranjos ID e lat_lon_alt são lidos.
# O que grava: MyDrive/SAB_D39_altitude/ALTITUDE_SRTM_estacoes.csv e pontos_srtm.json (os pontos já lidos, para continuar de
# onde parou). Nada é gravado no Earth Engine.
#
# Leituras declaradas (⚠):
#  - coordenada fora de −90/90 e −180/180 ou ausente: "sem coordenada", sem consulta;
#  - ponto sem valor no SRTM (mar, falha do modelo): "sem SRTM", só relatado; o protocolo não diz o que fazer, e a
#    admissao_d39.py para nesse caso; a escolha é do responsável. Se passar de 5% das estações, a célula para, como a
#    d39_relevo.py: parece erro de leitura;
#  - o inventário da ANA (Hidroweb) não traz altitude, então a rede inteira sai como "altitude do modelo"; não é erro;
#  - altitude 0 no cadastro vale como número; o RESUMO conta quantas são, porque pode ser falta escrita como 0;
#  - nas automáticas do INMET vale o cadastro do ZIP mais recente, como na célula do sorteio;
#  - os outros 5 arquivos do BR-DWGD (ar) não entram: só o de chuva veio com posto sem altitude no pedido;
#  - a diferença é modelo − cadastro.

import csv, datetime, glob, hashlib, json, math, os, pickle, time, zipfile

PROJETO = 'clima-492922'
SRTM = 'USGS/SRTMGL1_003'
LIMITE = 100.0                                               # D39 l.58
PARTES = '/content/drive/MyDrive/SAB_D39_rede_guardada/partes_b2ac3a1_v2'
RESULTADO_SORTEIO = '/content/drive/MyDrive/SAB_D39_rede_guardada'
SAIDA = '/content/drive/MyDrive/SAB_D39_altitude'
PASTA_SAB_INMET = '1P65n8WJ1bsIc0G8wOxnGUbZM0mAXXB4q'
SHA_PR = '26c4f28f8e4f0f72b3069b0418eb4c05be951d60942a4bf61f1acede74b699fd'
POSTOS_PR, SEM_ALTITUDE_PR = 14170, 2894                     # leitura de 21/12/2026 23:18 UTC
LOTE = 250
CAMPOS = ('fonte', 'rede', 'estação', 'latitude', 'longitude', 'altitude_do_cadastro_m', 'altitude_srtm_m', 'diferença_m',
          'situação')


def numero(x):
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def ano_do_zip(nome):
    """Como na célula do sorteio: o ano das automáticas pelo nome da parte, ou None."""
    if nome.startswith('INMET automáticas 2026'):
        return 2026
    if nome.startswith('INMET automáticas'):
        return int(nome.rsplit('_', 1)[1][:4])
    return None


def cadastro_das_partes(pasta):
    """[estação] das partes do sorteio; nas automáticas, a do ZIP mais recente."""
    partes = []
    for cam in glob.glob(f'{pasta}/*.json'):
        with open(cam, encoding='utf-8') as f:
            partes.append(json.load(f))
    out = {}
    for p in sorted(partes, key=lambda p: (ano_do_zip(p['nome']) or 0, p['nome'])):
        for c in p['cadastro']:
            chave = (c['rede'], c['estação'])
            if chave in out and ano_do_zip(p['nome']) is None:
                raise SystemExit(f'❌ {chave} aparece em duas partes; parei.')
            out[chave] = {'fonte': 'cadastro do sorteio', 'rede': c['rede'], 'estação': c['estação'],
                          'lat': numero(c['latitude']), 'lon': numero(c['longitude']), 'alt': numero(c['altitude'])}
    return [out[k] for k in sorted(out)], len(partes)


class LeitorRestrito(pickle.Unpickler):
    """Só reconstrói arranjos, tipos e escalares do numpy; qualquer outro nome dentro do pickle é recusado."""
    PERMITIDOS = {('numpy', 'ndarray'), ('numpy', 'dtype'), ('_codecs', 'encode'),
                  ('numpy.core.multiarray', '_reconstruct'), ('numpy._core.multiarray', '_reconstruct'),
                  ('numpy.core.multiarray', 'scalar'), ('numpy._core.multiarray', 'scalar')}

    def find_class(self, modulo, nome):
        if (modulo, nome) not in self.PERMITIDOS:
            raise pickle.UnpicklingError(f'nome não permitido no pickle: {modulo}.{nome}')
        return super().find_class(modulo, nome)


def membro(z, nome):
    import numpy as np
    with z.open(nome) as fp:
        versao = np.lib.format.read_magic(fp)
        ler = np.lib.format.read_array_header_1_0 if versao == (1, 0) else np.lib.format.read_array_header_2_0
        forma, _, tipo = ler(fp)
        if tipo.hasobject:
            a = np.asarray(LeitorRestrito(fp).load())
            if a.shape != forma:
                raise ValueError('forma diferente da do cabeçalho')
            return a
    with z.open(nome) as fp:
        return np.lib.format.read_array(fp, allow_pickle=False)


def postos_brdwgd(caminho):
    """[estação] do pr.npz, só com ID e lat_lon_alt."""
    with zipfile.ZipFile(caminho) as z:
        nomes = {os.path.splitext(n)[0].lower(): n for n in z.namelist()}
        ids = membro(z, nomes['id']).ravel().tolist()
        lla = membro(z, next(n for k, n in nomes.items() if k.startswith('lat')))
    if lla.shape != (len(ids), 3) or len({str(i) for i in ids}) != len(ids):
        raise SystemExit(f'❌ pr.npz: {len(ids)} códigos e lat_lon_alt {lla.shape}; parei.')
    return [{'fonte': 'BR-DWGD (pr.npz)', 'rede': 'BR-DWGD chuva', 'estação': str(i), 'lat': numero(a), 'lon': numero(o),
             'alt': numero(h)} for i, (a, o, h) in zip(ids, lla.tolist())]


def chave_ponto(e):
    return f"{e['lat']!r}|{e['lon']!r}"


def tem_coordenada(e):
    return e['lat'] is not None and e['lon'] is not None and -90 <= e['lat'] <= 90 and -180 <= e['lon'] <= 180


def ler_srtm(estacoes, pontos, consulta, guardar):
    """Completa pontos {'lat|lon': altitude ou None} pela consulta([(lat, lon)]) em lotes; lote grande demais é dividido."""
    falta = {chave_ponto(e): (e['lat'], e['lon']) for e in estacoes if tem_coordenada(e) and chave_ponto(e) not in pontos}
    chaves = sorted(falta)

    def pedir(ks):
        for k in range(3):
            try:
                v = consulta([falta[c] for c in ks])
                break
            except Exception as e:  # noqa: BLE001
                if k < 2:
                    time.sleep(ESPERA * (k + 1))
                    continue
                if len(ks) > 10:
                    m = len(ks) // 2
                    pedir(ks[:m])
                    pedir(ks[m:])
                    return
                guardar()
                raise SystemExit(f'❌ o Earth Engine não respondeu ({type(e).__name__}: {str(e)[:200]}). O que já foi lido '
                                 'está guardado; rode de novo para continuar.')
        if len(v) != len(ks):
            raise SystemExit(f'❌ {len(v)} respostas para {len(ks)} pontos; parei.')
        pontos.update(zip(ks, v))

    for i in range(0, len(chaves), LOTE):
        pedir(chaves[i:i + LOTE])
        if (i // LOTE) % 10 == 9 or i + LOTE >= len(chaves):
            guardar()
            print(f'   SRTM: {min(i + LOTE, len(chaves))} de {len(chaves)} pontos')


def confere_vazios(estacoes, pontos, guardar):
    """Como conferir_vazios de d39_relevo.py: mais de 5% das estações sem valor é erro de leitura, e os vazios não ficam guardados."""
    com = [e for e in estacoes if tem_coordenada(e)]
    vazias = sum(pontos[chave_ponto(e)] is None for e in com)
    if vazias > 0.05 * len(com):
        for k in [k for k, v in pontos.items() if v is None]:
            del pontos[k]
        guardar()
        raise SystemExit(f'❌ {vazias} de {len(com)} estações sem valor no SRTM (mais de 5%): parece erro de leitura; parei.')


def sorteio_terminou(pasta):
    for cam in glob.glob(f'{pasta}/rede_guardada_*.json'):
        try:
            with open(cam, encoding='utf-8') as f:
                if str(json.load(f).get('commit', '')).startswith('b2ac3a1'):
                    return True
        except (OSError, ValueError, AttributeError):
            continue
    return False


ESPERA = 20


def consulta_ee(ee):
    img = ee.Image(SRTM).select('elevation')

    def f(coords):
        fc = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([lon, lat]), {'k': i}) for i, (lat, lon) in enumerate(coords)])
        # sem crs nem scale: a projeção nativa do SRTM (1″), como na medida do relevo (d39_relevo.py)
        r = img.reduceRegions(collection=fc, reducer=ee.Reducer.first().setOutputs(['v']), tileScale=16).getInfo()
        v = {x['properties']['k']: x['properties'].get('v') for x in r['features']}
        if set(v) != set(range(len(coords))):
            raise RuntimeError(f'{len(v)} pontos de volta para {len(coords)}')
        return [v[i] for i in range(len(coords))]
    return f


def linha(e, pontos):
    s = pontos.get(chave_ponto(e)) if tem_coordenada(e) else None
    dif = s - e['alt'] if s is not None and e['alt'] is not None else None
    if not tem_coordenada(e):
        sit = 'sem coordenada'
    elif s is None:
        sit = 'sem SRTM'
    elif e['alt'] is None:
        sit = 'altitude do modelo'
    else:
        sit = 'altitude não verificada' if abs(dif) > LIMITE else 'confere'
    return dict(zip(CAMPOS, (e['fonte'], e['rede'], e['estação'], e['lat'], e['lon'], e['alt'], s,
                             None if dif is None else round(dif, 1), sit)))


def escrever(linhas, cam):
    with open(cam + '.parte', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, CAMPOS)
        w.writeheader()
        w.writerows(linhas)
    os.replace(cam + '.parte', cam)
    with open(cam, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def resumo(linhas, sha, n_partes, sorteio_rodou):
    agora = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')
    sits = ('confere', 'altitude não verificada', 'altitude do modelo', 'sem SRTM', 'sem coordenada')
    L = ['', '================ RESUMO (cole esta parte na conversa) ================',
         f'Altitude SRTM das estações ({SRTM}), {agora} UTC; {len(linhas)} estações']
    if not n_partes:
        L.append('⚠ a célula do sorteio ainda não gravou o cadastro: só os postos do BR-DWGD entraram. Rode de novo depois dela.')
    elif not sorteio_rodou:
        L.append(f'⚠ há {n_partes} partes do cadastro, mas o sorteio ainda não terminou: pode faltar estação. Rode de novo depois.')
    for rede in sorted({x['rede'] for x in linhas}):
        g = [x for x in linhas if x['rede'] == rede]
        L.append(f'  {rede}: {len(g)}; ' + '; '.join(f'{s + " (mais de 100 m)" * (s == sits[1])}: {sum(x["situação"] == s for x in g)}' for s in sits)
                 + f'; altitude 0 no cadastro: {sum(x["altitude_do_cadastro_m"] == 0 for x in g)}')
    d = sorted((x for x in linhas if x['diferença_m'] is not None), key=lambda x: -abs(x['diferença_m']))
    L.append('  maiores diferenças: ' + '; '.join(f"{x['rede']} {x['estação']}: {x['diferença_m']:+.0f} m" for x in d[:5]))
    L.append(f'SHA-256 do ALTITUDE_SRTM_estacoes.csv: {sha}')
    return L


def baixar_pr(destino):
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaIoBaseDownload
    api = build('drive', 'v3', cache_discovery=False)

    def achar(pai, nome):
        r = api.files().list(q=f"'{pai}' in parents and name = '{nome}' and trashed = false", fields='files(id, name)',
                             supportsAllDrives=True, includeItemsFromAllDrives=True).execute().get('files', [])
        if len(r) != 1:
            raise SystemExit(f'❌ achei {len(r)} "{nome}" na pasta "SAB INMET"; confira se entrou com a conta do Colab.')
        return r[0]['id']
    with open(destino, 'wb') as f:
        d = MediaIoBaseDownload(f, api.files().get_media(fileId=achar(achar(PASTA_SAB_INMET, 'brdwgd'), 'pr.npz')),
                                chunksize=64 * 1024 * 1024)
        pronto = False
        while not pronto:
            _, pronto = d.next_chunk(num_retries=3)
    h = hashlib.sha256()
    with open(destino, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    if h.hexdigest() != SHA_PR:
        raise SystemExit('❌ o pr.npz baixado não tem o SHA-256 da leitura de 21/12; parei.')


def main():
    import ee
    from google.colab import auth, drive
    drive.mount('/content/drive')
    auth.authenticate_user()
    ee.Authenticate()
    ee.Initialize(project=PROJETO)
    os.makedirs(SAIDA, exist_ok=True)
    redes, n_partes = cadastro_das_partes(PARTES)
    print(f'{len(redes)} estações no cadastro das redes ({n_partes} partes)')
    tmp = '/content/pr.npz'
    baixar_pr(tmp)
    br = postos_brdwgd(tmp)
    os.remove(tmp)
    sem = sum(e['alt'] is None for e in br)
    print(f'{len(br)} postos do BR-DWGD, {sem} sem altitude')
    if (len(br), sem) != (POSTOS_PR, SEM_ALTITUDE_PR):
        raise SystemExit(f'❌ esperava {POSTOS_PR} postos e {SEM_ALTITUDE_PR} sem altitude; parei.')
    cam_pontos = f'{SAIDA}/pontos_srtm.json'
    pontos = {}
    if os.path.isfile(cam_pontos):
        with open(cam_pontos, encoding='utf-8') as f:
            pontos = json.load(f)

    def guardar():
        with open(cam_pontos + '.parte', 'w', encoding='utf-8') as f:
            json.dump(pontos, f)
        os.replace(cam_pontos + '.parte', cam_pontos)
    ler_srtm(redes + br, pontos, consulta_ee(ee), guardar)
    confere_vazios(redes + br, pontos, guardar)
    linhas = [linha(e, pontos) for e in redes + br]
    sha = escrever(linhas, f'{SAIDA}/ALTITUDE_SRTM_estacoes.csv')
    print('\n'.join(resumo(linhas, sha, n_partes, sorteio_terminou(RESULTADO_SORTEIO))))
    print(f'Pasta: {SAIDA}')


if __name__ == '__main__':
    main()
