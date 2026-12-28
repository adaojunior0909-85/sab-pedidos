"""[27/12/2026] Linha 5 da lista única (CONTINUAR_AQUI, nº 504), para depois da fase 1 aprovada: a montagem dos 780 meses de 1961 a 2025 do SAB_V2 e a
comparação SAB_V1 × SAB_V2 (PROTOCOLO_COMPARACAO_V1_V2.md), em blocos de anos, na fila do GitHub. Não grava no Earth Engine: só lê. Nenhuma conta nova:
  preparo:  a fonte de cada pixel (QUADRO_PIXELS, conferido com o QUADRO_CONTAGENS), a máscara, a região e a altitude da rodada final; os mapas da porosidade e da
            aridez, as séries das bacias e o teste do R2A (mapas_r2a_d39, agua_solo_v2); se ele não passar, fica o R2 (nº 415);
  brd1:     a conferência do SAB_V1 com a coleção do autor (juntar_tudo_v2.confere_br), um bloco de anos por trabalho;
  montagem: um bloco de anos: cada mês pelo juntar_tudo_v2.montar, conferido como o gravador confere (gravar_v2_ee), somado na comparação e solto; só começa com a BRD-1 dos
            780 meses inteira;
  fecha:    junta os anos: COMPARACAO_A, COMPARACAO_B (as regras são as do medidas_b_d39), CONTAGEM_V1 (nº 453), MINIMA_MAIOR_CONTAGENS (nº 408 e 423), PIXELS_VAZIOS, AGUA_SOLO, PONTOS_PENDENTES, IMAGENS_SHA256 e os totais do
            mês por pixel e a umidade do solo de cada dia nas células, para a parte B.
Cada ano é uma parte (programa_fase1_d39.parte), e a junta é sempre dos mesmos 65 anos, em ordem, e por isso não depende de quantos trabalhos houve. O que está pronto só não
se refaz dentro do mesmo trabalho: o pacote sobe só no fim, e o trabalho que cai ou é cortado aos 325 minutos perde os anos que fez.
As imagens mensais não são guardadas (cerca de 130 GB sem comprimir): fica o SHA-256 de cada uma, para a gravação provar que grava a mesma,
e o tamanho dos dois GeoTIFF dela, para a estimativa do bucket.
O que o programa não escolhe, e para com a mensagem:
  - qual SAB_V1 entra na comparação: 'banco' (o que está gravado) ou 'entregue' (com as correções da rotina dos pedidos);
  - o que fazer se o R2A passar e houver pixel da máscara sem aridez (o SAB_V1 não tem valor nele).
Leituras declaradas (⚠, para a revisão):
  ⚠ o tempo por ano ainda não foi medido; por isso o recomendado são 22 trabalhos (EXEMPLO): até 3 anos em cada um, um por processo;
  ⚠ a comparação usa o V2 já no passo gravado (decodificado da imagem mensal), nos pixels da máscara do D39;
  ⚠ o fator do escoamento subsuperficial fora da máscara é ignorado (lá as 16 bandas saem vazias);
  ⚠ os totais do mês para a parte B somam os dias com valor e levam o número deles; o mês incompleto segue a PB-2 do medidas_b_d39;
  ⚠ nada sai aberto: o que pode sair desta rodada ainda não foi decidido (o nº 489 é da rodada final do D39).
Teste: teste_fila_montagem_v2.py, escrito antes. Nenhum módulo da conta importa este arquivo.
Uso, pelo arquivo da fila: `confere PEDIDO`; `preparo|brd1|montagem|fecha PEDIDO PASTA PROCESSOS MALHAS PEÇAS SAÍDA [k]`."""
import csv
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import types
from datetime import date, timedelta

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, AQUI)
import agua_solo_v2 as AS                                                              # noqa: E402
import brdwgd_d39 as BR                                                                # noqa: E402
import climas_d39 as CL                                                                # noqa: E402
import comparacao_v1_v2_d39 as C                                                       # noqa: E402
import contagem_v1_d39 as CV                                                           # noqa: E402
import decodificacao_v2 as D                                                           # noqa: E402
import fila_final_d39 as FF                                                            # noqa: E402
import grade_d39 as GR                                                                 # noqa: E402
import gravar_v2_ee as GV                                                              # noqa: E402
import juntar_tudo_v2 as J                                                             # noqa: E402
import mapas_r2a_d39 as R                                                              # noqa: E402
import mascara_d39 as MA                                                               # noqa: E402
import medidas_b_d39 as MB                                                             # noqa: E402

F, GM, PG, Q = FF.F, FF.GM, FF.PG, J.Q
CAMPOS = ('pode', 'fase_1_aprovada', 'codigo_sha256', 'final_da_rodada', 'blocos_da_grade', 'trabalhos', 'sab_v1_da_comparação')
EXEMPLO = {'pode': '', 'fase_1_aprovada': '', 'codigo_sha256': '', 'final_da_rodada': '', 'blocos_da_grade': "os 'blocos' do pedido da rodada final", 'trabalhos': 22,
           'sab_v1_da_comparação': ''}                                                 # falta preencher; do jeito que está, não passa no confere_pedido
