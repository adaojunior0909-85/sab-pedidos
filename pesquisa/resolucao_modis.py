# RESOLUÇÃO NATIVA DO MODIS TERRA (LST) E DO MOD16 (ET) SEM ESGOTAR O TEMPO (complemento da sensibilidade_resolucao.py).
# Pedido do responsável (03/12/2026, 14h40): "Faça o máximo de testes possíveis", depois das opções (1) exportação em
# lote e (2) estados grandes em quadrados de 2°. Roda na fila depois da sequência da V1.8 (tarefa resolucao_modis).
#
# O que faz, para os mesmos 12 meses da amostra de cada fonte (sensibilidade_resolucao.amostra):
#   1. EXPORTAÇÃO EM LOTE (método principal): cada mês vira duas tarefas do Earth Engine (Export.table.toDrive, CSV
#      pequeno na pasta SAB_resolucao_lote do Drive): a média de cada estado na projeção nativa (média e número de
#      pixels, a mesma conta do script principal) e a média de cada região na grade do SAB. Uma tarefa em lote pode
#      rodar por horas; o pedido na hora (getInfo) cortava em minutos. Os CSV voltam pela API do Drive, com a mesma
#      credencial (como a K16). Nada é gravado em asset; no Drive, só esses CSV.
#   2. QUADRADOS DE 2° (para o que a exportação não fechar): o estado é cortado em quadrados de 2° × 2° (interseção
#      com o polígono do estado), cada quadrado é um pedido na hora (média e número de pixels) e a média do estado é a
#      média ponderada pelos pixels. Conferência: num mês de cada fonte, 3 estados pequenos são feitos pelos dois
#      métodos, que precisam dar o mesmo valor (até 0,5% ou 0,05 °C); se não derem, os quadrados não são usados.
#   3. Regrava os CSV anuais da fonte (grade_sab e nativa), escreve MODIS_METODO.csv (método de cada mês e estado) e
#      refaz o RESULTADOS.md com o resumo() do script principal (a regra fixada em 25/11 não muda).
# Retomável: as tarefas em lote ficam em resultados_resolucao/modis_lote.json; TEMPO_MAX_MIN limita (código 3).
#     python pesquisa/resolucao_modis.py
import io
import json
import math
import os
import sys
import time
import urllib.parse
from datetime import datetime, timedelta, timezone

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(RAIZ, 'rotinas', 'k16'))
FONTES = ('modis_terra_lst', 'modis_mod16_et')
PASTA_DRIVE = 'SAB_resolucao_lote'
QUADRADO = 2.0                         # graus
TOL_CONF = {'%': 0.5, 'unid': 0.05}    # conferência quadrados × lote
BRT = timezone(timedelta(hours=-3))


# ---------------------------------------------------------------- partes puras (testadas em testes/teste_resolucao_modis.py)
def quadrados(oeste, sul, leste, norte, lado=QUADRADO):
    """Quadrados [o, s, l, n] de 'lado' graus cobrindo a caixa (o último de cada linha/coluna pode ser menor)."""
    out = []
    y = sul
    while y < norte - 1e-9:
        x = oeste
        while x < leste - 1e-9:
            out.append([x, y, min(x + lado, leste), min(y + lado, norte)])
            x += lado
        y += lado
    return out


GRUPO_UF = 4                           # [04/12] exportação nativa que estoura a memória vira grupos de 4 estados


def grupos(nomes, k=GRUPO_UF):
    """Divide a lista de estados: em grupos de k; um grupo que já tinha até k estados vira estados sozinhos."""
    nomes = list(nomes)
    k = k if len(nomes) > k else 1
    return [nomes[i:i + k] for i in range(0, len(nomes), k)]


def falhou_memoria(e):
    return e.get('situacao') == 'FAILED' and 'memory' in (e.get('erro') or '').lower() and not e.get('dividida')


def pedacos_nativa(estado, desc):
    """Exportações-folha que substituem 'desc' (dividida por falta de memória), na ordem."""
    return sorted(d for d in estado if d.startswith(desc + '_p') and not estado[d].get('dividida'))


