# Registro. Os identificadores dos arquivos do Drive foram retirados (o repositório é público).
# SAB: confere a localização de TODAS as estações do Cemaden e da BSRN (pasta SAB INMET) e o município dos postos da ANA.
# Versão 2: não pede login nem permissão do Drive; baixa pelos links da própria pasta.
# Só lê. Grava um resultado novo no Colab e baixa para o computador. Não mexe no SAB, no Drive nem no GitHub.
import csv, glob, io, math, os, re, shutil, subprocess, sys, unicodedata, urllib.request, zipfile
csv.field_size_limit(2**31 - 1)
SAIDA = '/content/SAB_LOCALIZACAO_ESTACOES.csv'
PASTA = 'ID_RETIRADO_DO_REPOSITORIO_PUBLICO'     # SAB INMET
CEMADEN = [                                       # nome curto, link do arquivo, tamanho (MB), estações esperadas
    ('752e7c', 'ID_RETIRADO_DO_REPOSITORIO_PUBLICO', 0.02, 10),
    ('c86977', 'ID_RETIRADO_DO_REPOSITORIO_PUBLICO', 114, 74),
    ('9a5b3a', 'ID_RETIRADO_DO_REPOSITORIO_PUBLICO', 194, 104),
    ('14a44b', 'ID_RETIRADO_DO_REPOSITORIO_PUBLICO', 200, 136),
    ('8d50dc', 'ID_RETIRADO_DO_REPOSITORIO_PUBLICO', 300, 441),
    ('10de04', 'ID_RETIRADO_DO_REPOSITORIO_PUBLICO', 2346, 5044)]   # o ebb073 traz as mesmas 5.044 estações: não precisa
BSRN = [('SMS', 'ID_RETIRADO_DO_REPOSITORIO_PUBLICO', 83), ('PTR', 'ID_RETIRADO_DO_REPOSITORIO_PUBLICO', 85), ('FLO', 'ID_RETIRADO_DO_REPOSITORIO_PUBLICO', 157)]


def limpo(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', str(t or '').upper()) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^A-Z0-9]+', ' ', t).strip()


def numero(t):
    try:
        v = float(str(t).strip().strip('"').replace(',', '.'))
        return v if math.isfinite(v) else None
    except ValueError:
        return None


def acha(colunas, *nomes):
    """A primeira coluna cujo nome, sem acento nem sinal, é um dos pedidos."""
    n = {re.sub(r'[^a-z0-9]', '', limpo(c).lower()): c for c in reversed(colunas)}
    return next((n[x] for x in nomes if x in n), None)


def separador(linha):
    return max(';|,\t', key=linha.count)