QUAL_V1 = ('banco', 'entregue')
ANOS = tuple(range(1961, 2026))
ETAPAS = ('preparo', 'brd1', 'montagem', 'fecha')
DIAS_POR_VEZ = 5                                                                       # na comparação, para gastar menos memória
PARA_A_PARTE_B = ('pr', 'mrros', 'mrrob', 'evspsbl')
BRASIL = [-74.0, -34.0, -34.0, 5.5]                                                    # o retângulo das outras leituras do SAB_V1 entregue (validar_metodo_2026)
NO_SAB_V1 = {c: {**AS.BANDAS, **{k: BR.NOMES_V1[v][0] for k, v in (*BR.CURTOS.items(), ('u2', 'u2'), ('eto', 'ET'))}, 'vpd': 'vpd'}[c] for c in C.BANDAS}
JSON_BRD1 = f'{J.CONFERENCIA}.json'
PARTE_B, SOLO_B = 'MENSAIS_PARTE_B.npz', 'SOLO_PARTE_B.npz'


# ------------------------------------------------------------------------------------------------ as entradas
def _tem(pasta, nome):
    if not os.path.exists(os.path.join(pasta, nome)):
        raise ValueError(f'{nome}: falta no pacote da rodada final')
    return os.path.join(pasta, nome)


def fontes_do_quadro(pasta):
    """{curto: {período: {pixel: 'BR-DWGD'}}} do QUADRO_PIXELS; ValueError se o número de pixels não é o do QUADRO_CONTAGENS.
    O QUADRO_PIXELS sem nenhuma linha é válido: nenhuma célula teve veto."""
    _tem(pasta, 'DECISOES.json')                                                       # só o fecha que terminou o grava; o pacote cifrado sobe também quando ele para
    curto = {v: c for c, v in Q.NOME.items()}
    out = {c: {per: {} for per, _a, _b in Q.PERIODOS} for c in J.BANDAS}
    for x in J._le_csv(_tem(pasta, 'QUADRO_PIXELS.csv'), Q.COLUNAS_PIXEL):
        if x['veredito'].startswith('veto: BR-DWGD'):
            out[curto[x['variável']]][x['período']][int(x['linha']), int(x['coluna'])] = 'BR-DWGD'
    linhas = J._le_csv(_tem(pasta, 'QUADRO_CONTAGENS.csv'), Q.COLUNAS_CONTA)
    if not linhas:
        raise ValueError('QUADRO_CONTAGENS.csv: vazio no pacote da rodada final')
    conta = {(curto[x['variável']], x['período']): int(x['ficam_no_BR-DWGD']) for x in linhas if x['tipo_de_estrato'] == 'Brasil'}
    for c in out:
        for per, pix in out[c].items():
            if conta.get((c, per)) != len(pix):
                raise ValueError(f'{Q.NOME[c]}, {per}: {len(pix)} pixels do BR-DWGD no QUADRO_PIXELS e {conta.get((c, per))} no QUADRO_CONTAGENS')
    return out


def entrada(pasta_do_decide, pasta_do_quadro, malha):
    """O que não muda de ano a ano. A região e a altitude são as que a rodada final usou (a parte 'P11 entrada')."""
    p = PG.carrega(pasta_do_decide, BR.ENTRADA_DOS_ANOS)
    regras, regiao = p['regras'], np.asarray(p['região'], object)
    mascara, _r = MA.mascara_do_brasil(malha, regras)
    if not np.array_equal(mascara, ~np.equal(regiao, None)):
        raise ValueError('a máscara do Brasil não é a da rodada final')
    pix = np.argwhere(mascara)
    mapa, _f = CL.climas([{'rede': 'pixel', 'estação': i, 'latitude': float(a), 'longitude': float(b)} for i, (a, b) in enumerate(zip(*GR.centros(pix, regras)))])
    clima = np.full(mascara.shape, None, object)                                       # como no quadro_d39.rodar
    clima[mascara] = [mapa['pixel', i] for i in range(len(pix))]
    return {'máscara': mascara, 'região': regiao, 'altitude': np.asarray(p['altitude'], float), 'clima': clima, 'fontes': fontes_do_quadro(pasta_do_quadro), 'regras': regras,
            'série': J.meses(), 'SAB_V1': CV.pixels_do_v1(regras)}


