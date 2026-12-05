# RESOLUÇÃO NATIVA DO MODIS TERRA (LST) E DO MOD16 (ET) PELO AppEEARS DA NASA (opção 3; complemento de
# resolucao_modis.py, que faz as opções 1 e 2 no Earth Engine).
# Pedido do responsável (03/12/2026): "Faça o máximo de testes possíveis" e, depois, "Eu tenho já cadastro nesse site
# da nasa". A conta entra SÓ pelos segredos do repositório EARTHDATA_USERNAME e EARTHDATA_PASSWORD (nunca em arquivo
# ou no chat). Sem os segredos, o passo pula com aviso (nota em APPEEARS.md e comentário na issue #25) e sai com 0.
#
# O que faz, para os mesmos 12 meses da amostra de cada fonte (sensibilidade_resolucao.amostra):
#   1. Pega os 27 estados (GAUL, os mesmos polígonos do script principal, simplificados a ~2 km) no Earth Engine (só
#      leitura) e pede ao AppEEARS duas tarefas de área (MOD11A2.061 LST_Day_1km e MOD16A2GF.061 ET_500m), na
#      projeção sinusoidal do MODIS (a nativa), com os 12 meses como intervalos de datas. O AppEEARS calcula, por
#      estado e por composição de 8 dias, a média e o número de pixels (arquivo *-Statistics.csv).
#   2. Espera as tarefas (retomável: os ids ficam em resultados_resolucao/appeears.json; TEMPO_MAX_MIN limita e sai
#      com 3 para a fila redisparar) e baixa só os *-Statistics.csv (não as imagens).
#   3. Junta por mês como o script principal: LST = média das composições (ponderada pelos pixels), ×0,02 − 273,15 se
#      vier crua; ET = soma das composições, ×0,1 se vier crua. Compara com as colunas nativa (Earth Engine) e
#      grade_sab dos CSV da fonte e escreve APPEEARS.csv e uma seção no fim do RESULTADOS.md.
# Diferença conhecida: o AppEEARS usa o estado inteiro; o Earth Engine usa só os pixels entregues pelo SAB (máscara
# ENTREGUE). Estados com litoral ou fronteira podem diferir um pouco por isso; o texto do relatório diz isso.
#     python pesquisa/resolucao_appeears.py
import base64
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta, timezone

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
SAIDA = os.path.join(AQUI, 'resultados_resolucao')
API = 'https://appeears.earthdatacloud.nasa.gov/api'
CAMADAS = {'modis_terra_lst': ('MOD11A2.061', 'LST_Day_1km'), 'modis_mod16_et': ('MOD16A2GF.061', 'ET_500m')}
BRT = timezone(timedelta(hours=-3))
NOTA = os.path.join(SAIDA, 'APPEEARS.md')


# ---------------------------------------------------------------- partes puras (testadas em testes/teste_resolucao_appeears.py)
def credenciais():
    u, p = os.environ.get('EARTHDATA_USERNAME', '').strip(), os.environ.get('EARTHDATA_PASSWORD', '')
    return (u, p) if u and p else None


def intervalos(meses):
    """[(ano, mês)] -> intervalos do AppEEARS (MM-DD-AAAA, do dia 1 ao último dia do mês)."""
    out = []
    for a, m in sorted(meses):
        fim = (date(a + (m == 12), m % 12 + 1, 1) - timedelta(days=1))
        out.append({'startDate': f'{m:02d}-01-{a}', 'endDate': fim.strftime('%m-%d-%Y')})
    return out


def corpo_tarefa(nome, meses, geo):
    produto, camada = CAMADAS[nome]
    return {'task_type': 'area', 'task_name': f'SAB_resolucao_{nome}',
            'params': {'dates': intervalos(meses), 'layers': [{'product': produto, 'layer': camada}],
                       'output': {'format': {'type': 'geotiff'}, 'projection': 'sinu_modis'}, 'geo': geo}}


def indice_aid(aid):
    """'aid0003' -> 2 (posição do estado na lista enviada)."""
    m = re.search(r'(\d+)', str(aid))
    return int(m.group(1)) - 1 if m else None


