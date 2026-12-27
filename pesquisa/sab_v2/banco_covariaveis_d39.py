"""Banco das covariáveis da fase 1 do D39: o ERA5-Land e o CHIRPS nos pontos das estações, em TODOS os dias, um ano por parte, lido em trabalhos
separados e sem nenhum dado de estação. [25/12/2026]
[26/12/2026] Cada mês é guardado assim que fica pronto (parte 'mês do banco AAAA-MM'). Com todos, o ano é montado ('banco AAAA', como antes) e os meses
saem do manifesto e do disco. Se o tempo acabar no meio do ano, os meses prontos ficam, e a rodada seguinte (continua_da_rodada) começa do mês que
faltou. Os pedidos ao Earth Engine são os mesmos de antes, na mesma ordem; mês guardado não é lido de novo.

Por quê: na terceira ida de hoje, a leitura do Earth Engine só começa depois da leitura das estações e do controle de qualidade (horas), e vai dia por dia
num trabalho só. Aqui ela não depende deles: os pontos vêm dos cadastros já publicados, e cada trabalho lê alguns anos.

Nenhuma conta nova: quem lê é o leitor_covariaveis_d39.ler (JD-1, LP-1, PS-1), com os mesmos pontos e todos os dias. Depois, `do_banco` tira do banco só as
estações e os dias que a rodada pede, na mesma forma do `ler`.
Leituras declaradas (⚠):
  ⚠ o ponto é a coordenada, e não o código: a estação do programa tem de estar no banco com a mesma latitude e longitude; se faltar alguma, para;
  ⚠ precipitação: os pontos do CADASTRO_PRECIPITACAO.csv; ar: os do INMET (as variáveis do ar) e do GHCN-Daily (temperaturas), da admissão do sorteio;
    nos dois casos entra também a coordenada do outro arquivo, porque a admissão traz a antiga da 83490 e da 83615 (LAT-4 e LON-1); as ilhas fora da grade não entram, porque fariam a área lida crescer sem uso;
  ⚠ [25/12/2026] a automática do INMET C891 não entra: fica na Antártida (latitude −84), a mais de 50 km da divisa, e o D39 (§2b.2 item 1; l.962) já a tira pela
    coordenada. Com ela a área lida tinha de ser maior (causa provável do pedido acima do limite, não vista no Earth Engine). A rodada não a pede;
  ⚠ a área lida é a de todos os pontos, e não a das estações da rodada: a última casa do valor pode mudar (menos de 1e-9 nos testes).
  ⚠ `confere_banco` olha, antes de tudo, se os anos estão lá e se foram lidos com estes pontos, este leitor, esta data final e este raio.
  ⚠ [27/12/2026] o banco começa em 1950, o primeiro ano do ERA5-Land (começava em 1961, e a validação cruzada parou: há estações com dias
    de antes). Dia de antes de 1950 sai sem valor (NaN), como no `ler`, que não acha imagem nenhuma: o ano não é lido nem guardado.
Uso: banco_covariaveis_d39.py confere PEDIDO | repetidos PEDIDO PASTA_ANTERIOR | meses ANO_INICIAL ANO_FINAL PASTA_ANTERIOR PASTA | le ANO_INICIAL ANO_FINAL PASTA | junta PASTA PASTAS_DOS_BLOCOS...
"""
import csv
import os
import sys
from datetime import date

import numpy as np

import compacto_d39 as CP
import leitor_covariaveis_d39 as LC

AQUI = os.path.dirname(os.path.abspath(__file__))
P, TX, TN, UR, VT, RS = LC.P, LC.PT.TX, LC.PT.TN, LC.PT.UR, LC.PT.VT, LC.PT.RS
CADASTRO = os.path.join(AQUI, '..', 'resultados_d39', 'CADASTRO_PRECIPITACAO.csv')
SHA_CADASTRO = '25a7e871c2cfd00b2a422c4c1170f805917daac31b1ca43645b8209ac0b3b2b8'