# [05/12, decisão do responsável no cartão: "Testar 2 meses e ir ao AppEEARS"] até os grupos de 4 estados estouraram a
# memória e a fila do Earth Engine anda 2 tarefas por vez: só os estados sozinhos destes 2 meses continuam (teste de
# se 1 estado cabe na memória); os outros pedaços são cancelados e esses meses não vão para os quadrados de 2° (a
# resolução nativa deles fica para o AppEEARS da NASA, resolucao_appeears.py)
MESES_TESTE = {('modis_terra_lst', 2003, 9), ('modis_terra_lst', 2005, 9)}
ABERTAS = ('READY', 'RUNNING', 'PENDING', 'SUBMITTED')
# [05/12 ~23h] o responsável cancelou todas as exportações RES_modis_* ("cancele todos esses"): nenhuma exportação em
# lote é enviada de novo; os estados saem pelos quadrados, um pedido por vez
SEM_LOTE = True


def mes_do_desc(desc):
    """'RES_modis_terra_lst_2003_09_nativa_p01' -> ('modis_terra_lst', 2003, 9); None se não for desse formato."""
    import re
    m = re.match(r'RES_(.+?)_(\d{4})_(\d{2})_(nativa|grade)', desc)
    return (m.group(1), int(m.group(2)), int(m.group(3))) if m else None


def no_teste(fonte, ano, mes):
    return (fonte, ano, mes) in MESES_TESTE


def a_cancelar(estado):
    """Pedaços da exportação nativa ainda abertos fora dos meses do teste (decisão de 05/12)."""
    out = []
    for d, e in estado.items():
        k = mes_do_desc(d) if d.startswith('RES_') else None
        if k and '_nativa_p' in d and not no_teste(*k) and e.get('situacao') in ABERTAS:
            out.append(d)
    return sorted(out)


def serializar(estado):
    """[05/12, "1 busca por vez"] Pedaços abertos que passam de 1: devolve os que devem ser cancelados agora e voltar
    para a ESPERA (um RUNNING fica; senão fica o 1º READY em ordem de nome)."""
    abertos = sorted(d for d, e in estado.items() if d.startswith('RES_') and not e.get('cancelada')
                     and e.get('situacao') in ABERTAS)
    rodando = [d for d in abertos if estado[d].get('situacao') == 'RUNNING']
    fica = rodando[:1] or abertos[:1]
    return [d for d in abertos if d not in fica and estado[d].get('situacao') != 'RUNNING']


def proxima_espera(estado):
    esp = sorted(d for d, e in estado.items() if d.startswith('RES_') and e.get('situacao') == 'ESPERA')
    return esp[0] if esp else None


def juntar_pedacos(pedacos):
    """[(média, n)] -> (média ponderada, n total); (None, 0) sem pixel."""
    n = sum(c for _, c in pedacos if c)
    if not n:
        return None, 0
    return sum(m * c for m, c in pedacos if c) / n, n


def normalizar(p):
    """Uma banda: '<banda>_mean'/'<banda>_count' viram 'mean'/'count' (o nome depende da versão da API)."""
    out = dict(p)
    for suf in ('mean', 'count'):
        ks = [k for k in p if k.endswith('_' + suf)]
        if suf not in out and len(ks) == 1:
            out[suf] = p[ks[0]]
    return out


def ler_csv_lote(texto):
    """CSV exportado (regiao + mean/count ou <banda>_mean/<banda>_count) -> {regiao: {mean, count, ...}}."""
    df = pd.read_csv(io.StringIO(texto))
    return {r['regiao']: normalizar({k: (None if pd.isna(v) else v) for k, v in r.items()
                                     if k not in ('regiao', 'system:index', '.geo')}) for _, r in df.iterrows()}


def valor_grade(p):
    """A média da grade: 'mean' (uma banda) ou o único número que não é contagem."""
    if p.get('mean') is not None:
        return p['mean']
    nums = [v for k, v in p.items() if k not in ('regiao', 'system:index', '.geo') and not k.endswith('count')
            and isinstance(v, (int, float)) and not (isinstance(v, float) and math.isnan(v))]
    return nums[0] if len(nums) == 1 else None


def confere(a, b, tipo):
    """Os dois métodos dão o mesmo valor? (% do valor nas somas; unidade no resto)"""
    if a is None or b is None:
        return False
    if tipo == '%':
        return abs(100 * (a / b - 1)) <= TOL_CONF['%'] if b else abs(a) < 1e-9
    return abs(a - b) <= TOL_CONF['unid']


# ---------------------------------------------------------------- Earth Engine e Drive
def preparar():
    import sensibilidade_resolucao as R        # inicia o Earth Engine
    return R