# ---------- mapa de municípios do IBGE ----------
class Mapa:
    def __init__(self, base):
        import shapefile
        from shapely.geometry import shape
        from shapely.strtree import STRtree
        r = shapefile.Reader(base, encoding='utf-8')
        self.reg = [x.as_dict() for x in r.records()]
        self.geo = [shape(s.__geo_interface__) for s in r.shapes()]
        self.arv = STRtree(self.geo)
        self.por = {}
        for i, x in enumerate(self.reg):
            self.por[(limpo(x['NM_MUN']), x['SIGLA_UF'])] = i
            self.por[str(x['CD_MUN'])] = i
        self.uf = {limpo(x['NM_UF']): x['SIGLA_UF'] for x in self.reg}
        self.uf.update({x['SIGLA_UF']: x['SIGLA_UF'] for x in self.reg})

    def km(self, i, lon, lat):
        from shapely.geometry import Point
        from shapely.ops import nearest_points
        p = Point(lon, lat)
        if self.geo[i].covers(p):
            return 0.0
        a = nearest_points(self.geo[i], p)[0]
        return math.hypot((a.x - lon) * math.cos(math.radians(lat)) * 111.32, (a.y - lat) * 110.9)

    def confere(self, e):
        from shapely.geometry import Point
        lat, lon = e['lat'], e['lon']
        if lat is None or lon is None or (lat == 0 and lon == 0):
            return {**e, 'resultado': 'SEM COORDENADA'}
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            return {**e, 'resultado': 'COORDENADA IMPOSSÍVEL'}
        p = Point(lon, lat)
        dentro = [int(i) for i in self.arv.query(p) if self.geo[int(i)].covers(p)]
        i = dentro[0] if dentro else int(self.arv.nearest(p))
        fora = 0.0 if dentro else self.km(i, lon, lat)
        uf = self.uf.get(limpo(e['uf']), '')
        j = self.por.get(str(e['mun_cod'])) if e.get('mun_cod') else None
        if j is None and e['municipio'] and uf:
            j = self.por.get((limpo(e['municipio']), uf))
        jc = self.por.get(e['codigo'][:7]) if e['rede'] == 'Cemaden' else None
        j = jc if j is None else j
        d = self.km(j, lon, lat) if j is not None else None
        r = {**e, 'uf_ponto': self.reg[i]['SIGLA_UF'] if dentro else 'fora do Brasil', 'municipio_ponto': self.reg[i]['NM_MUN'] if dentro else '',
             'km_fora_do_brasil': round(fora, 1), 'km_do_municipio_declarado': '' if d is None else round(d, 1),
             'municipio_do_codigo': '' if jc is None else f"{self.reg[jc]['NM_MUN']}/{self.reg[jc]['SIGLA_UF']}"}
        if fora > 10:
            s = 'FORA DO BRASIL'
        elif d is not None:
            s = 'certo' if d == 0 else 'perto (até 10 km)' if d <= 10 else 'LONGE DO MUNICÍPIO (mais de 10 km)'
        elif uf and dentro and uf != self.reg[i]['SIGLA_UF']:
            s = 'OUTRO ESTADO (município não reconhecido)'
        elif uf:
            s = 'estado certo (município não reconhecido)'
        else:
            s = 'no Brasil (arquivo não diz o estado)'
        return {**r, 'resultado': s}


def estacao(rede, codigo, nome, municipio, uf, lat, lon, mun_cod='', arquivo=''):
    return dict(rede=rede, codigo=str(codigo).strip().strip('"'), nome=str(nome or '').strip(), municipio=str(municipio or '').strip().strip('"'),
                uf=str(uf or '').strip().strip('"'), lat=numero(lat), lon=numero(lon), mun_cod=mun_cod, arquivo=arquivo)


# ---------- Cemaden ----------
def ficha(f):
    """Lê "// Latitude: -9.19" e os outros dados dos comentários do começo do arquivo."""
    achado = {}
    for _ in range(40):
        linha = f.readline()
        if not linha.startswith(b'//'):
            break
        try:
            linha = linha.decode('utf-8')
        except UnicodeDecodeError:
            linha = linha.decode('latin-1')
        chave, _, valor = linha[2:].partition(':')
        achado.setdefault(limpo(chave), valor.strip())
    return dict(cod=achado.get('CODIGO DA ESTACAO', ''), nome=achado.get('NOME DA ESTACAO', ''), mun=achado.get('MUNICIPIO', ''),
                uf=achado.get('ESTADO', ''), lat=achado.get('LATITUDE', ''), lon=achado.get('LONGITUDE', ''))


