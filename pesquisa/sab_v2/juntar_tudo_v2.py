"""[26/12/2026] O programa que junta tudo antes da gravação do SAB_V2 de 1961-2025 (CONTINUAR_AQUI: "escolhe a grade
própria ou o BR-DWGD em cada pixel, gera a lista PONTOS_PENDENTES e percorre os 780 meses"). Não grava imagem: entrega cada mensal a quem chama.
[26/12/2026, riscos do V2] Corrigido com o "pode" do responsável de 26/12 10:28:10 UTC, com o teste escrito antes (teste_juntar_tudo_v2.py):
  - a fonte de cada uma das 8 bandas, também do déficit de pressão de vapor e da evapotranspiração de referência, é a do quadro_d39
    (quadro(...)['fontes'][curto][período]); onde ela é 'BR-DWGD', o valor é o do brdwgd_d39.ler_dias, que já o calcula das variáveis do
    BR-DWGD (ET-1 e BRD-1); nada é refeito da mistura; as duas entram na lista PONTOS_PENDENTES_AAAA.csv (PP-2);
  - o módulo do solo e da água recebe a grade já misturada, a mesma que é entregue (E3 e E-1);
  - o pixel vazio é contado por mês e por variável (PIXELS_VAZIOS.csv); nada é preenchido;
  - o aviso do vento no Sul vai em todos os meses se o V2 leva, em qualquer período, o vento ou a evapotranspiração de referência do BR-DWGD no
    Sul (nº 407: "na evapotranspiração de referência e na entrega, com o aviso");
  - BRD-1: antes do 1º mês, o `confere_br` confere a série inteira nos pixels que recebem o BR-DWGD e o `montar` exige o resultado; na
    montagem, o `ler_br` para se o valor do autor nos pixels B não é o que a conferência guardou.
  - [26/12/2026] o `ler_br` para também se, em algum mês, o que o SAB_V1 ou o autor entregam nos pixels conferidos não é o da conferência
    (SHA-256 por mês): para se o valor que seria entregue nesses pixels mudou (o que o autor retirou depois; o mês sem o arquivo dos
    pixels B). Mudança só no autor, num pixel A, não para, porque o entregue é o do SAB_V1;
  - [26/12/2026] ET-1: onde a conta e as variáveis dela vêm de fontes diferentes em algum pixel, todos os meses levam o aviso_fontes.
Regras que só repete: o que não está em `fontes` é 'própria'; a montagem é a do montagem_v2.
Leituras deste programa (⚠, declaradas na revisão): o cabeçalho do CSV é 'variavel,latitude,longitude', com 4 casas; a conferência da BRD-1 lê o Earth
Engine uma vez a mais que a montagem (custo declarado); o BR-DWGD é calculado em toda a máscara (a imagem do dia já vem
inteira do Earth Engine), para poder contar o pixel vazio da grade própria que o BR-DWGD teria."""
import calendar
import csv
import hashlib
import io
import json
import os
import shutil
from datetime import date

import numpy as np

import brdwgd_d39 as BR
import montagem_v2 as M
import quadro_d39 as Q

BANDAS = Q.VARIAVEIS                                   # as 8 bandas da grade, cada uma com a sua fonte no quadro
COLUNAS_VAZIOS = ('ano', 'mês', 'variável', 'pixels_dia', 'vazios_na_própria_com_BR_DWGD', 'vazios_nas_duas', 'sem_BR_DWGD')
CONTAS_VAZIOS = COLUNAS_VAZIOS[4:]
AGUA = 'agua_solo'
CONFERENCIA = 'CONFERENCIA_BRDWGD_montagem'            # .csv (a tabela) e .json (o que foi conferido); os mesmos nomes do brdwgd_d39.rodar


def meses(de=1961, ate=2025):
    return [(a, m) for a in range(de, ate + 1) for m in range(1, 13)]


def periodo(ano):
    for nome, a, b in Q.PERIODOS:
        if a <= ano <= b:
            return nome
    raise ValueError(f'{ano}: fora dos períodos do quadro')


