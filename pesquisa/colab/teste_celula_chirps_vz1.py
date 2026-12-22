"""Teste sintético da celula_chirps_vz1.py: um site local com duas pastas, arquivos pequenos e valores conhecidos.
Uso: python3 teste_celula_chirps_vz1.py (precisa de netCDF4). Sem internet, sem Drive, sem Earth Engine."""
import contextlib, functools, http.server, importlib.util, io, os, shutil, sys, tempfile, threading
import numpy as np, netCDF4

AQUI = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('cel', os.path.join(AQUI, 'celula_chirps_vz1.py'))
C = importlib.util.module_from_spec(sp); sp.loader.exec_module(C)
R = tempfile.mkdtemp(); ok = True


def conf(nome, cond):
    global ok
    ok &= bool(cond); print('✅' if cond else '❌', nome)


def para(f, *a):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            f(*a)
        return ''
    except SystemExit as e:
        return str(e)


def arquivo(cam, ano, dias, salta=False, dims=('time', 'latitude', 'longitude')):
    la, lo = np.arange(-49.5, 50, 1.0, dtype='f4'), np.arange(-179.5, 180, 1.0, dtype='f4')
    with netCDF4.Dataset(cam, 'w') as s:
        for n, k in zip(('time', 'latitude', 'longitude'), (dias, len(la), len(lo))):
            s.createDimension(n, k)
        s.createVariable('latitude', 'f4', ('latitude',))[:] = la
        s.createVariable('longitude', 'f4', ('longitude',))[:] = lo
        t = s.createVariable('time', 'f4', ('time',)); t.units = 'days since 1980-1-1 0:0:0'; t.calendar = 'gregorian'
        d0 = (np.datetime64(f'{ano}-01-01') - np.datetime64('1980-01-01')).astype(int)
        t[:] = d0 + np.arange(dias) + (np.arange(dias) >= 3 if salta else 0)
        p = s.createVariable('precip', 'f4', dims, fill_value=-9999.0, zlib=True)
        v = np.random.default_rng(ano).gamma(0.5, 8, (dias, len(la), len(lo))).astype('f4'); v[:, :, :200:7] = -9999.0
        p[:] = v if dims[0] == 'time' else v.transpose(1, 0, 2)
    return v, la, lo