def cemaden(cam, avisos):
    import pyarrow as pa, pyarrow.csv as pv
    out = {}
    nome_zip = os.path.basename(cam)
    with zipfile.ZipFile(cam) as z:
        for i in (x for x in z.infolist() if not x.is_dir()):
            with z.open(i) as f:
                bruto = f.readline()
                if bruto.lstrip(b'\xef\xbb\xbf').startswith(b'//'):        # arquivo por estação: os dados dela estão nos comentários do começo
                    x = ficha(f)
                    if x['lat'] and x['lon']:
                        out[(x['cod'], x['lat'], x['lon'])] = x
                    else:
                        avisos.append(f'{nome_zip} / {i.filename}: comentários sem coordenada')
                    continue
                bruto += f.readline()
            try:
                cab, *resto = bruto.decode('utf-8-sig').splitlines()
            except UnicodeDecodeError:
                cab, *resto = bruto.decode('latin-1').splitlines()
            sep = separador(cab)
            cols = [c.strip().strip('"') for c in cab.split(sep)]
            q = dict(cod=acha(cols, 'codestacao', 'codigoestacao', 'codigo'), nome=acha(cols, 'nomeestacao', 'nome', 'estacao'),
                     mun=acha(cols, 'municipio', 'cidade'), uf=acha(cols, 'uf', 'estado'), lat=acha(cols, 'latitude', 'lat'), lon=acha(cols, 'longitude', 'lon', 'long'))
            if not (q['cod'] and q['lat'] and q['lon']):
                avisos.append(f'{nome_zip} / {i.filename}: sem coordenada nas colunas {cols}')
                continue
            usa = list(dict.fromkeys(c for c in q.values() if c))
            pega = lambda x: {k: x.get(c, '') if c else '' for k, c in q.items()}
            if not i.filename.lower().endswith('.csv'):           # um arquivo por estação: basta a primeira linha
                if resto:
                    x = pega(dict(zip(cols, resto[0].split(sep))))
                    out[(x['cod'], x['lat'], x['lon'])] = x
                continue
            with z.open(i) as f:
                leitor = pv.open_csv(f, read_options=pv.ReadOptions(block_size=1 << 26, column_names=cols, skip_rows=1),
                                     parse_options=pv.ParseOptions(delimiter=sep, invalid_row_handler=lambda linha: 'skip'),
                                     convert_options=pv.ConvertOptions(include_columns=usa, column_types={c: pa.string() for c in usa}))
                lido, marco = 0, 0
                for bloco in leitor:
                    for x in pa.Table.from_batches([bloco]).group_by(usa).aggregate([]).to_pylist():
                        x = pega(x)
                        out[(x['cod'], x['lat'], x['lon'])] = x
                    lido += bloco.num_rows
                    if lido - marco >= 100_000_000:
                        marco = lido
                        print(f'   {lido / 1e6:.0f} milhões de linhas, {len({k[0] for k in out})} estações', flush=True)
    est = [estacao('Cemaden', x['cod'], x['nome'], x['mun'], x['uf'], x['lat'], x['lon'], arquivo=nome_zip) for x in out.values()]
    rep = len(est) - len({e['codigo'] for e in est})
    if rep:
        avisos.append(f'{nome_zip}: {rep} coordenada(s) a mais: há estação com mais de uma coordenada no tempo')
    return est


# ---------- BSRN ----------
def bsrn(cam, codigo, avisos):
    """Procura LATITUDE e LONGITUDE no começo dos arquivos do ZIP; mostra só o cabeçalho se não achar."""
    achou, comeco = {}, ''
    with zipfile.ZipFile(cam) as z:
        for i in [x for x in z.infolist() if not x.is_dir()][:40]:
            texto = z.open(i).read(20000).decode('utf-8', 'replace')
            comeco = comeco or f'{i.filename}: {texto[:500]!r}'
            a, b = (re.search(p + r'[^\d\-\n]{0,12}(-?\d+(?:\.\d+)?)', texto, re.I) for p in ('latitude', 'longitude'))
            if a and b:
                achou.setdefault((a[1], b[1]), i.filename)
    if not achou:
        avisos.append(f'BSRN {codigo}: sem latitude no começo dos arquivos. {comeco}')
    return [estacao('BSRN', codigo, '', '', '', a, b, arquivo=n) for (a, b), n in achou.items()]


# ---------- inventário da ANA ----------
def tabela_mdb(mdb, nome):
    r = subprocess.run(['mdb-export', '-b', 'strip', mdb, nome], capture_output=True)
    if r.returncode:
        raise RuntimeError(r.stderr.decode('utf-8', 'replace')[:200])
    return list(csv.DictReader(io.StringIO(r.stdout.decode('utf-8', 'replace'))))


