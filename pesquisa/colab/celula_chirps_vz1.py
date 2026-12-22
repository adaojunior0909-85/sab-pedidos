# SAB_V2 / D39: baixar o CHIRPS v2 diário e as listas mensais de estações do CHIRPS (VZ-1), com o SHA-256 de cada arquivo
# Célula única do Colab, item (10) do "pode" do responsável de 21/12/2026 23:18:49 UTC: "escrever o passo a passo ou a
# célula do Colab para eu baixar o CHIRPS e as listas da VZ-1, com o SHA-256 no fim." Quem roda é o responsável.
#
# Protocolo (pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md, Emenda dos limites, item 3): PS-1 (l.614), CHIRPS v2 diário de
# 01/01/1981 até a última imagem lida; VZ-1 (l.615), as listas mensais do CHC do mesmo período, baixadas antes do primeiro
# disparo e registradas com o SHA-256; "mês sem lista legível conta como marcado".
#
# O que faz:
#  1. listas: baixa todos os global.stationsUsed.AAAA.MM.csv e extra.stationsUsed.AAAA.MM.csv (1981 em diante) da página
#     pública do CHC e guarda como vieram em MyDrive/SAB_CHIRPS/listas;
#  2. diário: baixa um arquivo anual global de 0,05° por vez para o disco do Colab, calcula o SHA-256 do arquivo original,
#     recorta a janela do SAB com folga de 0,5°, confere o recorte contra o original (valores iguais, dia a dia), guarda só
#     o recorte em MyDrive/SAB_CHIRPS/diario_p05_recorte e apaga o original;
#  3. imprime o RESUMO e grava MyDrive/SAB_CHIRPS/MANIFESTO_CHIRPS.csv (endereço, bytes e SHA-256 de cada arquivo).
# Pode rodar de novo: o que já está no Drive e no manifesto não é baixado outra vez. ⚠ São centenas de listas e mais de 40
# arquivos anuais globais; o tamanho e o tempo não foram medidos. Rode primeiro com BAIXAR = ('listas',), veja o espaço livre
# do seu Drive e depois rode com BAIXAR = ('listas', 'diario').
#
# Leituras declaradas (⚠):
#  - a PS-1 vai até a última imagem do UCSB-CHG/CHIRPS/DAILY no Earth Engine, lida antes do primeiro disparo; esta célula não a
#    lê (o arquivo vem do CHC), e a última data daqui não a substitui;
#  - o recorte guarda o valor original em float32, sem arredondar; −9999 é ausência, como no original;
#  - os dois anos mais recentes ainda mudam: se o tamanho no site mudar, o ano é baixado de novo, o recorte antigo fica guardado
#    e o manifesto guarda as duas linhas; mudança de conteúdo com o mesmo tamanho não é percebida;
#  - o arquivo global original não fica guardado, só o recorte; o SHA-256 dele só se confere baixando de novo;
#  - um pedido por vez, com pausa. Se o site recusar (401, 403 ou 429), a célula para e diz; não tenta outro caminho.
#  - ⚠ o data.chc.ucsb.edu já recusou a leitura automática (robots; RASCUNHO_LIMITES_S3_D39.md l.445 e D41 l.126; regra 4).
#    A célula lê primeiro o robots.txt e para se ele não permitir estas pastas; não tenta outro caminho. Se ela parar aí, os
#    mesmos arquivos podem ser baixados por você no navegador, ou com autorização do CHC. O formato das listas e a pasta do
#    diário não foram abertos antes: a célula para se não achar os arquivos esperados.
# Não usa o Earth Engine, não grava nada fora de MyDrive/SAB_CHIRPS. Licença do CHIRPS v2: domínio público (CC0).

import csv, datetime, hashlib, os, re, subprocess, sys, time
import urllib.error, urllib.parse, urllib.request, urllib.robotparser

BAIXAR = ('listas',)                             # primeiro só as listas; depois ('listas', 'diario')
BASE = 'https://data.chc.ucsb.edu/products/CHIRPS-2.0/'
PASTA_LISTAS = BASE + 'diagnostics/list_of_stations_used/monthly/'
PASTA_DIARIO = BASE + 'global_daily/netcdf/p05/'
SAIDA = '/content/drive/MyDrive/SAB_CHIRPS'
TRAB = '/content/chirps_tmp'
ANO_INICIAL = 1981                               # PS-1
FOLGA = 0.5
JANELA = (-74.0 - FOLGA, -28.8 + FOLGA, -33.8 - FOLGA, 5.3 + FOLGA)     # oeste, leste, sul, norte (grade 452 × 391)
PAUSA = 1.0                                      # segundos entre pedidos
CAMPOS = ('tipo', 'arquivo', 'endereço', 'bytes_do_original', 'sha256_do_original', 'arquivo_no_drive',
          'bytes_no_drive', 'sha256_no_drive', 'conteúdo', 'baixado_em_utc')