def das_bacias():
    """Os arquivos do repositório que o D11 usou (mapas_r2a_d39)."""
    d = os.path.join(REPO, 'pesquisa', 'dados')
    bacias, regiao = R.ler_bacias(os.path.join(d, 'camels', 'bacias.geojson'), os.path.join(d, 'camels', 'bacias.csv'))
    return {'bacias': bacias, 'região': regiao, 'd11': R.ler_d11(os.path.join(REPO, 'pesquisa', 'resultados_d11', 'anos')),
            'vazão': R.ler_vazao([os.path.join(d, 'camels_d12', 'vazao_mensal_1961_1979.csv.gz'), os.path.join(d, 'camels', 'vazao_mensal.csv.gz')])}


def mapas(e, leitor, bacias, pasta):
    """{'porosidade', 'aridez', 'r2a': (a, b) ou None}. ValueError se o R2A passar e faltar a aridez em algum pixel da máscara que tenha o fator."""
    regras, k = e['regras'], PG.chave('M1', e['máscara'], e['regras']['pixel'])
    porosidade, sem = PG.parte(pasta, 'M1 porosidade', k, lambda: R.mapa_porosidade(leitor, e['máscara'], regras))
    aridez = PG.parte(pasta, 'M1 aridez', k, lambda: R.mapa_aridez(leitor))
    series = PG.parte(pasta, 'M1 bacias', k, lambda: R.series_das_bacias(bacias['bacias'], bacias['região'], leitor, aridez, regras, bacias['d11'], bacias['vazão']))
    t = PG.parte(pasta, 'M1 R2A', k, lambda: AS.testar_r2a(series))
    _csv(os.path.join(pasta, 'R2A.csv'), [{**x, **{c: t[c] for c in ('entra', 'a', 'b', 'na_borda_da_busca')}} for x in t['linhas']])
    _csv(os.path.join(pasta, 'R2A_BACIAS.csv'), R.confere_r2(series))
    _csv(os.path.join(pasta, 'POROSIDADE.csv'), [sem])
    if t['entra']:
        tem_fator = PG.parte(pasta, 'M1 fator', k, lambda: np.any([np.isfinite(leitor.fator(m)) for m in range(1, 13)], axis=0))
        n = int((e['máscara'] & tem_fator & ~(aridez > 0)).sum())
        if n:
            raise ValueError(f'R2A: ele passa na regra, mas {n} pixel(s) da máscara têm o fator e não têm a aridez (o SAB_V1 não tem valor neles); o piso deles não está '
                             f'escrito em protocolo: é decisão do responsável')
    return {'porosidade': porosidade, 'aridez': aridez, 'r2a': (t['a'], t['b']) if t['entra'] else None, 'bacias_de_ajuste': AS.metades(series)[0]}


def _csv(caminho, linhas):
    J._grava_csv(caminho, tuple(linhas[0]), linhas)


# ------------------------------------------------------------------------------------------------ BRD-1, ano a ano
def _chave_brd1(e):
    return PG.chave('M2', *(e[c] for c in ('máscara', 'região', 'altitude', 'fontes', 'regras', 'série')))


def _do_ano(e, ano):
    return [(a, m) for a, m in e['série'] if a == ano]


def _arquivos(pasta):
    out = {}
    for d, _s, nomes in os.walk(pasta):
        for n in nomes:
            with open(os.path.join(d, n), 'rb') as f:
                out[os.path.relpath(os.path.join(d, n), pasta)] = f.read()
    return out


def _escreve(pasta, arquivos):
    for nome, dados in arquivos.items():
        os.makedirs(os.path.dirname(os.path.join(pasta, nome)), exist_ok=True)
        with open(os.path.join(pasta, nome), 'wb') as f:
            f.write(dados)


def anos_brd1(anos, e, fonte, pasta):
    """Uma parte por ano, com os arquivos do confere_br. As diferenças não param aqui: só a junta_brd1 para, com todos os anos à vista."""
    def um(ano):
        with tempfile.TemporaryDirectory(dir=pasta) as d:
            try:
                J.confere_br(fonte.br, e['fontes'], e['altitude'], e['região'], e['regras'], e['máscara'], d, serie=_do_ano(e, ano))
            except ValueError:
                if not os.path.exists(os.path.join(d, JSON_BRD1)):
                    raise
            return _arquivos(d)
    for ano in anos:
        PG.parte(pasta, f'M2 BRD-1 {ano}', _chave_brd1(e), lambda ano=ano: um(ano))


def _todas(origens, comeco, chave, anos):
    """{ano: a pasta que tem a parte dele}; ValueError se faltar ano, se uma parte for de outras entradas ou de outro código, ou
    se o mesmo ano vier diferente em dois pacotes."""
    onde, sha = {}, {}
    for o in origens:
        for nome, x in {x['parte']: x for x in FF.RO._partes(o) if x['parte'].startswith(comeco)}.items():         # a última de cada, a que o carrega lê
            if x['chave'] != chave:
                raise ValueError(f'{nome}: feito com outras entradas ou com outro código')
            if sha.setdefault(nome, x['sha256']) != x['sha256']:
                raise ValueError(f'{nome}: diferente em dois pacotes, com a mesma chave')
            onde[int(nome[len(comeco):])] = o
    falta = [a for a in anos if a not in onde]
    if falta:
        raise ValueError(f'{comeco.strip()}: falta(m) {len(falta)} ano(s): {falta}')
    return {a: onde[a] for a in anos}