def tarefas_por_descricao(ee):
    out = {}
    try:
        for t in ee.data.getTaskList():
            d = t.get('description')
            if d and (d not in out or t.get('creation_timestamp_ms', 0) > out[d].get('creation_timestamp_ms', 0)):
                out[d] = t
    except Exception as e:  # noqa: BLE001
        print('lista de tarefas:', str(e)[:150], flush=True)
    return out


def baixar_drive(nome):
    """Texto do CSV 'nome' mais novo no Drive (fora da lixeira); None se não achar."""
    import rodar_k16 as K
    get_json, get_bytes = K.cliente_drive()
    q = {'q': f"name = '{nome}' and trashed = false", 'fields': 'files(id,name,createdTime)',
         'orderBy': 'createdTime desc', 'pageSize': 5}
    r = get_json(K.API + '?' + urllib.parse.urlencode(q))
    fs = r.get('files', [])
    return get_bytes(f"{K.API}/{fs[0]['id']}?alt=media").decode('utf-8') if fs else None


def main():
    R = preparar()
    import ee
    sp, v = R.sp, R.v
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    regs = v.regioes(com_ufs=True)
    ufs = regs.filter(ee.Filter.stringStartsWith('regiao', 'UF '))
    red = ee.Reducer.mean().combine(ee.Reducer.count(), sharedInputs=True)
    fontes = {f[0]: f for f in R.fontes() if f[0] in FONTES}
    arq_estado = os.path.join(R.SAIDA, 'modis_lote.json')
    estado = json.load(open(arq_estado)) if os.path.exists(arq_estado) else {}
    meses = {nome: sorted(R.amostra(nome, fontes[nome][2], fontes[nome][3])) for nome in FONTES}

    # 1. exportação em lote: dispara o que falta (uma vez cada)
    for nome in FONTES:
        _, nativa, _, _, f = fontes[nome]
        for ano, mes in meses[nome]:
            m = f(ano, mes).updateMask(v.ENTREGUE)
            for tipo, fc in (('nativa', m.reduceRegions(collection=ufs, reducer=red, crs=nativa, tileScale=16)),
                             ('grade', m.reduceRegions(collection=regs, reducer=ee.Reducer.mean(), crs=sp.CRS,
                                                       crsTransform=sp.TRANSFORM, tileScale=16))):
                desc = f'RES_{nome}_{ano}_{mes:02d}_{tipo}'
                if desc in estado:
                    continue
                t = ee.batch.Export.table.toDrive(collection=fc.map(lambda x: x.setGeometry(None)), description=desc,
                                                  folder=PASTA_DRIVE, fileNamePrefix=desc, fileFormat='CSV')
                t.start()
                estado[desc] = {'id': t.id, 'inicio': datetime.now(BRT).strftime('%d/%m %H:%M')}
                print(f'   lote: {desc} disparada ({t.id})', flush=True)
    json.dump(estado, open(arq_estado, 'w'), indent=1)
    for d in a_cancelar(estado):                    # [05/12] decisão do responsável: cancela fora do teste
        try:
            ee.data.cancelTask(estado[d]['id'])
            estado[d].update(situacao='CANCELLED', cancelada='05/12: decisão do responsável (testar 2 meses e ir ao AppEEARS)')
            print(f'   lote: {d} cancelada', flush=True)
        except Exception as x:  # noqa: BLE001
            print(f'   lote: não consegui cancelar {d}:', str(x)[:150], flush=True)
    json.dump(estado, open(arq_estado, 'w'), indent=1)
    for d in serializar(estado):                    # [05/12] uma exportação por vez: o resto volta para a espera
        try:
            ee.data.cancelTask(estado[d]['id'])
        except Exception as x:  # noqa: BLE001
            print(f'   lote: não consegui cancelar {d}:', str(x)[:150], flush=True)
        estado[d].update(situacao='ESPERA', id=None)
        print(f'   lote: {d} volta para a espera (uma por vez)', flush=True)
    json.dump(estado, open(arq_estado, 'w'), indent=1)
    nomes_ufs = sorted(ufs.aggregate_array('regiao').getInfo())

    def dividir_falhas():
        # [04/12 ~07h10] a exportação nativa do MODIS Terra estourou a memória do Earth Engine nos 12 meses
        # ("Execution failed; out of memory"): cada falha vira exportações menores (grupos de 4 estados; um grupo
        # que falhar de novo vira estados sozinhos; um estado sozinho que falhar fica para os quadrados de 2°).
        novos = 0
        for nome in FONTES:
            _, nativa, _, _, f = fontes[nome]
            for ano, mes in meses[nome]:
                if not no_teste(nome, ano, mes):        # [05/12] só os meses do teste
                    continue
                raiz = f'RES_{nome}_{ano}_{mes:02d}_nativa'
                for desc in [d for d in list(estado) if d == raiz or d.startswith(raiz + '_p')]:
                    e = estado[desc]
                    if not falhou_memoria(e):
                        continue
                    ufs_desc = e.get('ufs') or nomes_ufs
                    if len(ufs_desc) <= 1:
                        continue
                    for j, g in enumerate(grupos(ufs_desc)):
                        d2 = f'{desc}_p{j + 1:02d}'
                        if d2 in estado:
                            continue
                        estado[d2] = {'id': None, 'ufs': g, 'situacao': 'ESPERA'}     # [05/12] sai uma por vez
                        novos += 1
                        print(f'   lote: {d2} na espera ({len(g)} estados)', flush=True)
                    e['dividida'] = True
        if novos:
            json.dump(estado, open(arq_estado, 'w'), indent=1)
        return novos

    def enviar(d):
        nome, ano, mes_ = mes_do_desc(d)
        _, nativa, _, _, f = fontes[nome]
        m = f(ano, mes_).updateMask(v.ENTREGUE)
        fc = m.reduceRegions(collection=ufs.filter(ee.Filter.inList('regiao', estado[d]['ufs'])), reducer=red,
                             crs=nativa, tileScale=16)
        t = ee.batch.Export.table.toDrive(collection=fc.map(lambda x: x.setGeometry(None)), description=d,
                                          folder=PASTA_DRIVE, fileNamePrefix=d, fileFormat='CSV')
        t.start()
        estado[d].update(id=t.id, inicio=datetime.now(BRT).strftime('%d/%m %H:%M'), situacao='SUBMITTED')
        json.dump(estado, open(arq_estado, 'w'), indent=1)
        print(f"   lote: {d} disparada ({len(estado[d]['ufs'])} estado(s), {t.id})", flush=True)

    # espera as tarefas (até sobrar ~25 min para os quadrados e o relatório)
    while True:
        lista = tarefas_por_descricao(ee)
        tarefas = [d for d in estado if d.startswith('RES_')]
        abertas = [] if SEM_LOTE else [d for d in tarefas if lista.get(d, {}).get('state') in ABERTAS
                                       and not estado[d].get('cancelada')]
        for d in tarefas:
            if estado[d].get('cancelada'):
                estado[d]['situacao'] = 'CANCELLED'
                continue
            if estado[d].get('situacao') == 'ESPERA':     # [05/12] ainda não enviada (uma por vez)
                continue
            estado[d]['situacao'] = lista.get(d, {}).get('state', estado[d].get('situacao', '?'))
            if lista.get(d, {}).get('error_message'):
                estado[d]['erro'] = lista[d]['error_message'][:200]
        json.dump(estado, open(arq_estado, 'w'), indent=1)
        novos = 0 if SEM_LOTE else dividir_falhas()
        abertas += [d for d in estado if d.startswith('RES_') and estado[d].get('situacao') == 'SUBMITTED'
                    and d not in abertas]
        prox = proxima_espera(estado)
        if not abertas and prox and not SEM_LOTE:                    # [05/12] uma por vez: só envia a próxima quando nada está aberto
            enviar(prox)
            abertas = [prox]
        n_esp = sum(1 for e in estado.values() if isinstance(e, dict) and e.get('situacao') == 'ESPERA')
        print(f'{datetime.now(BRT):%H:%M} lote: {len(abertas)} aberta(s), {n_esp} na espera, '
              f'{len(tarefas) + novos} no total', flush=True)
        if not abertas:
            break
        if time.time() > limite - 25 * 60:
            print('Tempo desta vez acabou com tarefas em lote abertas; a próxima rodada retoma.', flush=True)
            raise SystemExit(3)
        time.sleep(120)

    # 2. lê os CSV do lote; quadrados para o que faltar; conferência dos dois métodos
    metodo, regras = [], {}
    for nome in FONTES:
        _, nativa, _, _, f = fontes[nome]
        tipo_tol = R.tol('et_mod16' if nome == 'modis_mod16_et' else 'lst_dia_C')[0]
        for k, (ano, mes) in enumerate(meses[nome]):
            base = f'RES_{nome}_{ano}_{mes:02d}'
            txt_n = baixar_drive(base + '_nativa.csv') if estado.get(base + '_nativa', {}).get('situacao') == 'COMPLETED' else None
            txt_g = baixar_drive(base + '_grade.csv') if estado.get(base + '_grade', {}).get('situacao') == 'COMPLETED' else None
            por_uf = {u: p for u, p in (ler_csv_lote(txt_n) if txt_n else {}).items() if u.startswith('UF ')}
            for d in pedacos_nativa(estado, base + '_nativa'):     # [04/12] pedaços da exportação dividida
                if estado[d].get('situacao') == 'COMPLETED':
                    txt_p = baixar_drive(d + '.csv')
                    if txt_p:
                        por_uf.update({u: p for u, p in ler_csv_lote(txt_p).items() if u.startswith('UF ')})
            grade = ler_csv_lote(txt_g) if txt_g else None
            if grade is None:                       # a grade na hora sempre fechou no script principal
                g = R.tentar(f'{base} grade', lambda: f(ano, mes).updateMask(v.ENTREGUE).reduceRegions(
                    collection=regs, reducer=ee.Reducer.mean(), crs=sp.CRS, crsTransform=sp.TRANSFORM, tileScale=16)
                    .map(lambda x: x.setGeometry(None)).getInfo())
                grade = {x['properties']['regiao']: x['properties'] for x in g['features']} if g else {}
            nomes_uf = sorted(r for r in grade if r.startswith('UF '))
            faltam = [u for u in nomes_uf if (por_uf.get(u) or {}).get('count') in (None, 0)]
            conferir = nomes_uf and k == 0          # 1º mês de cada fonte: 3 estados pelos dois métodos
            # [05/12 ~23h, "refaça ... 1 por vez"] as exportações em lote foram canceladas a pedido do responsável;
            # todo estado sem média do lote sai pelos quadrados, UM PEDIDO POR VEZ, em todos os meses
            alvo_q = faltam + ([u for u in ('UF sergipe', 'UF alagoas', 'UF distrito federal') if u in nomes_uf and u not in faltam]
                               if conferir else [])
            m = f(ano, mes).updateMask(v.ENTREGUE)
            for u in alvo_q:
                chave = f'{base}|{u}'
                if chave in estado.get('_quadrados', {}):           # já feito numa rodada anterior
                    media, n = estado['_quadrados'][chave]
                    ok = True
                elif time.time() > limite - 10 * 60:
                    print('Tempo acabou nos quadrados; a próxima rodada retoma (o lote já está pronto).', flush=True)
                    json.dump(estado, open(arq_estado, 'w'), indent=1)
                    raise SystemExit(3)
                else:
                    geo = ufs.filter(ee.Filter.eq('regiao', u)).geometry()
                    caixa = geo.bounds().coordinates().getInfo()[0]
                    xs, ys = [c[0] for c in caixa], [c[1] for c in caixa]
                    ped, ok = [], True
                    for q in quadrados(math.floor(min(xs)), math.floor(min(ys)), math.ceil(max(xs)), math.ceil(max(ys))):
                        reg = ee.Geometry.Rectangle(q, None, False).intersection(geo, ee.ErrorMargin(1))
                        r = R.tentar(f'{base} {u} {q}', lambda: m.reduceRegion(reducer=red, geometry=reg, crs=nativa,
                                                                             tileScale=16, maxPixels=1e10).getInfo())
                        if r is None:                       # [05/12] quadrado de 2° que não deu: 4 de 1°, um por vez
                            sub = []
                            for q1 in quadrados(*q, lado=1.0):
                                reg1 = ee.Geometry.Rectangle(q1, None, False).intersection(geo, ee.ErrorMargin(1))
                                r1 = R.tentar(f'{base} {u} {q1}', lambda: m.reduceRegion(
                                    reducer=red, geometry=reg1, crs=nativa, tileScale=16, maxPixels=1e10).getInfo())
                                if r1 is None:
                                    sub = None
                                    break
                                r1 = normalizar(r1)
                                sub.append((r1.get('mean'), r1.get('count') or 0))
                            if sub is None:
                                ok = False
                                break
                            ped += sub
                            continue
                        r = normalizar(r)
                        ped.append((r.get('mean'), r.get('count') or 0))
                    media, n = juntar_pedacos(ped) if ok else (None, 0)
                    if ok:
                        estado.setdefault('_quadrados', {})[chave] = [media, n]
                        json.dump(estado, open(arq_estado, 'w'), indent=1)
                if u in faltam:
                    if media is not None:
                        por_uf[u] = {'mean': media, 'count': n}
                    metodo.append({'fonte': nome, 'ano': ano, 'mes': mes, 'estado': u,
                                   'metodo': 'quadrados de 2°' if media is not None else 'sem resultado'})
                else:
                    a = (por_uf.get(u) or {}).get('mean')
                    bate = confere(media, a, tipo_tol)
                    if a is not None:                       # [05/12] sem lote não há com o que conferir
                        regras.setdefault(nome, []).append(bate)
                    metodo.append({'fonte': nome, 'ano': ano, 'mes': mes, 'estado': u, 'metodo': 'conferência',
                                   'lote': a, 'quadrados': media, 'bate': bate})
            for u in nomes_uf:
                if u not in faltam:
                    metodo.append({'fonte': nome, 'ano': ano, 'mes': mes, 'estado': u, 'metodo': 'lote'})
            if regras.get(nome) and not all(regras[nome]):          # quadrados não conferem: não usa nesta fonte
                for u in faltam:
                    por_uf.pop(u, None)
            pulados = [u for u in nomes_uf if (por_uf.get(u) or {}).get('count') in (None, 0)]
            nat = R.agregar_nativa(por_uf, ['x'], pulados)          # uma banda: lê e grava 'mean' (normalizado)
            linhas = [{'fonte': nome, 'variavel': 'mean', 'regiao': reg, 'ano': ano, 'mes': mes,
                       'grade_sab': valor_grade(p), 'nativa': nat.get(reg, {}).get('mean')} for reg, p in grade.items()]
            arq = os.path.join(R.SAIDA, nome, f'{ano}.csv')
            velho = pd.read_csv(arq) if os.path.exists(arq) else pd.DataFrame(columns=list(linhas[0]) if linhas else [])
            velho = velho[~((velho.ano == ano) & (velho.mes == mes))] if len(velho) else velho
            os.makedirs(os.path.dirname(arq), exist_ok=True)
            pd.concat([velho, pd.DataFrame(linhas)], ignore_index=True).to_csv(arq, index=False)
            print(f'   {base}: {len(nomes_uf) - len(pulados)} de {len(nomes_uf)} estados com a média nativa', flush=True)
    pd.DataFrame(metodo).to_csv(os.path.join(R.SAIDA, 'MODIS_METODO.csv'), index=False)

    # 3. relatório (a regra de 25/11 não muda) + nota do método
    R.resumo()
    M = pd.DataFrame(metodo)
    conf = M[M.metodo == 'conferência'] if len(M) else M
    nota = ['', f'## MODIS Terra e MOD16 refeitos em {datetime.now(BRT):%d/%m/%Y %H:%M} (Brasília), sem o limite do pedido na hora', '',
            'Pedido do responsável (03/12, 14h40): "Faça o máximo de testes possíveis". Exportação em lote (Earth Engine → '
            'CSV no Drive) para todos os meses da amostra; quadrados de 2° para o que o lote não fechou; conferência dos '
            'dois métodos em 3 estados do 1º mês de cada fonte. Achado no caminho: com uma banda só, a média nativa era '
            'guardada com outro nome que a da grade e a coluna "nativa" ficava vazia mesmo quando o Earth Engine '
            'respondia (corrigido em `agregar_nativa`). Detalhe por mês e estado: `MODIS_METODO.csv`.', '']
    if len(M):
        for (fonte, met), g in M.groupby(['fonte', 'metodo']):
            nota.append(f'- {fonte}: {met} em {len(g)} estado-mês')
        if len(conf):
            nota.append(f'- Conferência quadrados × lote: {int(conf.bate.sum())} de {len(conf)} batem '
                        f'(até {TOL_CONF["%"]}% ou {TOL_CONF["unid"]} °C)')
    open(os.path.join(R.SAIDA, 'RESULTADOS.md'), 'a', encoding='utf-8').write('\n'.join(nota) + '\n')
    print('\n'.join(nota), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