def agora():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')


def sha256(cam):
    h = hashlib.sha256()
    with open(cam, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def abrir(url):
    """Um pedido, com até 4 tentativas; recusa do site (401, 403, 429) ou página que não existe (404) não se repete."""
    for k in range(4):
        try:
            return urllib.request.urlopen(urllib.request.Request(url), timeout=120)
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 429):
                raise SystemExit(f'❌ o site do CHIRPS recusou o pedido (HTTP {e.code}) em {url}. Parei; o que já foi '
                                 'baixado está guardado. Cole esta mensagem na conversa.')
            if e.code == 404 or k == 3:
                raise
        except OSError:
            if k == 3:
                raise
        time.sleep(10 * (k + 1))


def confere_robots():
    """Regra 4: lê o robots.txt do site e para se ele não permitir as duas pastas."""
    rp = urllib.robotparser.RobotFileParser()
    try:
        with abrir(urllib.parse.urljoin(PASTA_LISTAS, '/robots.txt')) as r:
            rp.parse(r.read().decode('utf-8-sig', 'replace').splitlines())
    except urllib.error.HTTPError as e:
        if e.code == 404:                                            # sem robots.txt: nada proibido
            return
        raise
    exemplos = (PASTA_LISTAS, PASTA_DIARIO, PASTA_LISTAS + 'global.stationsUsed.1981.01.csv',
                PASTA_DIARIO + 'chirps-v2.0.1981.days_p05.nc')
    fora = [u for u in exemplos if not rp.can_fetch('Python-urllib', u)]
    if fora:
        raise SystemExit(f'❌ o robots.txt do site não permite leitura automática de {fora}; nada foi baixado (regra 4). '
                         'Cole esta mensagem na conversa.')


def nomes_da_pasta(url, padrao):
    with abrir(url) as r:
        texto = r.read().decode('utf-8', 'replace')
    return sorted(set(re.findall(padrao, texto)))


def baixar(url, destino):
    """Baixa para destino.parte, confere o tamanho e só então dá o nome final. Devolve (bytes, SHA-256)."""
    for k in range(4):
        h, n = hashlib.sha256(), 0
        try:
            with abrir(url) as r, open(destino + '.parte', 'wb') as f:
                esperado = r.headers.get('Content-Length')
                for b in iter(lambda: r.read(1 << 22), b''):
                    f.write(b)
                    h.update(b)
                    n += len(b)
            if n == 0 or (esperado is not None and n != int(esperado)):
                raise OSError(f'veio com {n} bytes, esperado {esperado}')
            os.replace(destino + '.parte', destino)
            time.sleep(PAUSA)
            return n, h.hexdigest()
        except urllib.error.HTTPError:
            raise
        except OSError as e:
            if k == 3:
                raise
            print(f'   tentando de novo ({type(e).__name__}: {e})')
            time.sleep(10 * (k + 1))


def tamanho_no_site(url):
    req = urllib.request.Request(url, method='HEAD')
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            v = r.headers.get('Content-Length')
            return int(v) if v else None
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 429):
            raise SystemExit(f'❌ o site do CHIRPS recusou o pedido (HTTP {e.code}) em {url}. Parei.')
        return None
    except OSError:
        return None