def _anos(e):
    return sorted({a for a, _m in e['série']})


def junta_brd1(origens, destino, e):
    """Os anos numa conferência só, a mesma do confere_br na série inteira, em `destino`. ValueError (BRD-1) se algum valor passar de ±0,01."""
    onde = _todas(origens, 'M2 BRD-1 ', _chave_brd1(e), _anos(e))
    r, tabela, dif = None, {}, []
    for ano, o in onde.items():
        arqs = PG.carrega(o, f'M2 BRD-1 {ano}')
        with tempfile.TemporaryDirectory(dir=destino) as d:
            _escreve(d, arqs)
            for x in J._le_csv(os.path.join(d, f'{J.CONFERENCIA}.csv'), BR.COLUNAS):
                t = tabela.setdefault(x['variável'], {'variável': x['variável'], **dict.fromkeys(BR.COLUNAS[1:], 0)})
                for c in BR.COLUNAS[1:]:
                    t[c] = max(t[c], float(x[c])) if c == 'maior_diferença' else t[c] + int(x[c])
            dif += J._le_csv(os.path.join(d, 'DIFERENCAS_BRDWGD_montagem.csv'), BR.COLUNAS_DIF)
        _escreve(destino, {n: v for n, v in arqs.items() if n.endswith('.npz')})
        um = json.loads(arqs[JSON_BRD1])
        if r is None:
            r = um
            continue
        if um['pixels'] != r['pixels']:
            raise ValueError(f'BRD-1: {ano}: outros pixels')
        for c in ('meses', 'autor_nos_B', 'diferentes'):
            r[c] += um[c]
        r['valores_sha256'].update(um['valores_sha256'])
        r['dias_sem_imagem'] = {c: n + um['dias_sem_imagem'][c] for c, n in r['dias_sem_imagem'].items()}
    J._grava_csv(os.path.join(destino, f'{J.CONFERENCIA}.csv'), BR.COLUNAS, list(tabela.values()))
    J._grava_csv(os.path.join(destino, 'DIFERENCAS_BRDWGD_montagem.csv'), BR.COLUNAS_DIF, dif)
    with open(os.path.join(destino, JSON_BRD1), 'w', encoding='utf-8') as f:
        json.dump(r, f, ensure_ascii=False)
    if r['diferentes']:
        raise ValueError(f"BRD-1: {r['diferentes']} valores do SAB_V1 diferem do BR-DWGD do autor em mais de ±0,01; a lista está em DIFERENCAS_BRDWGD_montagem.csv; não monto")
    return r


# ------------------------------------------------------------------------------------------------ a montagem e a comparação, ano a ano
def sha_da_imagem(img):
    """SHA-256 da imagem mensal: as propriedades e, na ordem, cada banda como vai ser gravada."""
    h = hashlib.sha256(json.dumps({'id': img.id, 'props': img.props}, ensure_ascii=False, sort_keys=True).encode())
    for nome in img.bandas:
        h.update(nome.encode() + GV._cheia(img, nome).tobytes())
    return h.hexdigest()


def _compara(img, v1_do_dia, e, acc, solo_do_dia=lambda d: None, idx=None):
    """Soma o mês na comparação e devolve, para a parte B, os totais do mês por pixel, quantos dias entraram neles e a umidade do solo de cada dia nas células."""
    m, datas, solo = e['máscara'], sorted({n[-8:] for n in img.bandas}), {}
    total = {f'{v}_{b}': np.zeros(int(m.sum())) for v in ('v1', 'v2') for b in PARA_A_PARTE_B}
    total.update({f'n_{k}': np.zeros(int(m.sum()), np.int8) for k in list(total)})
    for i in range(0, len(datas), DIAS_POR_VEZ):
        quais = datas[i:i + DIAS_POR_VEZ]
        lidos = [v1_do_dia(date(int(x[:4]), int(x[4:6]), int(x[6:]))) for x in quais]
        v1 = {b: np.stack([x[b][m] for x in lidos]) for b in C.BANDAS}
        bandas = D.decodificar(D.Imagem(img.id, img.props, {n: q for n, q in img.bandas.items() if n[-8:] in quais})).bandas
        v2 = {b: np.stack([bandas[f'{b}_{x}'][1].data[m] for x in quais]) for b in C.BANDAS}
        acc.junta([date(int(x[:4]), int(x[4:6]), int(x[6:])).toordinal() for x in quais], v1, v2)
        for j, x in enumerate(quais):
            d = date(int(x[:4]), int(x[4:6]), int(x[6:]))
            medidas = solo_do_dia(d)
            if medidas is not None:
                solo[d.toordinal()] = MB.solo_do_dia(v1['sm05'][j], v2['sm05'][j], {k: v[m] for k, v in medidas.items()}, idx)
        for nome, v in (('v1', v1), ('v2', v2)):
            for b in PARA_A_PARTE_B:
                total[f'{nome}_{b}'] += np.nansum(v[b], axis=0)
                total[f'n_{nome}_{b}'] += np.isfinite(v[b]).sum(axis=0).astype(np.int8)
    return {k: v if v.dtype == np.int8 else v.astype(np.float32) for k, v in total.items()}, solo