try:
    site = f'{R}/site'; pl = f'{site}/diagnostics/list_of_stations_used/monthly'; pd = f'{site}/global_daily/netcdf/p05'
    os.makedirs(pl); os.makedirs(pd)
    lista = 'latitude,longitude,nome\n-10.0,-50.0,a\n-15.5,-47.9,b\n40.0,10.0,c\n'
    for a in (1981, 1982):
        for m in range(1, 13):
            if (a, m) != (1982, 5):
                open(f'{pl}/global.stationsUsed.{a}.{m:02d}.csv', 'w').write(lista)
    open(f'{pl}/extra.stationsUsed.1982.12.csv', 'w').write('latitude,longitude,nome\n-12.0,-51.0,x\nruim,-3,y\n')
    open(f'{pl}/global.stationsUsed.1981.03.csv', 'w').write('coluna1,coluna2\n1,2\n')
    open(f'{pl}/global.stationsUsed.1980.12.csv', 'w').write(lista)
    open(f'{pl}/global.stationsUsed.1981.04.csv', 'w').write('latitude,longitude\nx,y\n,\n')
    v81, la, lo = arquivo(f'{pd}/chirps-v2.0.1981.days_p05.nc', 1981, 365)
    arquivo(f'{pd}/chirps-v2.0.1982.days_p05.nc', 1982, 31)

    class H(http.server.SimpleHTTPRequestHandler):
        pedidos, recusa = [], False
        def log_message(self, *a): pass
        def do_HEAD(self):
            return self.send_error(403) if H.recusa else super().do_HEAD()
        def do_GET(self):
            H.pedidos.append(self.path)
            return self.send_error(403) if H.recusa else super().do_GET()
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=site))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    b = f'http://127.0.0.1:{srv.server_port}/'
    C.PASTA_LISTAS, C.PASTA_DIARIO = b + 'diagnostics/list_of_stations_used/monthly/', b + 'global_daily/netcdf/p05/'
    C.TRAB, C.PAUSA = f'{R}/tmp', 0
    S = f'{R}/drive'; os.makedirs(S)
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        L = C.ler_manifesto(S); C.baixar_listas(S, L); C.baixar_diario(S, L); C.resumo(S, L)
    txt = saida.getvalue()
    conf('listas: 24 (23 global desde 1981 + 1 extra); a de 1980 fica fora', sum(x['tipo'] == 'lista' for x in L) == 24)
    conf('SHA-256 de cada lista = o do arquivo do site', all(C.sha256(f"{pl}/{x['arquivo']}") == x['sha256_do_original']
         == C.sha256(f"{S}/{x['arquivo_no_drive']}") for x in L if x['tipo'] == 'lista'))
    conf('mês sem lista global aparece', "Meses sem a lista global: ['1982-05']" in txt)
    conf('lista sem coluna de coordenada aparece como não legível', "['global.stationsUsed.1981.03.csv', 'global.stationsUsed.1981.04.csv']" in txt)
    conf('contagem: 3 estações, 2 na janela', '3 estações, 2 na janela do SAB, 0 linhas não lidas' in
         [x for x in L if x['arquivo'] == 'global.stationsUsed.1981.01.csv'][0]['conteúdo'])
    conf('linha ruim contada', any('1 estações, 1 na janela do SAB, 1 linhas não lidas' in x['conteúdo'] for x in L))
    d = [x for x in L if x['tipo'] == 'diário']
    conf('diário: 2 anos, 365 e 31 dias', [x['conteúdo'].split('; ')[1] for x in d] == ['365 dias', '31 dias'])
    conf('SHA-256 do original anual', C.sha256(f'{pd}/{d[0]["arquivo"]}') == d[0]['sha256_do_original'])
    with netCDF4.Dataset(f"{S}/{d[0]['arquivo_no_drive']}") as n:
        n.set_auto_maskandscale(False)
        i = (la >= C.JANELA[2]) & (la <= C.JANELA[3]); j = (lo >= C.JANELA[0]) & (lo <= C.JANELA[1])
        conf('recorte = original na janela, bit a bit', np.array_equal(n['precip'][:], v81[:, i][:, :, j]))
        conf('coordenadas do recorte', np.array_equal(n['latitude'][:], la[i]) and np.array_equal(n['longitude'][:], lo[j]))
    conf('disco temporário limpo', os.listdir(C.TRAB) == [])
    H.pedidos.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        L2 = C.ler_manifesto(S); C.baixar_listas(S, L2); C.baixar_diario(S, L2)
    conf('segunda rodada: só lê as duas pastas', len([p for p in H.pedidos if not p.endswith('/')]) == 0 and len(L2) == len(L))
    os.remove(f"{S}/{L[5]['arquivo_no_drive']}"); H.pedidos.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        C.baixar_listas(S, L2)
    conf('lista apagada do Drive é baixada de novo, só ela', len([p for p in H.pedidos if not p.endswith('/')]) == 1)
    # ano corrente cresce: troca o relógio da comparação pelo ano do teste
    arquivo(f'{pd}/chirps-v2.0.1982.days_p05.nc', 1982, 59)
    real = C.datetime.datetime
    class D(real):
        @classmethod
        def now(cls, tz=None): return real(1982, 6, 1, tzinfo=tz)
    C.datetime = type('M', (), {'datetime': D, 'date': C.datetime.date, 'timedelta': C.datetime.timedelta, 'timezone': C.datetime.timezone})
    with contextlib.redirect_stdout(io.StringIO()):
        C.baixar_diario(S, L2)
    u = [x for x in L2 if x['arquivo'].startswith('chirps-v2.0.1982')]
    conf('ano que cresceu: baixado de novo, recorte antigo guardado e as duas linhas no manifesto',
         [x['conteúdo'].split('; ')[1] for x in u] == ['31 dias', '59 dias'] and
         all(os.path.isfile(f"{S}/{x['arquivo_no_drive']}") and C.sha256(f"{S}/{x['arquivo_no_drive']}") == x['sha256_no_drive'] for x in u))
    import numpy as _n
    for semente in (7, 8):                                       # revisado duas vezes com o mesmo último dia
        with netCDF4.Dataset(f'{pd}/chirps-v2.0.1982.days_p05.nc', 'a') as s:
            s['precip'][:] = _n.random.default_rng(semente).gamma(0.5, 8, s['precip'].shape).astype('f4'); s.nota = 'x' * semente * 9000
        with contextlib.redirect_stdout(io.StringIO()):
            C.baixar_diario(S, L2)
    u = [x for x in C.ler_manifesto(S) if x['arquivo'].startswith('chirps-v2.0.1982')]
    conf('revisado com o mesmo último dia: nenhum recorte se perde', len(u) == 4 and len({x['arquivo_no_drive'] for x in u}) == 4
         and all(C.sha256(f"{S}/{x['arquivo_no_drive']}") == x['sha256_no_drive'] for x in u))
    conf('robots.txt ausente (404): segue', para(C.confere_robots) == '')
    open(f'{site}/robots.txt', 'w').write('User-agent: *\nDisallow: /diagnostics/\n')
    conf('robots.txt que proíbe a pasta: para', 'robots.txt' in para(C.confere_robots))
    open(f'{site}/robots.txt', 'w', encoding='utf-8-sig').write('User-agent: *\nDisallow: /\n')
    conf('robots.txt com BOM que proíbe tudo: para', 'robots.txt' in para(C.confere_robots))
    open(f'{site}/robots.txt', 'w').write('User-agent: *\nDisallow: /global_daily/netcdf/p05/chirps-v2.0\n')
    conf('robots.txt que proíbe só os arquivos: para', 'robots.txt' in para(C.confere_robots))
    open(f'{site}/robots.txt', 'w').write('User-agent: *\nDisallow: /outra/\n')
    conf('robots.txt que não proíbe: segue', para(C.confere_robots) == '')
    H.recusa = True
    conf('conferência do tamanho recusada (403): para', 'recusou' in para(C.tamanho_no_site, C.PASTA_DIARIO + 'x'))
    H.recusa = False
    arquivo(f'{R}/salto.nc', 1983, 10, salta=True)
    conf('dia faltando no meio: para', 'fora de ordem' in para(C.recortar, f'{R}/salto.nc', f'{R}/s.nc', 1983))
    os.remove(f'{pd}/chirps-v2.0.1981.days_p05.nc')
    conf('falta um ano na pasta: para', 'um arquivo por ano' in para(C.baixar_diario, S, L2))
    H.recusa = True; H.pedidos.clear()
    conf('site recusa (403): para na hora, sem insistir', 'recusou' in para(C.baixar_listas, S, L2) and len(H.pedidos) == 1)
finally:
    shutil.rmtree(R)
print('RESULTADO:', 'PASSOU' if ok else 'NÃO PASSOU'); sys.exit(0 if ok else 1)