def ler_manifesto(saida):
    cam = f'{saida}/MANIFESTO_CHIRPS.csv'
    if not os.path.isfile(cam):
        return []
    with open(cam, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def gravar_manifesto(saida, linhas):
    cam = f'{saida}/MANIFESTO_CHIRPS.csv'
    with open(cam + '.parte', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, CAMPOS)
        w.writeheader()
        w.writerows(linhas)
    os.replace(cam + '.parte', cam)


def feito(linhas, saida, nome):
    """A última linha do arquivo no manifesto, se a cópia do Drive ainda tem o tamanho registrado."""
    for x in reversed(linhas):
        if x['arquivo'] == nome:
            cam = f"{saida}/{x['arquivo_no_drive']}"
            return x if os.path.isfile(cam) and os.path.getsize(cam) == int(x['bytes_no_drive']) else None
    return None


# ---------------------------------------------------------------------------------------------- listas (VZ-1)
def resumo_da_lista(cam):
    """Colunas de latitude e longitude pelo cabeçalho; conta as linhas lidas e as da janela do SAB. Não lida: motivo."""
    with open(cam, encoding='utf-8-sig', errors='replace', newline='') as f:
        linhas = [x for x in csv.reader(f) if any(c.strip() for c in x)]
    if len(linhas) < 2:
        return 'NÃO LEGÍVEL: menos de 2 linhas', False
    cab = [c.strip().lower() for c in linhas[0]]
    la = [i for i, c in enumerate(cab) if c in ('lat', 'latitude', 'y')]
    lo = [i for i, c in enumerate(cab) if c in ('lon', 'long', 'longitude', 'x')]
    if len(la) != 1 or len(lo) != 1:
        return f'NÃO LEGÍVEL: cabeçalho {linhas[0][:8]}', False
    n = dentro = ruins = 0
    for x in linhas[1:]:
        try:
            a, b = float(x[la[0]]), float(x[lo[0]])
            if not (-90 <= a <= 90 and -360 <= b <= 360):
                raise ValueError
        except (ValueError, IndexError):
            ruins += 1
            continue
        n += 1
        dentro += JANELA[2] <= a <= JANELA[3] and JANELA[0] <= b <= JANELA[1]
    if not n:
        return f'NÃO LEGÍVEL: nenhuma linha com coordenada; colunas {linhas[0][:8]}', False
    return f'{n} estações, {dentro} na janela do SAB, {ruins} linhas não lidas; colunas {linhas[0][:8]}', True


def baixar_listas(saida, linhas):
    os.makedirs(f'{saida}/listas', exist_ok=True)
    nomes = nomes_da_pasta(PASTA_LISTAS, r'(?:global|extra)\.stationsUsed\.\d{4}\.\d{2}\.csv')
    nomes = [n for n in nomes if int(n.split('.')[2]) >= ANO_INICIAL]
    if not nomes:
        raise SystemExit('❌ a pasta das listas não mostrou nenhum global.stationsUsed.AAAA.MM.csv; nada foi baixado dela.')
    print(f'{len(nomes)} listas na pasta do CHC')
    for k, nome in enumerate(nomes, 1):
        if feito(linhas, saida, nome):
            continue
        destino = f'{saida}/listas/{nome}'
        n, h = baixar(PASTA_LISTAS + nome, destino)
        texto, _ = resumo_da_lista(destino)
        linhas.append(dict(zip(CAMPOS, ('lista', nome, PASTA_LISTAS + nome, n, h, f'listas/{nome}', n, h, texto, agora()))))
        if k % 25 == 0 or k == len(nomes):
            gravar_manifesto(saida, linhas)
            print(f'   listas: {k} de {len(nomes)}')
    gravar_manifesto(saida, linhas)


# ---------------------------------------------------------------------------------------------- diário (PS-1)
def recortar(origem, destino, ano):
    """Recorta a janela, sem mudar valores, e confere o recorte relido contra o original, dia a dia."""
    import netCDF4
    import numpy as np
    with netCDF4.Dataset(origem) as e:
        e.set_auto_maskandscale(False)
        v = e.variables['precip']
        if v.dimensions != ('time', 'latitude', 'longitude'):
            raise SystemExit(f'❌ {os.path.basename(origem)}: dimensões {v.dimensions}, não as esperadas; parei.')
        la, lo = e.variables['latitude'][:], e.variables['longitude'][:]
        t = e.variables['time']
        i = np.where((la >= JANELA[2]) & (la <= JANELA[3]))[0]
        j = np.where((lo >= JANELA[0]) & (lo <= JANELA[1]))[0]
        if not len(i) or not len(j) or (np.diff(i) != 1).any() or (np.diff(j) != 1).any():
            raise SystemExit(f'❌ {os.path.basename(origem)}: a janela do SAB não está na grade; parei.')
        si, sj = slice(int(i[0]), int(i[-1]) + 1), slice(int(j[0]), int(j[-1]) + 1)
        dias = [d.strftime('%Y-%m-%d') for d in netCDF4.num2date(t[:], t.units, getattr(t, 'calendar', 'standard'))]
        esperado = [(datetime.date(ano, 1, 1) + datetime.timedelta(k)).isoformat() for k in range(len(dias))]
        if not dias or dias != esperado or not dias[-1].startswith(str(ano)):
            raise SystemExit(f'❌ {os.path.basename(origem)}: dias fora de ordem, repetidos ou faltando no começo; parei.')
        falta = v.getncattr('_FillValue') if '_FillValue' in v.ncattrs() else None
        with netCDF4.Dataset(destino + '.parte', 'w', format='NETCDF4') as s:
            s.setncatts({'titulo': 'CHIRPS v2 diário, recorte da janela do SAB', 'origem': PASTA_DIARIO
                         + os.path.basename(origem), 'recorte': 'valores iguais aos do original, sem arredondar'})
            s.createDimension('time', len(dias))
            s.createDimension('latitude', len(i))
            s.createDimension('longitude', len(j))
            for nome, dado, un in (('latitude', la[si], 'degrees_north'), ('longitude', lo[sj], 'degrees_east')):
                x = s.createVariable(nome, dado.dtype, (nome,))
                x[:] = dado
                x.units = un
            x = s.createVariable('time', 'i4', ('time',))
            x.units, x.calendar = f'days since {ano}-01-01', 'standard'
            x[:] = np.arange(len(dias))
            p = s.createVariable('precip', v.dtype, ('time', 'latitude', 'longitude'), zlib=True, complevel=4,
                                 shuffle=True, chunksizes=(1, len(i), len(j)), fill_value=falta)
            p.units = getattr(v, 'units', 'mm/day')
            p.set_auto_maskandscale(False)
            somas = []
            for k in range(len(dias)):
                bloco = np.asarray(v[k, si, sj])
                p[k] = bloco
                somas.append(hashlib.sha256(bloco.tobytes()).digest())
    with netCDF4.Dataset(destino + '.parte') as s:                  # relê do disco e compara com o original
        s.set_auto_maskandscale(False)
        q = s.variables['precip']
        for k, h in enumerate(somas):
            if hashlib.sha256(np.asarray(q[k]).tobytes()).digest() != h:
                raise SystemExit(f'❌ o recorte do dia {dias[k]} saiu diferente do original; parei.')
    os.replace(destino + '.parte', destino)
    return dias[0], dias[-1], len(dias), (len(i), len(j))


def copiar(origem, destino):
    """Cópia para o Drive, conferida pelo SHA-256 relido."""
    h = hashlib.sha256()
    with open(origem, 'rb') as a, open(destino + '.parte', 'wb') as b:
        for x in iter(lambda: a.read(1 << 22), b''):
            b.write(x)
            h.update(x)
    if sha256(destino + '.parte') != h.hexdigest():
        raise SystemExit(f'❌ a cópia de {os.path.basename(destino)} no Drive saiu diferente; parei. Rode de novo.')
    os.replace(destino + '.parte', destino)
    return os.path.getsize(destino), h.hexdigest()


def baixar_diario(saida, linhas):
    os.makedirs(f'{saida}/diario_p05_recorte', exist_ok=True)
    os.makedirs(TRAB, exist_ok=True)
    nomes = nomes_da_pasta(PASTA_DIARIO, r'chirps-v2\.0\.\d{4}\.days_p05\.nc')
    nomes = [n for n in nomes if int(n.split('.')[2]) >= ANO_INICIAL]
    anos = [int(n.split('.')[2]) for n in nomes]
    if not anos or anos != list(range(ANO_INICIAL, anos[-1] + 1)):
        raise SystemExit(f'❌ a pasta do diário não mostrou um arquivo por ano desde {ANO_INICIAL} (achei {anos[:3]}...'
                         f'{anos[-3:]}); nada foi baixado dela.')
    print(f'{len(nomes)} anos do CHIRPS diário na pasta do CHC ({anos[0]} a {anos[-1]})')
    for ano, nome in zip(anos, nomes):
        velho = feito(linhas, saida, nome)
        if velho and ano < datetime.datetime.now(datetime.timezone.utc).year - 1:
            continue
        if velho:
            no_site = tamanho_no_site(PASTA_DIARIO + nome)
            if no_site is None:
                print(f'   ⚠ {ano}: não consegui conferir se o arquivo do site mudou; ficou o que já estava no Drive')
            if no_site in (None, int(velho['bytes_do_original'])):
                continue
        t0 = time.time()
        orig, rec = f'{TRAB}/{nome}', nome.replace('.days_p05.nc', '.dias_p05_SAB.nc')
        n, h = baixar(PASTA_DIARIO + nome, orig)
        d0, d1, nd, forma = recortar(orig, f'{TRAB}/{rec}', ano)
        if velho:                                                    # o ano corrente mudou: o recorte antigo fica guardado
            antigo = f"{saida}/{velho['arquivo_no_drive']}"
            guardado = (f"diario_p05_recorte/{rec[:-3]}_ate_{velho['conteúdo'].split(' a ')[1][:10]}_"
                        f"{velho['sha256_no_drive'][:8]}.nc")
            os.replace(antigo, f'{saida}/{guardado}')
            velho['arquivo_no_drive'] = guardado
            gravar_manifesto(saida, linhas)
        nb, hb = copiar(f'{TRAB}/{rec}', f'{saida}/diario_p05_recorte/{rec}')
        linhas.append(dict(zip(CAMPOS, ('diário', nome, PASTA_DIARIO + nome, n, h, f'diario_p05_recorte/{rec}', nb, hb,
                                        f'{d0} a {d1}; {nd} dias; {forma[0]} × {forma[1]} pixels', agora()))))
        gravar_manifesto(saida, linhas)
        os.remove(orig)
        os.remove(f'{TRAB}/{rec}')
        print(f'   {ano}: {nd} dias, {n / 1e6:.0f} MB no site, {nb / 1e6:.0f} MB no Drive, {time.time() - t0:.0f} s')


# ---------------------------------------------------------------------------------------------- resumo
def resumo(saida, linhas):
    ultimas = {x['arquivo']: x for x in linhas}
    li = sorted((x for x in ultimas.values() if x['tipo'] == 'lista'), key=lambda x: x['arquivo'])
    di = sorted((x for x in ultimas.values() if x['tipo'] == 'diário'), key=lambda x: x['arquivo'])
    print('\n================ RESUMO (cole esta parte na conversa) ================')
    print(f'CHIRPS v2; rodada terminada em {agora()} UTC')
    if di:
        tot = sum(int(x['bytes_no_drive']) for x in di)
        print(f"Diário 0,05°: {len(di)} anos; de {di[0]['conteúdo'].split(' a ')[0]} a "
              f"{di[-1]['conteúdo'].split(' a ')[1][:10]}; {tot / 1e9:.2f} GB no Drive")
        curtos = [x['arquivo'] for x in di[:-1]
                  if int(x['conteúdo'].split('; ')[1].split()[0]) != 365 + (int(x['arquivo'].split('.')[2]) % 4 == 0)]
        print(f'Anos incompletos antes do último: {curtos or "nenhum"}')
        for x in di:
            print(f"  {x['arquivo']}: {x['bytes_do_original']} bytes; SHA-256 {x['sha256_do_original']}; recorte "
                  f"{x['sha256_no_drive']}")
    if li:
        g = {tuple(x['arquivo'].split('.')[2:4]) for x in li if x['arquivo'].startswith('global')}
        e = {tuple(x['arquivo'].split('.')[2:4]) for x in li if x['arquivo'].startswith('extra')}
        fim = max(g | e)
        meses = [(f'{a}', f'{m:02d}') for a in range(ANO_INICIAL, int(fim[0]) + 1) for m in range(1, 13)
                 if (f'{a}', f'{m:02d}') <= fim]
        ruins = [x['arquivo'] for x in li if 'NÃO LEGÍVEL' in x['conteúdo']]
        print(f"Listas da VZ-1: {len(li)} arquivos (global {len(g)}, extra {len(e)}); até {'-'.join(fim)}")
        print(f"Meses sem a lista global: {['-'.join(m) for m in meses if m not in g] or 'nenhum'}")
        print(f"Primeira e última lista extra: {'-'.join(min(e)) if e else 'nenhuma'} e {'-'.join(max(e)) if e else 'nenhuma'}")
        print(f'Listas não legíveis: {ruins or "nenhuma"}')
        for x in (li[0], li[-1]):
            print(f"  exemplo {x['arquivo']}: {x['conteúdo']}")
        junto = hashlib.sha256('\n'.join(f"{x['sha256_do_original']}  {x['arquivo']}" for x in li).encode()).hexdigest()
        print(f'SHA-256 do conjunto das listas (uma linha "sha256  nome" por arquivo, em ordem de nome): {junto}')
    print(f"SHA-256 do MANIFESTO_CHIRPS.csv: {sha256(f'{saida}/MANIFESTO_CHIRPS.csv')}")
    print(f'Pasta: {saida}')


def main():
    from google.colab import drive
    drive.mount('/content/drive')
    try:
        import netCDF4                                               # noqa: F401
    except ImportError:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'netCDF4'], check=True)
    os.makedirs(SAIDA, exist_ok=True)
    linhas = ler_manifesto(SAIDA)
    confere_robots()
    if 'listas' in BAIXAR:
        baixar_listas(SAIDA, linhas)
    if 'diario' in BAIXAR:
        baixar_diario(SAIDA, linhas)
    resumo(SAIDA, linhas)


if __name__ == '__main__':
    main()