def _chave_montagem(e, mapas_):
    return PG.chave('M3', {k: v for k, v in e.items() if k != 'SAB_V1'}, mapas_)


def anos_montagem(anos, e, mapas_, pasta_brd1, grades, fonte, pasta):
    """Uma parte por ano. `pasta_brd1`: a da junta_brd1; `grades`: as pastas com os meses da grade própria; `fonte`: br, agua e v1 (ver _fonte)."""
    cam = os.path.join(pasta_brd1, JSON_BRD1)
    if not os.path.exists(cam):
        raise ValueError('BRD-1: sem a conferência dos 780 meses; não monto')
    with open(cam, encoding='utf-8') as f:
        conferido = json.load(f)
    da_grade, chaves = {}, set()                                                       # {(ano, mês): a pasta que o tem}
    for a, m in [x for ano in anos for x in _do_ano(e, ano)]:
        for g in grades:
            linha = PG._ultima(g, f'P10 grade {a}-{m:02d}')
            if linha is not None:
                da_grade[a, m] = g
                chaves.add(linha['chave'])
        if (a, m) not in da_grade:
            raise ValueError(f'{a}-{m:02d}: sem o mês da grade própria')
    if len(chaves) != 1:
        raise ValueError(f'grade própria: os meses deste trabalho são de {len(chaves)} grades diferentes')
    chave_da_grade, mascara, regras = min(chaves), e['máscara'], e['regras']
    li, co = np.indices(mascara.shape)
    lat, lon = (v.reshape(mascara.shape) for v in GR.centros(np.stack([li.ravel(), co.ravel()], 1), regras))
    texto = np.where(np.equal(e['região'], None), '', e['região'])
    do_brasil = types.SimpleNamespace(v1=fonte.agua.v1, era5=fonte.agua.era5, fator=lambda m: np.where(mascara, fonte.agua.fator(m), np.nan))
    br = J.ler_br(fonte.br, mascara, e['altitude'], e['região'], regras, conferido, pasta_brd1)
    idx = MB.celulas(mascara, regras)[1] if max(anos) >= MB.INICIO_SMAP.year else None

    def um(ano):
        lista, arquivos = _do_ano(e, ano), {}
        for a, m in lista:
            x = PG.carrega(da_grade[a, m], f'P10 grade {a}-{m:02d}')
            arquivos[a, m] = dict(x, arquivo=os.path.join(da_grade[a, m], x['arquivo']))        # caminho inteiro: os meses podem vir de blocos diferentes
        grade = J.ler_grade('', arquivos.values())
        r, ruins = {'imagens': [], 'mensais': {}, 'solo': {}, 'acc': None}, []

        def entrega(img):
            GV._confere_mensal(img)
            if r['acc'] is None:
                r['acc'] = C.Acumulador(e['região'][mascara].astype(str), e['clima'][mascara].astype(str), 'aviso_u2' in img.props)
            with tempfile.TemporaryDirectory(dir=pasta) as t:                          # o tamanho real do que subiria ao bucket; os GeoTIFF não ficam
                tamanho = sum(os.path.getsize(x['local']) for x in GV.preparar_mes(img, 'SAB_V2', t)[1])
            r['imagens'].append({'imagem': img.id, 'sha256': sha_da_imagem(img), 'bytes_geotiff': tamanho})
            r['mensais'][img.id], do_mes = _compara(img, fonte.v1, e, r['acc'], fonte.solo, idx)
            r['solo'].update(do_mes)
        with tempfile.TemporaryDirectory(dir=pasta) as d:
            for mes in lista:
                try:
                    J.montar([mes], e['fontes'], grade, br, lambda g: AS.Campos(g, do_brasil, mapas_['porosidade'], texto, mapas_['r2a'], mapas_['aridez']), GV.VERSAO, d,
                             mascara.shape, mascara, lat, lon, texto == 'Sul', entrega, conferido=conferido, serie=e['série'])
                except J.M.ErroMontagem as x:                                          # os outros meses do ano ainda são conferidos
                    ruins.append(str(x))
            if ruins:
                raise ValueError(f'{ano}: {len(ruins)} mês(es) não montados: ' + ' | '.join(ruins))
            return {'chave_da_grade': chave_da_grade, 'imagens': r['imagens'], 'mensais': r['mensais'], 'solo': r['solo'], 'comparação': r['acc'].estado(),
                    'aviso_no_sul': r['acc'].aviso_sul, 'csv': _arquivos(d),
                    'contagem_v1': CV.soma_meses([x['arquivo'] for x in arquivos.values()], e['SAB_V1'][0] & mascara)}
    for ano in anos:
        PG.parte(pasta, f'M3 ano {ano}', _chave_montagem(e, mapas_), lambda ano=ano: um(ano), lambda x: x['chave_da_grade'] != chave_da_grade)