def liga_municipios(linhas, municipios, ufs, avisos):
    """Junta estação e município; diz as colunas que usou."""
    ce, cm = list(linhas[0]), list(municipios[0])
    liga, cod = acha(ce, 'municipiocodigo', 'codigomunicipio', 'municipio'), acha(cm, 'codigo', 'municipiocodigo')
    nome, ibge, est = acha(cm, 'nome', 'municipio'), acha(cm, 'codigoibge', 'ibge'), acha(cm, 'estadocodigo', 'codigoestado')
    print('ANA, colunas usadas:', dict(estação=liga, município=cod, nome=nome, ibge=ibge, estado=est))
    if not (liga and cod and nome):
        avisos.append(f'ANA: não achei a ligação com o município. Estacao: {ce}; Municipio: {cm}')
        return {}
    sigla = {}
    if ufs:
        cu = list(ufs[0])
        a, b = acha(cu, 'codigo'), acha(cu, 'sigla', 'nome')
        sigla = {x[a]: x[b] for x in ufs} if a and b else {}
    mun = {x[cod]: (x[nome], sigla.get(x.get(est, ''), ''), (x.get(ibge) or '') if ibge else '') for x in municipios}
    return {id(x): mun.get(x.get(liga), ('', '', '')) for x in linhas}


def ana(arq, avisos):
    os.makedirs('/content/inv_ana', exist_ok=True)
    with zipfile.ZipFile(arq) as z:
        z.extractall('/content/inv_ana')
    mdb = [p for p in glob.glob('/content/inv_ana/**/*', recursive=True) if p.lower().endswith(('.mdb', '.accdb'))][0]
    if not shutil.which('mdb-export'):
        subprocess.run('apt-get -qq update && apt-get -qq install -y mdbtools', shell=True, check=True)
    nomes = [n for n in subprocess.run(['mdb-tables', '-1', mdb], capture_output=True, text=True, check=True).stdout.split('\n') if n]
    t = {n.lower(): n for n in nomes}
    if 'estacao' not in t or 'municipio' not in t:
        avisos.append(f'ANA: tabelas {nomes}')
        return []
    linhas = tabela_mdb(mdb, t['estacao'])
    mun = liga_municipios(linhas, tabela_mdb(mdb, t['municipio']), tabela_mdb(mdb, t['estado']) if 'estado' in t else [], avisos)
    nossas = set()
    base = 'https://raw.githubusercontent.com/adaojunior0909-85/sab-pedidos/a108bc4/pesquisa/resultados_d39/admissao_20261222T105857Z.csv'
    for x in csv.DictReader(io.StringIO(urllib.request.urlopen(base, timeout=120).read().decode('utf-8'))):
        if x['rede'].startswith('ANA') and x['estação'].isdigit():
            nossas.add((int(x['estação']), x['rede'], x['latitude'], x['longitude']))
    inv = {int(x['Codigo']): x for x in linhas if (x.get('Codigo') or '').strip().isdigit()}
    est = []
    for c, rede, lat, lon in sorted(nossas):
        x = inv.get(c)
        m = mun.get(id(x), ('', '', '')) if x else ('', '', '')
        est.append(estacao(rede, c, x.get('Nome', '') if x else 'fora do inventário', m[0], m[1], lat, lon, re.sub(r'\D', '', m[2])))
    return est


# ---------- principal ----------
def grava(res, saida):
    campos = ['rede', 'codigo', 'nome', 'municipio', 'uf', 'lat', 'lon', 'uf_ponto', 'municipio_ponto', 'km_fora_do_brasil', 'km_do_municipio_declarado', 'municipio_do_codigo', 'resultado', 'arquivo']
    with open(saida, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, campos, delimiter=';', extrasaction='ignore', restval='')
        w.writeheader()
        w.writerows(res)


def resumo(res, avisos):
    print('\n=== RESULTADO (me mande daqui para baixo) ===')
    for rede in dict.fromkeys(e['rede'] for e in res):
        q = [e for e in res if e['rede'] == rede]
        cont = {}
        for e in q:
            cont[e['resultado']] = cont.get(e['resultado'], 0) + 1
        print(f"{rede}: {len({e['codigo'] for e in q})} estações, {len(q)} coordenadas | " + '; '.join(f'{k}: {v}' for k, v in sorted(cont.items(), key=lambda x: -x[1])))
    print('avisos:', len(avisos))
    for a in avisos[:15]:
        print(' -', a[:600])