def ler_estatisticas(texto):
    """*-Statistics.csv -> DataFrame com aid, data, n, media, maximo."""
    df = pd.read_csv(io.StringIO(texto))
    col = {c.lower().strip(): c for c in df.columns}
    out = pd.DataFrame({'aid': df[col['aid']], 'data': pd.to_datetime(df[col['date']]),
                        'n': pd.to_numeric(df[col['count']], errors='coerce').fillna(0),
                        'media': pd.to_numeric(df[col['mean']], errors='coerce')})
    out['maximo'] = pd.to_numeric(df[col['maximum']], errors='coerce') if 'maximum' in col else float('nan')
    return out


def escalar(nome, media, maximo):
    """Valor por composição já em °C (LST) ou mm/8 dias (ET). Devolve (valor, observação).
    O AppEEARS pode entregar o número cru (sem o fator de escala); decide pelo tamanho do número."""
    if pd.isna(media):
        return None, 'sem valor'
    if nome == 'modis_terra_lst':
        if media > 1000:
            return media * 0.02 - 273.15, ''
        if media > 150:
            return media - 273.15, ''
        return media, ''
    # MOD16: valores 32761–32767 são códigos (água, área urbana, sem dado), não ET; se entrarem na média, ela não serve
    if pd.notna(maximo) and maximo > 32700:
        return None, 'códigos especiais do MOD16 na média'
    if media > 80 or (pd.notna(maximo) and maximo > 330):   # escalado, nem um pixel passa de ~330 mm em 8 dias
        return media * 0.1, ''
    return media, ''


def mensal(nome, est, nomes_uf, meses):
    """Composições -> mês por estado, como o script principal (LST: média; ET: soma das composições do mês)."""
    linhas = []
    est = est.copy()
    est['estado'] = [nomes_uf[i] if i is not None and 0 <= i < len(nomes_uf) else None
                     for i in est.aid.map(indice_aid)]
    for (a, m) in sorted(meses):
        sel = est[(est.data.dt.year == a) & (est.data.dt.month == m) & est.estado.notna()]
        for uf, g in sel.groupby('estado'):
            vals, obs = [], set()
            for _, r in g.iterrows():
                val, o = escalar(nome, r.media, r.maximo)
                if o:
                    obs.add(o)
                if val is not None and r.n > 0:
                    vals.append((val, r.n))
            if obs & {'códigos especiais do MOD16 na média'} or not vals:
                v = None
            elif nome == 'modis_terra_lst':
                v = sum(x * n for x, n in vals) / sum(n for _, n in vals)
            else:
                v = sum(x for x, _ in vals)
            linhas.append({'fonte': nome, 'ano': a, 'mes': m, 'estado': uf, 'appeears': v,
                           'composicoes': len(vals), 'pixels': int(sum(n for _, n in vals) / max(len(vals), 1)),
                           'obs': '; '.join(sorted(obs))})
    return pd.DataFrame(linhas)


def comparar(nome, ap, ee_csv):
    """Junta AppEEARS com nativa (Earth Engine) e grade_sab por estado e mês."""
    if ap.empty:
        return ap
    ee_csv = ee_csv.rename(columns={'regiao': 'estado'})[['estado', 'ano', 'mes', 'nativa', 'grade_sab']]
    out = ap.merge(ee_csv, on=['estado', 'ano', 'mes'], how='left')
    unid = '%' if nome == 'modis_mod16_et' else 'unid'
    for col in ('nativa', 'grade_sab'):
        d = out.appeears - out[col]
        out[f'dif_{col}'] = (100 * d / out[col]).where(out[col].abs() > 1e-9) if unid == '%' else d
    out['unid_dif'] = '%' if unid == '%' else '°C'
    return out


# ---------------------------------------------------------------- rede (AppEEARS) e Earth Engine
class SemRedirecionar(urllib.request.HTTPRedirectHandler):
    """O download do pacote redireciona para o S3; o token não deve ir junto (o S3 recusa dois tipos de autenticação)."""
    def redirect_request(self, *a, **k):
        return None