def fecha(origens, e, mapas_, destino):
    """Junta os anos, em ordem, e escreve as tabelas em `destino`. ValueError se faltar algum ou se não forem todos da mesma grade."""
    onde = _todas(origens, 'M3 ano ', _chave_montagem(e, mapas_), _anos(e))
    acc, imagens, mensais, solo, contagens, da_grade = None, [], {}, {}, [], {}
    with tempfile.TemporaryDirectory() as d:
        for ano, o in onde.items():
            x = PG.carrega(o, f'M3 ano {ano}')
            da_grade.setdefault(x['chave_da_grade'], []).append(ano)
            if acc is None:
                m = e['máscara']
                acc = C.Acumulador(e['região'][m].astype(str), e['clima'][m].astype(str), x['aviso_no_sul'])
            acc.soma_estado(x['comparação'])
            imagens += x['imagens']
            mensais.update(x['mensais'])
            solo.update(x['solo'])
            contagens.append(x['contagem_v1'])
            _escreve(os.path.join(d, str(ano)), x['csv'])
        if len(da_grade) != 1:
            raise ValueError(f'montagem: anos de {len(da_grade)} grades diferentes: {list(da_grade.values())}')
        J.junta_contagens(destino, [os.path.join(d, str(a)) for a in onde])
    meses = sorted((int(k[7:11]), int(k[12:])) for k in mensais)
    if meses != sorted(e['série']):
        raise ValueError(f'montagem: {len(meses)} meses, esperados {len(e["série"])}')
    C.grava(acc.linhas(), os.path.join(destino, 'COMPARACAO_A.csv'))
    CV.grava(CV.linhas(*e['SAB_V1'], e['máscara'], contagens), os.path.join(destino, 'CONTAGEM_V1.csv'))
    J._grava_csv(os.path.join(destino, 'AGUA_SOLO.csv'), AS.COLUNAS, J.tabela_agua(destino))
    _csv(os.path.join(destino, 'IMAGENS_SHA256.csv'), imagens)
    nomes = [f'SAB_V2_{a:04d}_{m:02d}' for a, m in meses]
    np.savez_compressed(os.path.join(destino, PARTE_B), meses=np.array(meses, np.int16), pixels=np.argwhere(e['máscara']).astype(np.int16),
                        **{k: np.stack([mensais[n][k] for n in nomes]) for k in mensais[nomes[0]]})
    dias = sorted(solo)
    if dias:
        np.savez_compressed(os.path.join(destino, SOLO_B), dias=np.array(dias, np.int32), células=np.array([c['id'] for c in MB.celulas(e['máscara'], e['regras'])[0]], np.int32),
                            bandas=np.array(MB.SOLO), umidade=np.stack([solo[d] for d in dias]))
    if len(e['série']) == 780:
        confere_dias_do_solo(dias)


def confere_dias_do_solo(dias):
    faltam = set(range(MB.INICIO_SMAP.toordinal(), MB.FIM_SMAP.toordinal() + 1)) - {int(d) for d in dias}
    if faltam:
        raise ValueError(f'umidade do solo: faltam dias: {len(faltam)}, o primeiro em {date.fromordinal(min(faltam))}')


def bacias_da_parte_b():
    """(as 512 bacias de avaliação, a tabela dos postos): as mesmas do R2A."""
    d = os.path.join(REPO, 'pesquisa', 'dados', 'camels')
    return R.ler_bacias(os.path.join(d, 'bacias.geojson'), os.path.join(d, 'bacias.csv'))[0], os.path.join(d, 'bacias.csv')


def parte_b(e, mapas_, destino):
    """COMPARACAO_B.csv e UNIDADES_B.csv, a partir do que o `fecha` deixou em `destino`, com as regras do medidas_b_d39."""
    with np.load(os.path.join(destino, PARTE_B)) as z:
        tot = {k: z[k] for k in z.files}
    solo, info = None, None
    if os.path.exists(os.path.join(destino, SOLO_B)):
        info = MB.celulas(e['máscara'], e['regras'])[0]
        with np.load(os.path.join(destino, SOLO_B)) as z:
            solo = z['dias'], z['umidade']
    linhas, conta = MB.comparacao_b(tot, *bacias_da_parte_b(), mapas_['bacias_de_ajuste'], e['máscara'], e['região'], e['clima'], e['regras'], solo=solo, info_solo=info)
    C.grava(linhas, os.path.join(destino, 'COMPARACAO_B.csv'))
    _csv(os.path.join(destino, 'UNIDADES_B.csv'), conta)