def baixa(ident, destino):
    import gdown
    try:
        gdown.download(id=ident, output=destino, quiet=False)
    except Exception as e:
        raise RuntimeError(f'o link do Drive não baixou: {e!r}'[:300])
    if not os.path.exists(destino) or not zipfile.is_zipfile(destino):
        raise RuntimeError('o link do Drive não entregou um ZIP (pode ser limite de downloads do dia: tente mais tarde)')
    return destino


def inventario():
    """1º /content; 2º a pasta SAB INMET; 3º pede o arquivo do computador."""
    tem = lambda: sorted(p for p in glob.glob('/content/*nventario*.zip') if zipfile.is_zipfile(p))
    if tem():
        return tem()[-1]
    try:
        pag = urllib.request.urlopen(urllib.request.Request(f'https://drive.google.com/embeddedfolderview?id={PASTA}', headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read().decode('utf-8', 'replace')
        m = re.search(r'/file/d/([\w-]+)/(?:(?!/file/d/).)*?>\s*Inventario[^<]*\.zip', pag, re.S)
        if m:
            return baixa(m[1], '/content/Inventario_da_pasta.zip')
    except Exception as e:
        print('não li o inventário pela pasta:', repr(e)[:150])
    print('\nEscolha o Inventario29_12_2026.zip no computador. Se cancelar, só a parte da ANA é pulada.')
    from google.colab import files
    files.upload()
    return tem()[-1] if tem() else None


def principal():
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '-U', 'gdown'], check=True)
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'pyshp', 'shapely>=2', 'pyarrow'], check=True)
    res, avisos = [], []
    inv = inventario()                               # primeiro, para você não precisar ficar esperando
    if not os.path.exists('/content/mun/BR_Municipios_2024.shp'):
        print('baixando o mapa de municípios do IBGE (208 MB)...', flush=True)
        urllib.request.urlretrieve('https://geoftp.ibge.gov.br/organizacao_do_territorio/malhas_territoriais/malhas_municipais/municipio_2024/Brasil/BR_Municipios_2024.zip', '/content/mun.zip')
        with zipfile.ZipFile('/content/mun.zip') as z:
            z.extractall('/content/mun')
    mapa = Mapa('/content/mun/BR_Municipios_2024')

    def parte(nome, faz):
        print(f'\n{nome}...', flush=True)
        antes = len(res)
        try:
            res.extend([mapa.confere(e) for e in faz()])
        except Exception as e:                       # uma parte com problema não derruba as outras
            avisos.append(f'{nome}: NÃO TERMINOU: {e!r}')
            print('❌', repr(e)[:300])
        grava(res, SAIDA)
        return len({e['codigo'] for e in res[antes:]})

    def do_link(ident, nome, le):
        cam = f'/content/{nome}.zip'
        try:
            return le(baixa(ident, cam))
        finally:
            if os.path.exists(cam):                  # apaga só a cópia do Colab
                os.remove(cam)

    if inv:
        parte('ANA (inventário)', lambda: ana(inv, avisos))
    for cod, ident, mb in BSRN:
        parte(f'BSRN {cod} ({mb} MB)', lambda: do_link(ident, 'bsrn_' + cod, lambda c: bsrn(c, cod, avisos)))
    for cod, ident, mb, espera in CEMADEN:
        n = parte(f'Cemaden {cod} ({mb} MB)', lambda: do_link(ident, 'PED_Cemaden_' + cod, lambda c: cemaden(c, avisos)))
        print(f'{"✅" if n == espera else "❌"} {n} de {espera} estações')
        if n != espera:
            avisos.append(f'Cemaden {cod}: {n} estações, esperadas {espera}')
    troca = [e for e in res if e.get('municipio_do_codigo') and e['municipio'] and limpo(e['municipio']) != limpo(e['municipio_do_codigo'][:-3])]
    if troca:
        avisos.append(f'Cemaden: {len(troca)} coordenada(s) com nome de município diferente do município do código (coluna municipio_do_codigo)')
    grava(res, SAIDA)
    resumo(res, avisos)
    print('✅ lista completa, com todas as estações:', SAIDA)
    from google.colab import files
    files.download(SAIDA)


if __name__ == '__main__' and os.path.isdir('/content'):
    principal()