ANO_INICIAL = 1950                                                     # [27/12/2026] o primeiro ano do ERA5-Land
MES = 'mês do banco '                                                  # nome das partes de um mês: MES + 'AAAA-MM'
FORA_PELA_COORDENADA = {('INMET automática', 'C891')}                  # [25/12/2026] Antártida, latitude −84 (D39 l.962)


def nome(lat, lon):
    return f'{float(lat)!r}|{float(lon)!r}'


def pontos(cadastro, admissao, ilhas):
    """{variável: [(nome, latitude, longitude)]}, sem repetir coordenada. cadastro e admissao: linhas {'rede', 'estação', 'latitude', 'longitude'}."""
    fora = {str(x) for x in ilhas}
    corrigida = {(x['rede'], x['estação']): x for x in admissao}
    do_cadastro = [x for x in cadastro if x['rede'].startswith('INMET')]              # [25/12/2026] com a LAT-4 e a LON-1

    def de(linhas):
        q = {(float(x['latitude']), float(x['longitude'])) for x in linhas
             if str(x['estação']) not in fora and (x['rede'], str(x['estação'])) not in FORA_PELA_COORDENADA}
        return [(nome(a, b), a, b) for a, b in sorted(q)]
    chuva = list(cadastro) + [corrigida[k] for k in ((x['rede'], x['estação']) for x in cadastro) if k in corrigida]
    inmet = [x for x in admissao if x['rede'].startswith('INMET')] + do_cadastro
    temp = inmet + [x for x in list(admissao) + list(cadastro) if x['rede'] == 'GHCN-Daily']
    return {P: de(chuva), TX: de(temp), TN: de(temp), UR: de(inmet), VT: de(inmet), RS: de(inmet)}


def pontos_fixados():
    """Os pontos dos dois arquivos publicados, com o SHA-256 conferido."""
    import climas_d39 as CL
    import regras_producao_d39 as RG
    import rodada_fase1_d39 as RO

    def linhas(caminho, sha):
        return list(csv.DictReader(RO._bytes_conferidos(caminho, sha).decode('utf-8').splitlines()))
    return pontos(linhas(CADASTRO, SHA_CADASTRO), linhas(CL.ADMISSAO, CL.SHA_ADMISSAO), RG.regras()['ilhas_fora_da_grade'])


def chave_do_ano(quais, ano, ultima, raio):
    return LC.hashlib.sha256(repr((LC.sha_do_codigo(), sorted(quais.items()), ano, str(ultima), raio)).encode()).hexdigest()


def chave_do_mes(quais, ano, mes, ultima, raio):
    return LC.hashlib.sha256(repr((LC.sha_do_codigo(), sorted(quais.items()), ano, mes, str(ultima), raio)).encode()).hexdigest()