# ------------------------------------------------------------------------------------------------ Earth Engine (só leitura)
def leitor_do_v1(agua, como):
    """data → as 16 bandas do SAB_V1 {curto: campo}: 'banco', como está gravado; 'entregue', pela rotina dos pedidos (sab_pedido.colecao)."""
    if como not in QUAL_V1:
        raise ValueError(f'comparação: falta dizer qual SAB_V1 entra, {" ou ".join(QUAL_V1)}: é decisão do responsável')
    ee, sp = agua.ee, agua.sp

    def le(d):
        ini, fim = d.isoformat(), (d + timedelta(days=1)).isoformat()
        if como == 'entregue':
            img = ee.Image(sp.colecao(agua.area, ini, fim).first())
        else:                                                                          # com os nomes antigos trocados, como no agua_solo_v2
            img = ee.Image(ee.ImageCollection(sp.SAB).filterDate(ini, fim).first())
            img = ee.Image(ee.Algorithms.If(img.bandNames().contains('precipitation_mm'), img.select(sp.BANDAS_ANTIGAS, sp.BANDAS_SAB), img.select(sp.BANDAS_SAB)))
        return agua._pixels(img.select(list(NO_SAB_V1.values())), tuple(NO_SAB_V1))
    return le


def _fonte(regras, como):
    """br (brdwgd_d39), agua (mapas_r2a_d39, que tem também a leitura do agua_solo_v2) e v1, num processo novo."""
    ee = FF._nova_fonte().ee
    sys.path.insert(0, REPO)
    import sab_pedido as sp
    agua = R.FonteR2A(ee, sp, area=ee.Geometry.Rectangle(BRASIL, None, False))
    return types.SimpleNamespace(br=BR.FonteBR(ee, regras), agua=agua, v1=leitor_do_v1(agua, como), solo=MB.leitor_do_solo(agua))


# ------------------------------------------------------------------------------------------------ pedido e cola
def confere_pedido(p):
    if set(p) != set(CAMPOS):
        raise ValueError(f'pedido: falta(m) {sorted(set(CAMPOS) - set(p))} ou sobra(m) {sorted(set(p) - set(CAMPOS))}')
    for c in ('pode', 'fase_1_aprovada'):
        if not str(p[c] or '').strip():
            raise ValueError(f'pedido: {c}: faltam as palavras do responsável')
    if p['codigo_sha256'] != PG.codigo_sha():
        raise ValueError('pedido: codigo_sha256 não é o do código daqui')
    if not re.fullmatch(r'\d+', str(p['final_da_rodada'] or '')):
        raise ValueError('pedido: final_da_rodada é o número da rodada final do D39')
    for c, mais in (('blocos_da_grade', 60), ('trabalhos', len(ANOS))):
        if not (type(p[c]) is int and 1 <= p[c] <= mais):
            raise ValueError(f'pedido: {c} é um número de 1 a {mais}')
    if p['sab_v1_da_comparação'] not in QUAL_V1:
        raise ValueError(f'pedido: sab_v1_da_comparação: {" ou ".join(QUAL_V1)}; é decisão do responsável')


def anos_do_trabalho(n, k):
    return GM.partes_dos_meses(ANOS, n)[k]


def blocos_da_grade(anos, n):
    """Os blocos da rodada final que têm algum mês de `anos`."""
    return [i for i, b in enumerate(GM.partes_dos_meses(GM.MESES, n)) if any(a in anos for a, _m in b)]