def do_brdwgd(fontes, ano, forma):
    """{curto: bool na forma da grade, True onde o pixel é do BR-DWGD neste ano}. Variável sem fonte no quadro é erro, não 'própria'."""
    per, out = periodo(ano), {}
    for c in BANDAS:
        if c not in fontes or per not in fontes[c]:
            raise ValueError(f'o quadro não traz a fonte de {c} em {per}')
        a = np.zeros(forma, bool)
        for p, f in fontes[c][per].items():
            if f not in ('BR-DWGD', 'própria'):
                raise ValueError(f'fonte desconhecida em {c}, {per}, pixel {p}: {f!r}')
            a[p] = f == 'BR-DWGD'
        out[c] = a
    return out


# ------------------------------------------------------------------------------------------------ as duas fontes, por dia
def _sha(caminho):
    h = hashlib.sha256()
    with open(caminho, 'rb') as f:
        for pedaco in iter(lambda: f.read(1 << 20), b''):
            h.update(pedaco)
    return h.hexdigest()


def ler_grade(pasta, meses_da_grade):
    """data → {curto: campo} da grade própria já gravada (a lista 'meses' do grade_meses_d39.rodar), um mês de cada vez na memória."""
    por_mes = {x['mês']: x for x in meses_da_grade}
    guardado = [None, None]

    def dia(d):
        nome = f'{d.year:04d}-{d.month:02d}'
        if guardado[0] != nome:
            if nome not in por_mes:
                raise ValueError(f'{d}: sem a grade do mês {nome}')
            x = por_mes[nome]
            cam = os.path.join(pasta, x['arquivo'])
            if _sha(cam) != x['sha256']:
                raise ValueError(f"{x['arquivo']}: o SHA-256 não é o do manifesto")
            with np.load(cam) as z:
                guardado[:] = [nome, ({int(n): i for i, n in enumerate(z['dias'])}, {c: z[c] for c in BANDAS})]
        onde, bandas = guardado[1]
        t = onde[d.toordinal()]
        return {c: bandas[c][t] for c in BANDAS}
    return dia


def _resumo_dos_valores(valores, colunas):
    """SHA-256 dos valores que vêm do SAB_V1 e do autor (a evapotranspiração de referência e o déficit saem deles), nos pixels `colunas`."""
    h = hashlib.sha256()
    for c in (*BR.CURTOS, 'u2'):
        x = np.ascontiguousarray(np.asarray(valores[c], np.float32)[:, colunas])
        h.update(np.where(np.isnan(x), np.float32(np.nan), x).tobytes())
    return h.hexdigest()


def _mesmos_valores(conferido, mes, pixels, valores):
    """BRD-1: para se o mês lido agora, nos pixels conferidos, não é o da conferência."""
    if not conferido['pixels']:
        return
    agora = {tuple(p): i for i, p in enumerate(pixels.tolist())}
    colunas = [agora.get(tuple(p)) for p in conferido['pixels']]
    esperado = conferido.get('valores_sha256', {}).get(mes)
    if esperado is None:
        raise ValueError(f'BRD-1: a conferência não guarda o resumo dos valores de {mes}; confira de novo antes de montar')
    if None in colunas or _resumo_dos_valores(valores, colunas) != esperado:
        raise ValueError(f'BRD-1: o que o SAB_V1 ou o autor entregam agora não é o conferido em {mes}; confira de novo antes de montar')


def _como_na_conferencia(conferido, pasta, mes, dias, lido):
    """BRD-1: nos pixels B o valor vem da coleção viva do autor. Para se o lido agora não é o guardado (com SHA-256) pelo confere_br."""
    for x in conferido['autor_nos_B']:
        if x['mês'] != mes:
            continue
        cam = os.path.join(pasta, x['arquivo'])
        if _sha(cam) != x['sha256']:
            raise ValueError(f"{x['arquivo']}: o SHA-256 não é o da conferência")
        agora = {tuple(p): i for i, p in enumerate(lido['pixels'])}
        with np.load(cam) as z:
            if z['dias'].tolist() != [d.toordinal() for d in dias]:
                raise ValueError(f"{x['arquivo']}: os dias não são os do mês {mes}")
            onde = [(k, agora[tuple(p)]) for k, p in enumerate(z['pixels'].tolist()) if tuple(p) in agora]
            if len(onde) != len(z['pixels']):
                raise ValueError(f'BRD-1: a leitura da montagem não traz todos os pixels B conferidos em {mes}')
            de, para = [k for k, _ in onde], [i for _, i in onde]
            for v in BR.AUTOR:
                if not np.array_equal(z[v][:, de], lido[v][:, para], equal_nan=True):
                    raise ValueError(f'BRD-1: a coleção do autor mudou depois da conferência ({v}, {mes}); confira de novo antes de montar')