def meses_do_ano(ano, ultima):
    """(mês, dias ordinais) do ano, até a data final."""
    for mes in range(1, 13):
        ini = date(ano, mes, 1)
        if ini > ultima:
            return
        fim = min(date(ano + mes // 12, mes % 12 + 1, 1).toordinal() - 1, ultima.toordinal())
        yield mes, np.arange(ini.toordinal(), fim + 1, dtype=np.int32)


def monta_ano(meses):
    """A parte do ano a partir das partes dos meses, na ordem."""
    um = dict(meses[0], dias=sum(m['dias'] for m in meses), valores={}, **{'distâncias': {}, 'sem': {}})
    for k, (nomes, _x) in meses[0]['valores'].items():
        um['valores'][k] = (nomes, np.concatenate([m['valores'][k][1] for m in meses], axis=1))
    for m in meses:
        for k, v in m['distâncias'].items():
            um['distâncias'][k] = max(v, um['distâncias'].get(k, 0.0))
        for k, v in m['sem'].items():
            um['sem'][k] = um['sem'].get(k, 0) + v
    return um


def apaga_meses(pasta, anos):
    """Tira do manifesto, e só depois do disco, os meses dos anos já montados."""
    import programa_fase1_d39 as PG
    import rodada_fase1_d39 as RO
    linhas = RO._partes(pasta)
    sai = [x for x in linhas if x['parte'].startswith(MES) and int(x['parte'][len(MES):-3]) in anos]
    if not sai:
        return
    fica = [x for x in linhas if x not in sai]
    man = os.path.join(pasta, PG.MANIFESTO)
    with open(man + '.parcial', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, PG.COLUNAS)
        w.writeheader()
        w.writerows(fica)
    os.replace(man + '.parcial', man)
    for arquivo in {x['arquivo'] for x in sai} - {x['arquivo'] for x in fica}:
        if os.path.exists(os.path.join(pasta, arquivo)):
            os.remove(os.path.join(pasta, arquivo))


def semeia_meses(anterior, pasta, anos):
    """Traz da rodada anterior os meses prontos dos anos deste trabalho, com o SHA-256 conferido."""
    import programa_fase1_d39 as PG
    PG.junta_manifestos(pasta, [anterior], so=lambda nome: nome.startswith(MES) and int(nome[len(MES):-3]) in anos)


def junta(destino, origens):
    """Junta as partes dos trabalhos e tira os meses dos anos que ficaram prontos."""
    import programa_fase1_d39 as PG
    import rodada_fase1_d39 as RO
    PG.junta_manifestos(destino, origens)
    apaga_meses(destino, {int(x['parte'][len('banco '):]) for x in RO._partes(destino) if x['parte'].startswith('banco ')})
    return [x['parte'] for x in RO._partes(destino)]


def le_anos(quais, anos, fonte, ultima, raio, pasta):
    """Lê os anos, um mês de cada vez. Cada mês é gravado em `pasta` ao ficar pronto; com todos, o ano vira a parte 'banco AAAA'
    ({'valores', 'distâncias', 'sem', 'ano'}) e os meses são apagados."""
    import programa_fase1_d39 as PG
    estacoes = sorted({p for ps in quais.values() for p in ps})

    def um_mes(ano, dias):
        pedidos = {v: {n: dias for n, _a, _b in ps} for v, ps in quais.items()}
        cov, rel = LC.ler(estacoes, pedidos, fonte, ultima, raio)
        return {'ano': ano, 'leitor': LC.sha_do_codigo(), 'última': str(ultima), 'raio': raio, 'primeiro': int(dias[0]), 'dias': len(dias), 'distâncias': rel['mais_próximo'], 'sem': rel['dias_sem_produto'],
                'valores': {(v, prod): ([n for n, _a, _b in quais[v]], np.array([s[n].valor for n, _a, _b in quais[v]]))
                            for v, produtos in cov.items() for prod, s in produtos.items()}}

    for ano in anos:
        def fazer(ano=ano):
            return monta_ano([PG.parte(pasta, f'{MES}{ano}-{mes:02d}', chave_do_mes(quais, ano, mes, ultima, raio), lambda dias=dias: um_mes(ano, dias))
                              for mes, dias in meses_do_ano(ano, ultima)])
        PG.parte(pasta, f'banco {ano}', chave_do_ano(quais, ano, ultima, raio), fazer, lambda x: bool(x['sem']))
        apaga_meses(pasta, {ano})


def sem_produto(modelo, ano):
    """A parte de um ano de antes do ERA5-Land: os mesmos pontos, variáveis e produtos de `modelo` (uma parte lida), tudo sem valor."""
    ini = date(ano, 1, 1).toordinal()
    dias = date(ano + 1, 1, 1).toordinal() - ini
    return dict(modelo, ano=ano, primeiro=ini, dias=dias, sem={}, **{'distâncias': {}},
                valores={k: (nomes, np.full((len(nomes), dias), np.nan)) for k, (nomes, _x) in modelo['valores'].items()})


def do_banco(estacoes, pedidos, anos, ultima):
    """A saída do leitor_covariaveis_d39.ler, tirada do banco. anos: função ano → a parte 'banco AAAA' (só um ano na memória de cada vez)."""
    ponto = {st: nome(a, b) for st, a, b in estacoes}
    pedidos = {v: {st: np.unique(np.asarray(d, np.int32)) for st, d in sorted(p.items())} for v, p in sorted(pedidos.items())}
    out = {v: {} for v in pedidos}
    guardado, sem, distancias = {}, {}, {}
    quais = sorted({date.fromordinal(int(x)).year for p in pedidos.values() for d in p.values() if len(d) for x in (d[0], d[-1])})
    for ano in range(quais[0], quais[-1] + 1) if quais else ():
        um = None
        for v, por_est in pedidos.items():
            for produto in ('ERA5-Land',) + (('CHIRPS',) if v == P and ultima is not None else ()):
                lugar = tab = None
                for st, dias in por_est.items():
                    a, b = np.searchsorted(dias, (date(ano, 1, 1).toordinal(), date(ano + 1, 1, 1).toordinal()))
                    if a == b:
                        continue
                    if um is None:
                        um = anos(ano)
                    if tab is None:
                        nomes, tab = um['valores'][(v, produto)]
                        lugar = {n: i for i, n in enumerate(nomes)}
                        ha = np.zeros(um['dias'], bool)
                    if ponto[st] not in lugar:
                        raise ValueError(f'banco das covariáveis: {v}: a coordenada da estação {st} não está no banco')
                    k = dias[a:b] - um['primeiro']
                    if k[-1] >= um['dias']:
                        raise ValueError(f'banco das covariáveis: {v}: dia pedido depois do fim do banco ({ano})')
                    x = tab[lugar[ponto[st]]][k]
                    ha[k] = True
                    guardado.setdefault((v, produto), {}).setdefault(st, []).append(x)
                    km = um['distâncias'].get((produto, v, ponto[st]))
                    if km:
                        distancias[(produto, v, st)] = max(km, distancias.get((produto, v, st), 0.0))
                if tab is not None:                                    # dia pedido em que o produto não tem valor em ponto nenhum
                    d = np.flatnonzero(ha & np.isnan(tab).all(axis=0)) + um['primeiro']
                    if produto == 'CHIRPS':
                        d = [x for x in d.tolist() if LC.PT.dia_do_chirps(date.fromordinal(x), ultima) is not None]
                    if len(d):
                        sem[(produto, v)] = sem.get((produto, v), 0) + len(d)
    for (v, produto), por_est in guardado.items():
        for st, xs in por_est.items():
            d = pedidos[v][st]
            z = np.zeros(len(d), np.int16)
            out[v].setdefault(produto, {})[st] = CP.Serie(d, np.concatenate(xs), z, z.copy())
    return out, {'mais_próximo': distancias, 'dias_sem_produto': sem}


class Banco:
    """Entra no lugar da fonte do Earth Engine no programa: lê as partes 'banco AAAA' de uma pasta, com o SHA-256 conferido."""
    SÓ_ESTAÇÕES = True                               # [26/12/2026] não tem os pixels da grade: o programa pede a fonte dos pixels à parte

    def __init__(self, pasta):
        self.pasta = pasta

    def ler(self, estacoes, pedidos, ultima, raio):
        import programa_fase1_d39 as PG

        def lido(a):
            um = PG.carrega(self.pasta, f'banco {a}')
            if (um['leitor'], um['raio']) != (LC.sha_do_codigo(), raio) or (ultima is not None and um['última'] != str(ultima)):
                raise ValueError(f'banco das covariáveis: {a}: lido com outro leitor, outra data final ou outro raio')
            return um
        primeiro = []                                  # a parte do primeiro ano: o molde dos anos de antes do ERA5-Land

        def ano(a):
            if a >= ANO_INICIAL:
                return lido(a)
            if not primeiro:
                primeiro.append(lido(ANO_INICIAL))
            return sem_produto(primeiro[0], a)
        return do_banco(estacoes, pedidos, ano, ultima)


def confere_banco(pasta, quais=None, anos=None, ultima=None, raio=None):
    """ValueError se faltar algum ano, ou se ele foi lido com outros pontos, outro leitor, outra data final ou outro raio (tudo está na chave)."""
    import programa_fase1_d39 as PG
    import regras_producao_d39 as RG
    import rodada_fase1_d39 as RO
    quais = pontos_fixados() if quais is None else quais
    ultima = PG.DATA_FINAL if ultima is None else ultima
    raio = RG.regras()['raio_da_terra_km'] if raio is None else raio
    tem = {x['parte']: x for x in RO._partes(pasta)}

    def bom(a):
        x = tem.get(f'banco {a}')
        return x is not None and x['chave'] == chave_do_ano(quais, a, ultima, raio) and PG._conferido(pasta, x)      # o arquivo, pelo SHA-256
    ruins = [a for a in anos or range(ANO_INICIAL, ultima.year + 1) if not bom(a)]
    if ruins:
        raise ValueError(f'banco das covariáveis: {len(ruins)} ano(s) faltam ou são de outro pedido: {ruins[:5]}')


def confere_pedido(p):
    """Os blocos [[ano inicial, ano final]] do pedido {"pode", "codigo_sha256", "blocos", "continua_da_rodada"}, ou ValueError. continua_da_rodada: null, ou
    o número da rodada do banco cujos anos prontos entram na junção (não se lê de novo)."""
    import programa_fase1_d39 as PG
    if set(p) != {'pode', 'codigo_sha256', 'blocos', 'continua_da_rodada'} or not str(p['pode'] or '').strip():
        raise ValueError('pedido do banco: tem de trazer {"pode", "codigo_sha256", "blocos", "continua_da_rodada"}, com o "pode" do responsável')
    if p['codigo_sha256'] != PG.codigo_sha():
        raise ValueError(f'pedido do banco: o código não é o revisado (aqui {PG.codigo_sha()})')
    anos = [a for x, y in p['blocos'] for a in range(x, y + 1)]
    if not anos or len(set(anos)) != len(anos) or min(anos) < ANO_INICIAL or max(anos) > PG.DATA_FINAL.year:
        raise ValueError(f'pedido do banco: anos repetidos, vazios ou fora de {ANO_INICIAL} a {PG.DATA_FINAL.year}')
    c = p['continua_da_rodada']
    if c is not None and not (isinstance(c, str) and c.isascii() and c.isdigit()):
        raise ValueError('pedido do banco: continua_da_rodada é null ou o número da rodada, entre aspas')
    return p['blocos']


def confere_repetidos(blocos, anterior):
    """ValueError se o pedido relê um ano que a rodada anterior já guardou: relido, ele pode mudar na última casa, e a junção pararia no fim."""
    import rodada_fase1_d39 as RO
    tem = {x['parte'] for x in RO._partes(anterior)}
    outra_vez = [a for x, y in blocos for a in range(x, y + 1) if f'banco {a}' in tem]
    if outra_vez or not tem:
        raise ValueError(f'pedido do banco: anos já lidos na rodada anterior: {outra_vez}' if tem else 'pedido do banco: a rodada anterior não tem ano nenhum')


def principal(args):
    if args[:1] == ['confere'] and len(args) == 2:
        import json
        with open(args[1], encoding='utf-8') as f:
            p = json.load(f)
        print('blocos=' + json.dumps([f'{a} {b}' for a, b in confere_pedido(p)]))
        print('continua=' + (p['continua_da_rodada'] or ''))
        return 0
    if args[:1] == ['repetidos'] and len(args) == 3:
        import json
        with open(args[1], encoding='utf-8') as f:
            confere_repetidos(confere_pedido(json.load(f)), args[2])
        return 0
    if args[:1] == ['meses'] and len(args) == 5:
        semeia_meses(args[3], args[4], range(int(args[1]), int(args[2]) + 1))
        return 0
    if args[:1] == ['junta'] and len(args) >= 3:
        print('\n'.join(junta(args[1], args[2:])))
        return 0
    if len(args) != 4 or args[0] != 'le':
        print(__doc__.rsplit('Uso: ', 1)[1])
        return 2
    import programa_fase1_d39 as PG
    import regras_producao_d39 as RG
    import rodada_fase1_d39 as RO
    pasta = args[3]
    os.makedirs(pasta, exist_ok=True)
    le_anos(pontos_fixados(), range(int(args[1]), int(args[2]) + 1), RO._fonte_do_ee(), PG.DATA_FINAL, RG.regras()['raio_da_terra_km'], pasta)
    return 0


if __name__ == '__main__':
    sys.exit(principal(sys.argv[1:]))