def _roda(etapa, p, pasta, processos, malhas, pecas, saida, k=None):
    confere_pedido(p)
    F._openssl()                                                                       # a senha, antes das horas de leitura
    os.makedirs(pasta, exist_ok=True)
    os.makedirs(saida, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(pasta))) as tmp:
        def abre(nome, certo=1):
            """Os pacotes `nome` das peças baixadas, abertos, cada um numa pasta."""
            arqs, out = FF._acha(pecas, nome), []
            if len(arqs) != certo:
                raise ValueError(f'vieram {len(arqs)} pacotes {nome}; eram {certo}')
            for a in arqs:
                out.append(tempfile.mkdtemp(dir=tmp))
                F.abre(a, out[-1])
                os.remove(a)                                                           # para sobrar disco
            return out

        def leva(origens, comeco):
            FF.empacota(origens, os.path.join(tmp, 'sai'), lambda n: n.startswith(comeco))
            F.cifra(os.path.join(tmp, 'sai'), os.path.join(saida, f'{etapa}.tar.enc'))
        if etapa == 'preparo':
            FF.confere_malhas(malhas)
            e = dict(entrada(abre('decide.tar.enc')[0], abre(FF.PACOTE_FINAL)[0], os.path.join(malhas, 'BR_Pais_2024.zip')),
                     sab_v1=p['sab_v1_da_comparação'], final_da_rodada=p['final_da_rodada'])               # os dois entram na chave dos anos
            m = mapas(e, _fonte(e['regras'], p['sab_v1_da_comparação']).agua, das_bacias(), pasta)
            PG.parte(pasta, 'M0 entrada', PG.chave('M0', e, m), lambda: (e, m))
            return leva([pasta], 'M')
        e, m = PG.carrega(abre('preparo.tar.enc')[0], 'M0 entrada')

        def conferencia():
            """A BRD-1 dos 780 meses, numa pasta; a tabela e a lista das diferenças vão também no pacote do LOG, passe ela ou não."""
            conf = tempfile.mkdtemp(dir=tmp)
            try:
                junta_brd1(abre('brd1.tar.enc', p['trabalhos']), conf, e)
            finally:
                for n in (f'{J.CONFERENCIA}.csv', 'DIFERENCAS_BRDWGD_montagem.csv'):
                    if os.path.exists(os.path.join(conf, n)):
                        shutil.copyfile(os.path.join(conf, n), os.path.join(pasta, n))
            return conf
        if etapa == 'fecha':
            conferencia()
            fecha(abre('montagem.tar.enc', p['trabalhos']), e, m, pasta)               # as tabelas saem no pacote do LOG (fecha_o_pacote)
            parte_b(e, m, pasta)
            os.makedirs(os.path.join(tmp, 'sai'))
            for n in (PARTE_B, SOLO_B):
                if os.path.exists(os.path.join(pasta, n)):
                    os.replace(os.path.join(pasta, n), os.path.join(tmp, 'sai', n))
            return F.cifra(os.path.join(tmp, 'sai'), os.path.join(saida, 'fecha.tar.enc'))
        pedacos = GM.partes_dos_meses(anos_do_trabalho(p['trabalhos'], k), processos)
        pastas = [os.path.join(pasta, f'{etapa}_{i}') for i in range(len(pedacos))]
        for x in pastas:
            os.makedirs(x, exist_ok=True)
        nova = lambda: _fonte(e['regras'], e['sab_v1'])                                 # noqa: E731
        if etapa == 'brd1':
            FF._em_processos(lambda i: anos_brd1(pedacos[i], e, nova(), pastas[i]), len(pedacos))
            return leva(pastas, 'M2 ')
        conf = conferencia()
        os.environ['GITHUB_RUN_ID'] = str(p['final_da_rodada'])                        # o _baixa_bloco lê daqui a rodada de onde baixa
        grades = []
        for i in blocos_da_grade(anos_do_trabalho(p['trabalhos'], k), p['blocos_da_grade']):
            grades.append(tempfile.mkdtemp(dir=tmp))
            arq = FF._baixa_bloco(i, tmp)
            F.abre(arq, grades[-1])
            os.remove(arq)
        FF._em_processos(lambda i: anos_montagem(pedacos[i], e, m, conf, grades, nova(), pastas[i]), len(pedacos))
        leva(pastas, 'M3 ')


def principal(args):
    dentro = args[:1] == ['dentro']
    args = args[1:] if dentro else args
    if not (args[:1] == ['confere'] and len(args) == 2 or args[:1] and args[0] in ETAPAS and len(args) == (8 if args[0] in ('brd1', 'montagem') else 7)):
        print(__doc__, 'Pedido: ' + json.dumps(EXEMPLO, ensure_ascii=False), sep='\n', file=sys.stderr)
        return 2
    if args[0] != 'confere' and not dentro:                                            # como na rodada final: no LOG do GitHub, só as etapas; o resto, cifrado
        log = os.path.join(os.path.dirname(os.path.abspath(args[2])), FF.LOG)
        rc = FF.com_log_fechado([sys.executable, '-B', os.path.abspath(__file__), 'dentro', *args], log)
        FF.fecha_o_pacote(args[2], args[6], log)
        print(f"MONTAGEM: {args[0]}: {'terminou' if rc == 0 else 'parou; o motivo está no pacote cifrado'}", flush=True)
        return rc
    with open(args[1], encoding='utf-8') as f:
        p = json.load(f)
    if args[0] == 'confere':
        confere_pedido(p)
        print(f"final={p['final_da_rodada']}\ntrabalhos=" + json.dumps(list(range(p['trabalhos'])), separators=(',', ':')))
        return 0
    _roda(args[0], p, args[2], int(args[3]), *args[4:7], *map(int, args[7:]))
    return 0


if __name__ == '__main__':
    sys.exit(principal(sys.argv[1:]))