def ler_br(fonte, mascara, altitude, regiao, regras, conferido, pasta):
    """data → {curto: campo} do BR-DWGD em todos os pixels da máscara (NaN fora), pelo brdwgd_d39.ler_dias, um mês de cada vez.
    `conferido` e `pasta`: o resultado e a pasta do confere_br, contra os quais o valor dos pixels B é comparado em cada mês lido."""
    pix = np.argwhere(mascara)
    guardado = [None, None]

    def dia(d):
        nome = (d.year, d.month)
        if guardado[0] != nome:
            dias = [date(d.year, d.month, k) for k in range(1, calendar.monthrange(d.year, d.month)[1] + 1)]
            r = BR.ler_dias(pix, dias, fonte, altitude, regiao, regras)
            _como_na_conferencia(conferido, pasta, f'{d.year:04d}-{d.month:02d}', dias, r['autor_nos_B'])
            _mesmos_valores(conferido, f'{d.year:04d}-{d.month:02d}', pix, r['valores'])
            guardado[:] = [nome, r['valores']]
        out = {}
        for c in BANDAS:
            cheio = np.full(mascara.shape, np.nan)
            cheio[pix[:, 0], pix[:, 1]] = guardado[1][c][d.day - 1]
            out[c] = cheio
        return out
    return dia


def campos_misturados(grade, br_dwgd, br, data, mascara):
    """(as 8 bandas do dia, cada uma pela fonte do pixel; {curto: (vazios na própria com BR-DWGD, vazios nas duas, sem BR-DWGD)})."""
    g, b = grade(data), br_dwgd(data)
    out, vazios = {}, {}
    for c in BANDAS:
        x, y = np.asarray(g[c], float), np.asarray(b[c], float)
        out[c] = np.where(br[c], y, x)
        propria = mascara & ~br[c] & np.isnan(x)
        vazios[c] = (int((propria & ~np.isnan(y)).sum()), int((propria & np.isnan(y)).sum()), int((mascara & br[c] & np.isnan(y)).sum()))
    return out, vazios


