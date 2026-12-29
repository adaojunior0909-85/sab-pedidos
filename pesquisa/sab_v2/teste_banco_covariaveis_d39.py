"""Teste sintético do banco_covariaveis_d39.py: Earth Engine inventado (o do teste_leitor_covariaveis_d39), sem rede e sem dado real."""
import contextlib
import io
import os
import shutil
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import banco_covariaveis_d39 as B      # noqa: E402
import leitor_covariaveis_d39 as LC    # noqa: E402
import programa_fase1_d39 as PG        # noqa: E402
import teste_leitor_covariaveis_d39 as TL  # noqa: E402

P, TX, TN, UR, VT, RS = B.P, B.TX, B.TN, B.UR, B.VT, B.RS
OK, FALHAS = [0], [0]


def confere(n, c, extra=''):
    (OK if c else FALHAS)[0] += 1
    if not c:
        print('FALHOU:', n, str(extra)[:600])


def erro(n, f, trecho):
    try:
        f()
    except ValueError as e:
        confere(n, trecho in str(e), e)
        return
    confere(n, False, 'sem erro')


def RG_leitura(ro):
    return ro.RG.regras_leitura


class Registra(LC.FonteEE):
    """A fonte de mentira que anota os dias pedidos e pode parar num dia (o tempo que acaba no meio do ano)."""

    def __init__(self, ee, parar_em=None):
        super().__init__(ee)
        self.lidos, self.parar_em = [], parar_em

    def era5_precipitacao(self, dia):
        if self.parar_em is not None and dia >= self.parar_em:
            raise RuntimeError('tempo esgotado')
        self.lidos.append(dia)
        return super().era5_precipitacao(dia)


def partes(pasta):
    import rodada_fase1_d39 as RO
    return sorted(x['parte'] for x in RO._partes(pasta))


def arquivos(pasta):
    d = os.path.join(pasta, 'partes')
    return sorted(os.listdir(d)) if os.path.isdir(d) else []


def interrompe(quais, ano, ee, parar_em, ultima, pasta):
    try:
        B.le_anos(quais, [ano], Registra(ee, parar_em), ultima, 6371.0, pasta)
    except RuntimeError:
        return
    confere(f'parada em {parar_em}: o programa tinha de parar', False)


def mesmo_ano(a, b):
    return (all(a[k] == b[k] for k in ('ano', 'leitor', 'última', 'raio', 'primeiro', 'dias', 'sem')) and set(a['valores']) == set(b['valores'])
            and all(a['valores'][k][0] == b['valores'][k][0] and a['valores'][k][1].shape == b['valores'][k][1].shape
                    and np.allclose(a['valores'][k][1], b['valores'][k][1], rtol=0, atol=1e-9, equal_nan=True) for k in a['valores'])
            and set(a['distâncias']) == set(b['distâncias']) and all(abs(a['distâncias'][k] - b['distâncias'][k]) < 1e-6 for k in a['distâncias']))


def t_meses(quais, ee, ultima, completa):
    """[26/12/2026] Mês a mês: o que ficou pronto não se perde quando o tempo acaba, e a rodada seguinte continua do mês que parou."""
    pastas = [tempfile.mkdtemp() for _ in range(8)]
    a, b, c, d, e, j, k, n = pastas
    mudo = lambda: contextlib.redirect_stdout(io.StringIO())                              # noqa: E731
    try:
        with mudo() as saida:
            interrompe(quais, 1981, ee(), date(1981, 3, 5), ultima, a)
        confere('parou em março: ficam janeiro e fevereiro, e o ano não', partes(a) == ['mês do banco 1981-01', 'mês do banco 1981-02'], partes(a))
        confere('o LOG mostra o avanço mês a mês', 'mês do banco 1981-02: feita' in saida.getvalue(), saida.getvalue())
        with mudo():
            confere('o pedido de continuação aceita o ano que ficou pela metade', B.confere_repetidos([[1981, 1981]], a) is None)
            confere('meses: a linha de comando', B.principal(['meses', '1981', '1981', a, b]) == 0)
            f = Registra(ee())
            B.le_anos(quais, [1981], f, ultima, 6371.0, b)
        confere('continuação: lê só de março em diante, sem reler o mês com dia sem produto',
                min(f.lidos) == date(1981, 3, 1) and len(f.lidos) == 306, (min(f.lidos), len(f.lidos)))
        confere('o ano montado é o mesmo lido de uma vez', mesmo_ano(PG.carrega(b, 'banco 1981'), PG.carrega(completa, 'banco 1981')))
        confere('com o ano pronto, os meses saem do manifesto e do disco', partes(b) == ['banco 1981'] and len(arquivos(b)) == 1, (partes(b), arquivos(b)))
        with mudo():
            B.principal(['junta', j, a, b])
        confere('junta: o ano pronto apaga os meses velhos da rodada anterior', partes(j) == ['banco 1981'] and len(arquivos(j)) == 1, (partes(j), arquivos(j)))
        with mudo():
            interrompe(quais, 1982, ee(), date(1982, 2, 1), ultima, c)
            B.principal(['junta', k, b, c])
        confere('junta: o mês do ano que não terminou fica', partes(k) == ['banco 1981', 'mês do banco 1982-01'], partes(k))
        with mudo():
            B.semeia_meses(a, d, range(1981, 1982))
            interrompe(quais, 1981, ee(), date(1981, 5, 2), ultima, d)
            B.junta(e, [a, d])
        confere('junta: o mês repetido nas duas rodadas não é conflito', partes(e) == [f'mês do banco 1981-0{m}' for m in (1, 2, 3, 4)], partes(e))
        with mudo():
            B.semeia_meses(k, n, range(1981, 1982))
        confere('meses: só os dos anos do trabalho', partes(n) == [], partes(n))
    finally:
        for x in pastas:
            shutil.rmtree(x)