def pedir(metodo, caminho, token=None, dados=None, basico=None, bruto=False, tentativas=4):
    h = {}
    if token:
        h['Authorization'] = f'Bearer {token}'
    if basico:
        h['Authorization'] = 'Basic ' + base64.b64encode(f'{basico[0]}:{basico[1]}'.encode()).decode()
    corpo = b'' if metodo == 'POST' else None
    if dados is not None:
        corpo, h['Content-Type'] = json.dumps(dados).encode(), 'application/json'
    req = urllib.request.Request(caminho if caminho.startswith('http') else API + caminho, data=corpo, method=metodo,
                                 headers=h)
    abrir = urllib.request.build_opener(SemRedirecionar).open if bruto else urllib.request.urlopen
    for t in range(tentativas):
        try:
            with abrir(req, timeout=300) as r:
                b = r.read()
                return b if bruto else json.loads(b or b'{}')
        except urllib.error.HTTPError as e:
            if bruto and e.code in (301, 302, 303, 307, 308) and e.headers.get('Location'):   # arquivo no S3: sem o token
                with urllib.request.urlopen(e.headers['Location'], timeout=600) as r2:
                    return r2.read()
            msg = e.read()[:300].decode('utf-8', 'replace')
            if e.code in (400, 401, 403, 404):          # não adianta repetir (e nada da senha vai para o log)
                raise RuntimeError(f'AppEEARS {metodo} {caminho.split("?")[0][-60:]}: HTTP {e.code} {msg}') from None
            print(f'   ⚠️ AppEEARS HTTP {e.code}; tentativa {t + 1}', flush=True)
        except Exception as e:  # noqa: BLE001
            print(f'   ⚠️ AppEEARS: {str(e)[:150]}; tentativa {t + 1}', flush=True)
        time.sleep(30 * (t + 1))
    raise RuntimeError(f'AppEEARS {metodo} {caminho[-60:]}: sem resposta depois de {tentativas} tentativas')


def so_poligonos(geo):
    """[05/12] O AppEEARS só aceita Polygon e MultiPolygon; a simplificação do Earth Engine às vezes devolve
    GeometryCollection (polígonos + linhas/pontos soltos). Fica só a parte de área, como MultiPolygon."""
    if geo['type'] in ('Polygon', 'MultiPolygon'):
        return geo
    pol = []
    for g in geo.get('geometries', []):
        g = so_poligonos(g) if g['type'] == 'GeometryCollection' else g
        if g['type'] == 'Polygon':
            pol.append(g['coordinates'])
        elif g['type'] == 'MultiPolygon':
            pol += g['coordinates']
    return {'type': 'MultiPolygon', 'coordinates': pol}


def estados_geojson():
    """Os 27 estados (mesmos nomes 'UF <GAUL sem acento>' do script principal), simplificados, como GeoJSON."""
    import validar_2026_independente as v
    import ee
    fc = v.regioes(com_ufs=True).filter(ee.Filter.stringStartsWith('regiao', 'UF '))
    fc = fc.map(lambda f: ee.Feature(f.geometry().simplify(2000), {'regiao': f.get('regiao')}))
    g = fc.getInfo()
    feats = [{'type': 'Feature', 'geometry': so_poligonos(f['geometry']), 'properties': {'regiao': f['properties']['regiao']}}
             for f in sorted(g['features'], key=lambda f: f['properties']['regiao'])]
    return {'type': 'FeatureCollection', 'features': feats}


def anotar(texto):
    os.makedirs(SAIDA, exist_ok=True)
    open(NOTA, 'a', encoding='utf-8').write(texto.rstrip() + '\n\n')
    print(texto, flush=True)