def misturam_fontes(do_br, mascara):
    """ET-1: True se, em algum período e pixel da máscara, a conta (evapotranspiração de referência; déficit de pressão de vapor) e as
    variáveis que entram nela não vêm todas da mesma fonte. `do_br`: um do_brdwgd por período."""
    contas = (('tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'eto'), ('tasmax', 'tasmin', 'hurs', 'vpd'))
    for x in do_br:
        for nomes in contas:
            juntos = np.stack([x[c] for c in nomes])
            if bool((juntos.any(axis=0) & ~juntos.all(axis=0) & mascara).any()):
                return True
    return False


# ------------------------------------------------------------------------------------------------ pendentes e contagens
def lista_pendentes(br, mascara, lat, lon):
    s = io.StringIO()
    w = csv.writer(s, lineterminator='\n')
    w.writerow(('variavel', 'latitude', 'longitude'))
    for c in BANDAS:
        for i, j in np.argwhere(br[c] & mascara):
            w.writerow((c, f'{float(lat[i, j]):.4f}', f'{float(lon[i, j]):.4f}'))
    return s.getvalue().encode('utf-8')


def grava_pendentes(pasta, ano, conteudo):
    """Escreve PONTOS_PENDENTES_AAAA.csv; se já existe com outro conteúdo, para (não troca calado)."""
    caminho = os.path.join(pasta, f'PONTOS_PENDENTES_{ano:04d}.csv')
    if os.path.exists(caminho):
        with open(caminho, 'rb') as f:
            if f.read() != conteudo:
                raise ValueError(f'{caminho}: já existe com outro conteúdo')
    else:
        with open(caminho, 'wb') as f:
            f.write(conteudo)
    return caminho


def _le_csv(caminho, colunas):
    if not os.path.exists(caminho):
        return []
    with open(caminho, encoding='utf-8', newline='') as f:
        leitor = csv.DictReader(f)
        if tuple(leitor.fieldnames or ()) != tuple(colunas):
            raise ValueError(f'{caminho}: existe e não tem as colunas esperadas; não escrevo por cima')
        return list(leitor)


def _grava_csv(caminho, colunas, linhas):
    with open(f'{caminho}.parcial', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, colunas, lineterminator='\n')
        w.writeheader()
        w.writerows(linhas)
    os.replace(f'{caminho}.parcial', caminho)


def _guarda_vazios(pasta, ano, mes, pixels_dia, do_mes):
    caminho = os.path.join(pasta, 'PIXELS_VAZIOS.csv')
    linhas = {(int(x['ano']), int(x['mês']), x['variável']): x for x in _le_csv(caminho, COLUNAS_VAZIOS)}
    for c in BANDAS:
        linhas[ano, mes, c] = dict(zip(COLUNAS_VAZIOS, (ano, mes, c, pixels_dia, *do_mes[c])))
    _grava_csv(caminho, COLUNAS_VAZIOS, [linhas[k] for k in sorted(linhas)])


# ------------------------------------------------------------------------------------------------ a conferência da BRD-1, antes do 1º mês
def pixels_do_brdwgd(fontes, forma, mascara):
    """bool na forma: os pixels da máscara que recebem o BR-DWGD em alguma banda e algum período."""
    out = np.zeros(forma, bool)
    for _n, a, _b in Q.PERIODOS:
        for x in do_brdwgd(fontes, a, forma).values():
            out |= x
    return out & mascara


def confere_br(fonte, fontes, altitude, regiao, regras, mascara, pasta, serie=None):
    """BRD-1: a igualdade do SAB_V1 com a coleção do autor (±0,01, fora dos pixels B) na série inteira e nos pixels que recebem o BR-DWGD, antes
    da montagem, pela conta do brdwgd_d39.ler_dias, um mês de cada vez. Guarda a tabela (com as contagens da BR-1), a lista das diferenças, os
    valores lidos do autor nos pixels B (um arquivo por mês, com SHA-256) e o .json que o `montar` exige. Depois de ler tudo, ValueError se
    algum valor passar."""
    serie = meses() if serie is None else list(serie)
    pix = np.argwhere(pixels_do_brdwgd(fontes, mascara.shape, mascara))
    tabela = {v: dict.fromkeys(BR.COLUNAS[1:], 0) for v in BR.AUTOR}
    diferencas, nos_b, faltam, resumos = [], [], {'SAB_V1': 0, 'BR-DWGD': 0}, {}
    for ano, mes in serie if len(pix) else ():
        dias = [date(ano, mes, k) for k in range(1, calendar.monthrange(ano, mes)[1] + 1)]
        r = BR.ler_dias(pix, dias, fonte, altitude, regiao, regras)
        resumos[f'{ano:04d}-{mes:02d}'] = _resumo_dos_valores(r['valores'], slice(None))
        for x in r['conferência']:
            t = tabela[x['variável']]
            for c in BR.COLUNAS[1:]:
                t[c] = max(t[c], x[c]) if c == 'maior_diferença' else t[c] + x[c]
        diferencas += r['diferenças']
        for c in faltam:
            faltam[c] += int(r['dias_sem_imagem'][c])
        b = dict(r['autor_nos_B'])
        onde = b.pop('pixels')
        if onde:
            nome = f'BRDWGD_AUTOR_NOS_B_{ano:04d}_{mes:02d}.npz'
            np.savez_compressed(os.path.join(pasta, nome), pixels=np.array(onde, np.int32), dias=np.array([d.toordinal() for d in dias], np.int32), **b)
            nos_b.append({'mês': f'{ano:04d}-{mes:02d}', 'arquivo': nome, 'sha256': _sha(os.path.join(pasta, nome))})
    diferentes = int(sum(x['diferentes'] for x in tabela.values()))
    _grava_csv(os.path.join(pasta, f'{CONFERENCIA}.csv'), BR.COLUNAS, [{'variável': v, **x} for v, x in tabela.items()])
    _grava_csv(os.path.join(pasta, 'DIFERENCAS_BRDWGD_montagem.csv'), BR.COLUNAS_DIF, diferencas)
    out = {'meses': [[a, m] for a, m in serie], 'pixels': pix.tolist(), 'diferentes': diferentes, 'dias_sem_imagem': faltam, 'autor_nos_B': nos_b,
           'valores_sha256': resumos}
    with open(os.path.join(pasta, f'{CONFERENCIA}.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False)
    if diferentes:
        raise ValueError(f'BRD-1: {diferentes} valores do SAB_V1 diferem do BR-DWGD do autor em mais de ±0,01 fora dos pixels B; a lista está '
                         f'em DIFERENCAS_BRDWGD_montagem.csv')
    return out


def exige_conferencia(conferido, pixels, serie):
    """Para se a conferência da BRD-1 não existe, achou diferença ou não cobre a série e os pixels que recebem o BR-DWGD."""
    if not conferido:
        raise ValueError('BRD-1: sem a conferência do SAB_V1 com o BR-DWGD (confere_br); não monto')
    if conferido['diferentes']:
        raise ValueError(f"BRD-1: a conferência achou {conferido['diferentes']} valores fora de ±0,01; não monto")
    faltam = set(serie) - {tuple(x) for x in conferido['meses']}
    if faltam:
        raise ValueError(f'BRD-1: a conferência não cobre {len(faltam)} mês(es) da série; não monto')
    fora = {tuple(p) for p in np.argwhere(pixels).tolist()} - {tuple(p) for p in conferido['pixels']}
    if fora:
        raise ValueError(f'BRD-1: {len(fora)} pixel(s) que recebem o BR-DWGD não foram conferidos; não monto')


# ------------------------------------------------------------------------------------------------ a junta de tudo
def montar(lista, fontes, grade, br_dwgd, agua, versao, pasta, forma, mascara, lat, lon, sul, entrega, feitos=(), conferido=None, serie=None):
    """Monta os meses de `lista` e entrega cada imagem mensal a `entrega`. grade(d) e br_dwgd(d): as 8 bandas (ler_grade e ler_br);
    agua(campos_grade): o agua_solo_v2.Campos, que recebe a grade já misturada; `sul`: bool na forma, True no pixel da região Sul.
    `feitos`: {(ano, mês)} já entregues, pulados. `conferido`: o resultado do confere_br, que tem de cobrir a `serie` (sem dizer, os 780 meses)
    e os pixels do BR-DWGD. Devolve a contagem da mínima maior que a máxima e a dos pixels vazios desta chamada."""
    exige_conferencia(conferido, pixels_do_brdwgd(fontes, forma, mascara), meses() if serie is None else serie)
    contagens, anos = {}, {}
    total = {c: dict.fromkeys(CONTAS_VAZIOS, 0) for c in BANDAS}
    do_sul = [do_brdwgd(fontes, a, forma) for _n, a, _b in Q.PERIODOS]     # nº 407: o aviso vale onde o vento do BR-DWGD entra, na entrega
    aviso_no_sul = any(bool(((x['u2'] | x['eto']) & sul & mascara).any()) for x in do_sul)   # ou na evapotranspiração de referência
    aviso_de_fontes = misturam_fontes(do_sul, mascara)          # ET-1: como o do Sul, em todos os meses
    for ano, mes in lista:
        if (ano, mes) in feitos:
            continue
        if ano not in anos:
            br = do_brdwgd(fontes, ano, forma)
            anos = {ano: (br, grava_pendentes(pasta, ano, lista_pendentes(br, mascara, lat, lon)))}
        br, pendentes = anos[ano]
        do_dia = {}

        def campos(d, br=br, do_dia=do_dia):
            out, do_dia[d] = campos_misturados(grade, br_dwgd, br, d, mascara)
            return out
        solo = agua(campos)
        mensal = M.montar_mes(ano, mes, solo.grade, solo, lambda d: 'definitiva', versao, pendentes, forma,
                              propria=lambda d, br=br: {'tasmax': ~br['tasmax'], 'tasmin': ~br['tasmin']}, contagens=contagens,
                              u2_do_brdwgd_no_sul=aviso_no_sul, fontes_misturadas=aviso_de_fontes, caminho_contagens=os.path.join(pasta, 'MINIMA_MAIOR_CONTAGENS.csv'),
                              mascara=mascara)
        entrega(mensal)
        do_mes = {c: tuple(int(sum(v[c][i] for v in do_dia.values())) for i in range(3)) for c in BANDAS}
        _guarda_vazios(pasta, ano, mes, int(mascara.sum()) * len(do_dia), do_mes)
        for c in BANDAS:
            for i, nome in enumerate(CONTAS_VAZIOS):
                total[c][nome] += do_mes[c][i]
        os.makedirs(os.path.join(pasta, AGUA), exist_ok=True)
        solo.grava(os.path.join(pasta, AGUA, f'AGUA_SOLO_{ano:04d}_{mes:02d}.csv'))
    return {'contagens': contagens, 'vazios': total}


def junta_contagens(destino, origens):
    """Junta em `destino` as contagens, os pendentes e a água de vários trabalhos. O mesmo mês (ou ano) com outro conteúdo para."""
    def por_chave(nome, colunas, chaves):
        linhas = {}
        for pasta in (destino, *origens):
            for x in _le_csv(os.path.join(pasta, nome), colunas):
                k = tuple(int(x[c]) if c in ('ano', 'mês') else x[c] for c in chaves)
                if linhas.setdefault(k, x) != x:
                    raise ValueError(f'{nome}: {k} diferente em {pasta}')
        if linhas:
            _grava_csv(os.path.join(destino, nome), colunas, [linhas[k] for k in sorted(linhas)])

    def copia(sub, comeco):
        for pasta in origens:
            de = os.path.join(pasta, sub)
            for nome in sorted(os.listdir(de)) if os.path.isdir(de) else ():
                if not (nome.startswith(comeco) and nome.endswith('.csv')):
                    continue
                para = os.path.join(destino, sub, nome)
                os.makedirs(os.path.dirname(para), exist_ok=True)
                if not os.path.exists(para):
                    shutil.copyfile(os.path.join(de, nome), para)
                elif _sha(para) != _sha(os.path.join(de, nome)):
                    raise ValueError(f'{nome}: diferente em {pasta}')
    por_chave('PIXELS_VAZIOS.csv', COLUNAS_VAZIOS, ('ano', 'mês', 'variável'))
    por_chave('MINIMA_MAIOR_CONTAGENS.csv', M.COLUNAS_CONTAGEM, ('ano', 'mês'))
    copia('', 'PONTOS_PENDENTES_')
    copia(AGUA, 'AGUA_SOLO_')


def tabela_agua(pasta):
    """A tabela do solo e da água somando os meses guardados: por banda e região, o valor médio antes e depois e a diferença."""
    soma = {}
    de = os.path.join(pasta, AGUA)
    for nome in sorted(os.listdir(de)):
        with open(os.path.join(de, nome), encoding='utf-8', newline='') as f:
            for x in csv.DictReader(f):
                n = int(x['pixels_dia'])
                s = soma.setdefault((x['banda'], x['região']), [x['unidade'], x['aviso'], 0, 0, 0.0, 0.0])
                s[2] += n
                s[3] += int(x['afetados'])
                s[4] += float(x['média_antes']) * n
                s[5] += float(x['média_depois']) * n
    out = []
    for (banda, regiao), (unidade, aviso, n, af, antes, depois) in sorted(soma.items()):
        a, p = (antes / n, depois / n) if n else (0.0, 0.0)
        out.append({'banda': banda, 'região': regiao, 'unidade': unidade, 'pixels_dia': n, 'afetados': af, 'afetados_%': round(100 * af / n, 2) if n else 0.0,
                    'média_antes': a, 'média_depois': p, 'viés': p - a, 'viés_%': round(100 * (p - a) / abs(a), 2) if a else '', 'aviso': aviso})
    return out