def main():
    ultima = date(1982, 3, 10)
    cad = [{'rede': 'ANA convencional', 'estação': 'A', 'latitude': '-10.02', 'longitude': '-50.03'},
           {'rede': 'INMET convencional', 'estação': 'B', 'latitude': '-12.37', 'longitude': '-48.81'},
           {'rede': 'ANA convencional', 'estação': '332000', 'latitude': '-3.85', 'longitude': '-32.4167'}]
    adm = cad[:1] + [dict(cad[1], latitude='-12.5')] + cad[2:] + [{'rede': 'GHCN-Daily', 'estação': 'G', 'latitude': '-15.0', 'longitude': '-47.0'}]
    q = B.pontos(cad, adm, ['332000'])
    confere('pontos: a coordenada do cadastro e a corrigida entram; a ilha não', [x[1] for x in q[P]] == [-12.5, -12.37, -10.02], q[P])
    confere('pontos: GHCN só nas temperaturas; ANA não entra no ar', [x[1] for x in q[TX]] == [-15.0, -12.5, -12.37] and [x[1] for x in q[RS]] == [-12.5, -12.37], q)
    f = B.pontos_fixados()
    confere('pontos reais: sem ilha a leste de -34,7', all(x[2] < -34.7 for ps in f.values() for x in ps))
    # [25/12/2026] a C891 (Antártida, latitude −84; o D39 l.962 já a tira pela coordenada) sai dos pontos: ela aumentava a área lida
    confere('pontos reais: a C891 não entra, e nenhum ponto fica abaixo de −35 de latitude', all(x[1] > -35 for ps in f.values() for x in ps),
            sorted({x for ps in f.values() for x in ps if x[1] <= -35}))
    def linha(rede, est, lat):                                                                                          # noqa: E306
        return {'rede': rede, 'estação': est, 'latitude': lat, 'longitude': '-50.0'}
    q891 = B.pontos([], [linha('INMET automática', 'C891', '-84.0'), linha('INMET automática', 'A001', '-15.8'), linha('GHCN-Daily', 'C891', '-10.0')], [])
    confere('pontos: sai só a C891 do INMET', [x[1] for x in q891[RS]] == [-15.8] and [x[1] for x in q891[TX]] == [-15.8, -10.0], q891)
    import leitura_d39 as REF
    vale = [x['vale'] for x in REF.regras_leitura()['coordenadas_corrigidas']] if hasattr(REF, 'regras_leitura') else [
        {'latitude': -20.45, 'longitude': -52.8833}, {'latitude': -18.0167, 'longitude': -41.70}]
    confere('pontos reais: as coordenadas corrigidas (LAT-4 e LON-1) estão nas seis variáveis',
            all(B.nome(x['latitude'], x['longitude']) in {n for n, _a, _b in ps} for x in vale for ps in f.values()), vale)
    print('pontos reais:', {v: len(x) for v, x in f.items()})

    est = [('A', -10.02, -50.03), ('B', -12.37, -48.81), ('C', -15.0, -47.0)]
    quais = {v: [(B.nome(a, b), a, b) for _e, a, b in sorted(est, key=lambda x: x[1])] for v in (P, TX, TN, UR, VT, RS)}
    dia = datetime(1981, 2, 5, tzinfo=timezone.utc)
    ee = lambda: TL.EE(faltam={LC.ERA5_DIARIO: {dia}, LC.CHIRPS: {dia}, LC.ERA5_HORARIO: {dia + timedelta(hours=9)}},       # noqa: E731
                       mar=lambda la, lo: (lo > -50.25) & (lo < -49.0))
    g = np.random.default_rng(1)
    todos = np.arange(date(1981, 1, 1).toordinal(), ultima.toordinal() + 1)
    pedidos = {v: {e: np.sort(g.choice(todos, 200 + 10 * i, replace=False)).astype(np.int32) for i, (e, _a, _b) in enumerate(est)} for v in quais}
    pedidos[P]['A'] = np.union1d(pedidos[P]['A'], [dia.date().toordinal(), dia.date().toordinal() + 1]).astype(np.int32)
    pedidos[UR] = {'B': pedidos[UR]['B']}
    pasta = tempfile.mkdtemp()
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            certo, rc = LC.ler(est, pedidos, LC.FonteEE(ee()), ultima, 6371.0)
            for ano in (1981, 1982):                                               # cada ano num trabalho
                B.le_anos(quais, [ano], LC.FonteEE(ee()), ultima, 6371.0, pasta)
            veio, rv = B.Banco(pasta).ler(est, pedidos, ultima, 6371.0)
        confere('as mesmas variáveis, produtos e estações', {v: {p: list(s) for p, s in x.items()} for v, x in certo.items()} ==
                {v: {p: list(s) for p, s in x.items()} for v, x in veio.items()})
        pares = [(certo[v][p][e], veio[v][p][e]) for v in certo for p in certo[v] for e in certo[v][p]]
        confere('os mesmos dias, com os mesmos tipos', all(np.array_equal(a.dia, b.dia) and all(x.dtype == y.dtype for x, y in zip(a, b)) for a, b in pares))
        confere('os mesmos valores e os mesmos vazios', all(np.allclose(a.valor, b.valor, rtol=0, atol=1e-9, equal_nan=True) for a, b in pares))
        confere('há vazio e há valor no caso', any(np.isnan(a.valor).any() for a, _b in pares) and all((~np.isnan(a.valor)).any() for a, _b in pares))
        confere('o relatório dos dias sem produto é o mesmo', rc['dias_sem_produto'] == rv['dias_sem_produto'] and rc['dias_sem_produto'],
                (rc['dias_sem_produto'], rv['dias_sem_produto']))
        confere('as distâncias ao ponto com valor são as mesmas', set(rc['mais_próximo']) == set(rv['mais_próximo']) and rc['mais_próximo'] and
                all(abs(rc['mais_próximo'][k] - rv['mais_próximo'][k]) < 1e-6 for k in rc['mais_próximo']), (rc['mais_próximo'], rv['mais_próximo']))
        import fila_p7_d39 as F                                                    # [29/12/2026] o banco da parcela: bit a bit o mesmo, na variável dela
        for v in quais:
            so, _r = F.banco_da_parcela(B.Banco(pasta), {'parte': f'P7 {v} krigagem escolha'}, list(quais)).ler(est, pedidos, ultima, 6371.0)
            iguais = [x.dtype == y.dtype and x.tobytes() == y.tobytes() for p in veio[v] for e in veio[v][p] for x, y in zip(veio[v][p][e], so[v][p][e])]
            confere(f'banco da parcela: {v}: os mesmos bits e a mesma chave', iguais and all(iguais) and
                    {p: list(x) for p, x in so[v].items()} == {p: list(x) for p, x in veio[v].items()} and PG.chave(so[v]) == PG.chave(veio[v]))
            confere(f'banco da parcela: {v}: as outras com uma estação só', all(len(x) == 1 for u in so if u != v for x in so[u].values()))
        b = B.Banco(pasta)
        erro('estação fora do banco: para', lambda: b.ler([('Z', -9.0, -50.0)], {P: {'Z': todos[:3]}}, ultima, 6371.0), 'não está no banco')
        erro('dia depois do fim do banco: para', lambda: b.ler(est, {P: {'A': [ultima.toordinal() + 5]}}, ultima, 6371.0), 'depois do fim')
        erro('outro raio: para', lambda: b.ler(est, {P: {'A': todos[:3]}}, ultima, 6370.0), 'outro leitor')
        erro('outra data final: para', lambda: b.ler(est, {P: {'A': todos[:3]}}, date(1982, 3, 9), 6371.0), 'outra data final')
        confere('conferência do começo: banco certo passa', B.confere_banco(pasta, quais, [1981, 1982], ultima, 6371.0) is None)
        erro('conferência do começo: falta ano', lambda: B.confere_banco(pasta, quais, [1980, 1981, 1982], ultima, 6371.0), '1 ano(s) faltam')
        erro('conferência do começo: outro raio', lambda: B.confere_banco(pasta, quais, [1981], ultima, 6370.0), 'ano(s) faltam')
        erro('conferência do começo: outra data final', lambda: B.confere_banco(pasta, quais, [1981], date(1982, 3, 9), 6371.0), 'ano(s) faltam')
        erro('conferência do começo: faltam pontos', lambda: B.confere_banco(pasta, dict(quais, **{RS: quais[RS][:1]}), [1981], ultima, 6371.0), 'ano(s) faltam')
        confere('ano novo na continuação passa', B.confere_repetidos([[1983, 1984]], pasta) is None)
        erro('ano já lido na continuação: para', lambda: B.confere_repetidos([[1982, 1983]], pasta), 'já lidos na rodada anterior: [1982]')
        vazia = tempfile.mkdtemp()
        erro('rodada anterior sem ano nenhum: para', lambda: B.confere_repetidos([[1983, 1983]], vazia), 'não tem ano nenhum')
        os.rmdir(vazia)
        outra = tempfile.mkdtemp()
        shutil.copytree(pasta, outra, dirs_exist_ok=True)
        os.remove(os.path.join(outra, PG._ultima(outra, 'banco 1982')['arquivo']))
        erro('conferência do começo: arquivo do ano apagado', lambda: B.confere_banco(outra, quais, [1981, 1982], ultima, 6371.0), '1 ano(s) faltam')
        shutil.rmtree(outra)
        erro('ano que não foi lido: para', lambda: b.ler(est, {P: {'A': [date(1990, 1, 1).toordinal()]}}, ultima, 6371.0), 'não está gravada')
        t_meses(quais, ee, ultima, pasta)
    finally:
        shutil.rmtree(pasta)
    # o pedido e a ligação com a rodada
    import json
    import rodada_fase1_d39 as RO
    bom = {'pode': 'teste', 'codigo_sha256': PG.codigo_sha(), 'blocos': [[1961, 1963], [1964, 1964]], 'continua_da_rodada': None}
    confere('pedido que continua de outra rodada', B.confere_pedido(dict(bom, continua_da_rodada='123')))
    confere('pedido certo', B.confere_pedido(bom) == bom['blocos'])
    for ruim in (dict(bom, pode=' '), dict(bom, codigo_sha256='x'), dict(bom, blocos=[[1961, 1963], [1963, 1964]]), dict(bom, blocos=[[2024, 2026]]), dict(bom, blocos=[]), dict(bom, continua_da_rodada=123), dict(bom, continua_da_rodada='1; x')):
        erro(f'pedido ruim: {ruim}', lambda ruim=ruim: B.confere_pedido(ruim), 'pedido do banco')
    a, b, c = (tempfile.mkdtemp() for _ in range(3))
    guardados = PG.rodar, RO._fonte_do_ee, RO.lista, RG_leitura(RO)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            PG.parte(a, 'banco 1961', 'k', lambda: 1)
        p = {'ida': 'covariáveis', 'pode': 't', 'codigo_sha256': PG.codigo_sha(), 'srtm': {'arquivo': 'x', 'sha256': '0' * 64}, 'marcas': None, 'continua_da_rodada': '1'}
        ficha = os.path.join(c, 'ficha.json')
        json.dump({}, open(ficha, 'w'))
        p['marcas'] = {'arquivo': 'x', 'ficha': ficha}
        cam = os.path.join(c, 'p.json')
        json.dump(p, open(cam, 'w'))
        veio = []
        PG.rodar = lambda l, raiz, rl, regras, extras, pasta, n: (veio.append(extras), {'parou_em': 'covariáveis lidas', 'paradas': ['x']})[1]
        RO._fonte_do_ee, RO.lista, RO.RG.regras_leitura = (lambda: 'EE'), (lambda: []), (lambda raiz: {})
        with contextlib.redirect_stdout(io.StringIO()):
            erro('com o banco incompleto: para no começo', lambda: RO.roda(cam, c, c, b, 1, a), 'ano(s) faltam')
            m, m2 = tempfile.mkdtemp(), tempfile.mkdtemp()
            PG.parte(m, 'mês do banco 1961-01', 'k', lambda: 1)
            erro('banco só com meses: para no começo', lambda: RO.roda(cam, c, c, m2, 1, m), 'ano(s) faltam')
            shutil.rmtree(m), shutil.rmtree(m2)
            confere_de_verdade, B.confere_banco = B.confere_banco, lambda pasta: None
            c1, c2 = RO.roda(cam, c, c, b, 1, a), RO.roda(cam, c, c, b, 1, None)
        confere('com o banco: não abre o Earth Engine', c1 == 0 and isinstance(veio[0]['fonte_covariaveis'], B.Banco), veio)
        confere('sem o banco: como hoje', c2 == 0 and veio[1]['fonte_covariaveis'] == 'EE', veio)
    finally:
        PG.rodar, RO._fonte_do_ee, RO.lista, RO.RG.regras_leitura = guardados
        B.confere_banco = confere_de_verdade
        for x in (a, b, c):
            shutil.rmtree(x)
    print(f'banco_covariaveis_d39: {OK[0]} conferências ok, {FALHAS[0]} falhas')
    return 1 if FALHAS[0] else 0


if __name__ == '__main__':
    sys.exit(main())