def pular_sem_segredos():
    agora = datetime.now(BRT).strftime('%d/%m/%Y %H:%M')
    anotar(f'## {agora} (Brasília): AppEEARS pulado\n\nOs segredos EARTHDATA_USERNAME e EARTHDATA_PASSWORD não estão '
           'no repositório (Settings → Secrets and variables → Actions). O passo foi pulado sem erro; com os segredos '
           'cadastrados, basta disparar a tarefa resolucao_appeears de novo.')
    sys.path.insert(0, os.path.join(RAIZ, 'rotinas', 'conferencia'))
    try:
        import aviso_issue
        aviso_issue.comentar('O passo do AppEEARS (3ª forma de medir o MODIS Terra e o MOD16 na resolução nativa) foi '
                             'pulado: faltam os segredos `EARTHDATA_USERNAME` e `EARTHDATA_PASSWORD` no repositório. '
                             'Nada falhou; as opções 1 e 2 seguem valendo. Detalhe em '
                             '`pesquisa/resultados_resolucao/APPEEARS.md`.')
    except Exception as e:  # noqa: BLE001
        print('aviso não enviado:', str(e)[:150], flush=True)
    return 0


def testar_login():
    """[03/12, pedido do responsável depois de cadastrar os segredos: "Terminei tente aí"] só entra e sai do AppEEARS.
    Não imprime usuário, senha nem token."""
    cred = credenciais()
    if not cred:
        print('LOGIN APPEEARS: faltam os segredos EARTHDATA_USERNAME e/ou EARTHDATA_PASSWORD', flush=True)
        return 1
    try:
        r = pedir('POST', '/login', basico=cred, tentativas=2)
    except RuntimeError as e:
        print('LOGIN APPEEARS: recusado:', str(e)[:200], flush=True)
        return 1
    ok = bool(r.get('token'))
    if ok:
        try:
            pedir('POST', '/logout', r['token'], tentativas=1)
        except Exception:  # noqa: BLE001
            pass
    print(f'LOGIN APPEEARS: {"ok (token recebido; validade " + str(r.get("expiration", "?")) + ")" if ok else "sem token"}',
          flush=True)
    return 0 if ok else 1


def main():
    if '--login' in sys.argv:
        return testar_login()
    cred = credenciais()
    if not cred:
        return pular_sem_segredos()
    import sensibilidade_resolucao as R            # inicia o Earth Engine (só leitura)
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    fontes = {f[0]: f for f in R.fontes() if f[0] in CAMADAS}
    meses = {n: sorted(R.amostra(n, fontes[n][2], fontes[n][3])) for n in CAMADAS}
    arq = os.path.join(SAIDA, 'appeears.json')
    estado = json.load(open(arq)) if os.path.exists(arq) else {}

    token = pedir('POST', '/login', basico=cred, dados=None)['token']
    try:
        # 1 e 2. [05/12, "1 busca por vez"] uma tarefa do AppEEARS por vez: a 2ª só é pedida quando a 1ª terminou;
        # espera (o AppEEARS pode levar horas; a fila redispara com código 3)
        geo = None
        while True:
            for n in CAMADAS:
                if n in estado:
                    s = pedir('GET', f'/task/{estado[n]["task_id"]}', token)
                    estado[n]['situacao'] = s.get('status')
                    if s.get('error'):
                        estado[n]['erro'] = str(s['error'])[:200]
            abertas = [n for n in CAMADAS if n in estado and estado[n].get('situacao') not in ('done', 'error')]
            falta = [n for n in CAMADAS if n not in estado]
            if not abertas and falta:
                n = falta[0]
                if geo is None:
                    geo = estados_geojson()
                    estado['_estados'] = [f['properties']['regiao'] for f in geo['features']]
                r = pedir('POST', '/task', token, corpo_tarefa(n, meses[n], geo))
                estado[n] = {'task_id': r['task_id'], 'inicio': datetime.now(BRT).strftime('%d/%m %H:%M'),
                             'meses': meses[n], 'situacao': 'pedida'}
                print(f'   AppEEARS: {n} pedida ({r["task_id"]})', flush=True)
                abertas, falta = [n], falta[1:]
            json.dump(estado, open(arq, 'w'), indent=1)
            print(f'{datetime.now(BRT):%H:%M} AppEEARS: ' +
                  ', '.join(f'{n} {estado[n].get("situacao")}' if n in estado else f'{n} na espera' for n in CAMADAS),
                  flush=True)
            if not abertas and not falta:
                break
            if time.time() > limite - 10 * 60:
                print('Tempo desta vez acabou com tarefas do AppEEARS abertas; a próxima rodada retoma.', flush=True)
                raise SystemExit(3)
            time.sleep(300)

        # 3. baixa só as estatísticas, junta por mês e compara
        tabelas, falhas = [], []
        for n in CAMADAS:
            if estado[n]['situacao'] != 'done':
                falhas.append(f'{n}: tarefa terminou com erro ({estado[n].get("erro", "sem detalhe")})')
                continue
            tid = estado[n]['task_id']
            arqs = [f for f in pedir('GET', f'/bundle/{tid}', token).get('files', [])
                    if f.get('file_name', '').endswith('Statistics.csv')]
            if not arqs:
                falhas.append(f'{n}: o pacote não tem *-Statistics.csv')
                continue
            texto = pedir('GET', f'/bundle/{tid}/{arqs[0]["file_id"]}', token, bruto=True).decode('utf-8', 'replace')
            ap = mensal(n, ler_estatisticas(texto), estado['_estados'], [tuple(x) for x in estado[n]['meses']])
            ee_csv = pd.concat([pd.read_csv(os.path.join(SAIDA, n, f)) for f in os.listdir(os.path.join(SAIDA, n))
                                if f.endswith('.csv')], ignore_index=True) if os.path.isdir(os.path.join(SAIDA, n)) \
                else pd.DataFrame(columns=['regiao', 'ano', 'mes', 'nativa', 'grade_sab'])
            tabelas.append(comparar(n, ap, ee_csv))
    finally:
        try:
            pedir('POST', '/logout', token, tentativas=1)
        except Exception:  # noqa: BLE001
            pass

    T = pd.concat(tabelas, ignore_index=True) if tabelas else pd.DataFrame()
    if len(T):
        T.to_csv(os.path.join(SAIDA, 'APPEEARS.csv'), index=False)
    agora = datetime.now(BRT).strftime('%d/%m/%Y %H:%M')
    txt = [f'## {agora} (Brasília): MODIS Terra e MOD16 pelo AppEEARS da NASA (3ª forma)', '',
           'Pedido do responsável (03/12): "Faça o máximo de testes possíveis" e "Eu tenho já cadastro nesse site da '
           'nasa". Média por estado na projeção sinusoidal do MODIS (nativa), calculada pelo AppEEARS; os 12 meses da '
           'amostra de cada fonte. Diferença conhecida: o AppEEARS usa o estado inteiro, o Earth Engine só os pixels '
           'entregues pelo SAB. Detalhe por estado e mês: `APPEEARS.csv`.', '']
    for n in CAMADAS:
        g = T[T.fonte == n] if len(T) else T
        if not len(g):
            continue
        u = g.unid_dif.iloc[0]
        com = g.appeears.notna().sum()
        txt.append(f'- {n}: {com} de {len(g)} estado-mês com valor do AppEEARS')
        for col, rot in (('nativa', 'Earth Engine nativa'), ('grade_sab', 'grade do SAB')):
            d = g[f'dif_{col}'].dropna()
            if len(d):
                txt.append(f'  - AppEEARS − {rot}: mediana {d.median():+.2f} {u}, '
                           f'mediana do |dif| {d.abs().median():.2f} {u}, maior |dif| {d.abs().max():.2f} {u} '
                           f'({len(d)} estado-mês)')
            else:
                txt.append(f'  - {rot}: sem valor para comparar nesses meses')
        obs = g.obs[g.obs.astype(bool)] if 'obs' in g else []
        if len(obs):
            txt.append(f'  - Observação: {obs.iloc[0]} em {len(obs)} estado-mês (sem valor nesses casos)')
    txt += [f'- ⚠️ {f}' for f in falhas]
    texto = '\n'.join(txt)
    anotar(texto)
    open(os.path.join(SAIDA, 'RESULTADOS.md'), 'a', encoding='utf-8').write('\n' + texto + '\n')
    return 1 if falhas and not len(T) else 0


if __name__ == '__main__':
    sys.exit(main())
