# D39 EVAonline (09/12/2026): conferência SÓ DE LEITURA da evapotranspiração de referência do EVAonline (fusão de
# Kalman do NASA POWER e do Open-Meteo, ajustada ao BR-DWGD) e das fontes que ele usa, contra a ETo FAO-56 das
# estações AUTOMÁTICAS do INMET (independente: o BR-DWGD, a "verdade" do artigo, é a própria ETo do SAB 1961–2025).
# Não muda protocolo, margem nem regra existente; o EVAonline entra só como conferência e métrica de comparação.
#
# Autorização (responsável, 09/12/2026 18h36 Brasília): "Pode criar a tarefa d39_evaonline na fila (baixa o ZIP do
# Zenodo no Actions, confere as colunas e as cidades e roda a comparação só leitura) e dispará-la depois que o
# v19r_asset terminar, anotando em registro/AUDITORIA_PROJETO.md."
#
# Dados: Zenodo, DOI 10.5281/zenodo.19339254 (v1.0.1), EVAonline_validation_v1.0.1_zip.zip, 196,5 MB,
# md5 ca0dc583304114b3e986decf615738c0. Dados CC BY 4.0 (citar o registro); o código deles é AGPL-3.0 e NÃO é
# copiado nem executado aqui: o ZIP só é lido como dado (CSV, Parquet, Excel, JSON).
#
# CRITÉRIOS FIXADOS ANTES DE VER OS DADOS (regra 5; ver pesquisa/resultados_d39_evaonline/CRITERIOS.md, mesmo commit):
#  C1  O ZIP precisa ter o md5 acima; senão a tarefa para (código 1) sem ler nada.
#  C2  Extração segura: nenhum caminho fora da pasta (../ ou absoluto), ZIPs internos abertos até 3 níveis, no máximo
#      6 GB descompactados; o ZIP fica fora de grandes/ (não sobe no artefato) e é apagado no fim.
#  C3  Inventário completo: todo arquivo (caminho, tamanho); de toda tabela, linhas, todas as colunas (também em
#      colunas.csv) e 3 primeiras linhas.
#  C4  Cidades e coordenadas: tabela (ou JSON) com nome + latitude + longitude e no máximo 60 cidades distintas.
#  C5  Colunas reconhecidas só por nome (minúsculas, sem acento; padrões RE_DATA, RE_CIDADE, RE_LAT, RE_LON, RE_ETO, RE_VAR e PALAVRAS do código). Fonte de cada coluna: primeiro
#      pelo nome da coluna; se o nome não disser, pelo caminho do arquivo; se apontar duas fontes, a coluna fica de fora
#      (listada como "não atribuída"). Tabela longa com coluna de fonte: a fonte sai do valor dessa coluna, pela mesma
#      regra. Pelo caminho, vale a parte mais próxima do arquivo (nome do arquivo, depois a pasta dele, e assim por
#      diante) que apontar alguma fonte; as pastas comuns a todos os arquivos do ZIP (a raiz) não contam, e "EVAonline"
#      só conta no nome do arquivo, nunca numa pasta (o pacote inteiro se chama EVAonline). Série das estações
#      que o ZIP traga (inmet, station, estacao, obs, observed) vira "INMET (no ZIP)", fora da comparação (como o Xavier).
#      Colunas de diferença, erro, viés, métrica, limite, incerteza, acumulado, ET real, peso ou contagem (RE_EXCLUI) não
#      são séries; na umidade, no vento e na radiação, também máxima, mínima, rajada, saldo, topo da atmosfera e céu limpo.
#      Toda coluna excluída ou não atribuída vai ao inventário e a nao_atribuidas.csv (séries "corrigidas" não entram).
#      "evapotranspiration" sozinho não é evapotranspiração de referência (no Open-Meteo é a real). Cidade: coluna de cidade ou nome da cidade no caminho do arquivo.
#  C6  Duas séries candidatas para a mesma fonte e cidade: fica a com mais dias válidos até 2020 (empate: a primeira em
#      ordem alfabética de arquivo e coluna); a diferença máxima entre elas no período comum vai ao relatório.
#  C7  Unidade da ETo: mm/dia; série com mediana fora de 0,5–12 é excluída e anotada. Radiação solar (entrada): mediana
#      10–40 → MJ/m²/dia; 2,5–10 → kWh/m²/dia (× 3,6); 80–500 → W/m² (× 0,0864); outra → excluída. Vento: coluna com
#      "10m" no nome → × 0,748 (FAO-56, eq. 47); senão 2 m.
#  C8  Estação de cada cidade: a automática do INMET (pesquisa/dados/d24/estacoes.csv) mais próxima, até 30 km
#      (haversine); acima disso a cidade fica de fora e é listada com a distância.
#  C9  Verdade: ETo FAO-56 diária da estação, do cache do D37 M1 (grandes/d37_m1/estacoes; dia UTC 00–23 da regra do D6,
#      a mesma de todo o M1; a precipitação de 12 a 12 UTC não entra aqui), depois do controle de qualidade do M1 (qc).
#      SAB: ETo do pixel de 0,1° que contém a estação (cache grandes/d37_m1/sab). Período: 01/01/2000 a 31/12/2020
#      (a parte do período do ZIP que tem automática).
#  C10 Dia: para cada fonte, o deslocamento −1, 0 ou +1 dia com a maior correlação mediana por cidade com a estação (a
#      regra do M1, emenda 2 item 7, d37_m1.melhor_desloc); o deslocamento escolhido vai ao relatório.
#  C11 Amostra principal: só os dias em que a estação e TODAS as fontes comparadas (SAB, EVAonline, NASA POWER,
#      Open-Meteo e, se houver, Open-Meteo pela API) têm valor. Sensibilidade: cada fonte com todos os seus pares.
#      Cidade entra com ≥ 365 dias na amostra principal.
#  C12 Medidas: MAE (mm/dia); PBIAS em mm/dia (média da fonte − média da estação) e em % (100 × (Σfonte/Σestação − 1));
#      KGE (r, razão das médias e razão dos coeficientes de variação, como no D37); r. Por cidade e no conjunto (todos
#      os pares juntos; também a mediana das cidades). Diferença de cada fonte para o SAB (fonte − SAB) em MAE, |PBIAS %|
#      e KGE. IC 95% por bootstrap em blocos: bloco = cidade × mês de cada ano (ex.: Balsas, março de 2005), 2.000 sorteios, semente 20261209,
#      percentis 2,5 e 97,5.
#  C13 Variáveis de entrada (se o ZIP trouxer): temperatura máxima e mínima do ar (°C), umidade relativa do ar (%),
#      velocidade do vento a 2 m (m/s), radiação solar (MJ/m²/dia), de cada fonte e do SAB, contra a estação, com as
#      mesmas medidas (PBIAS em % só no vento e na radiação) e o mesmo deslocamento do dia da ETo da fonte.
#  C14 Nada é decidido aqui: o relatório só mede. Sem Earth Engine, sem gravar nada fora de pesquisa/resultados_d39_evaonline/
#      (exceto a pasta temporária e a restauração do cache do M1 em grandes/ no Actions, como as outras tarefas).
#  C15 Se o ZIP não permitir a comparação (sem coordenadas, sem ETo reconhecida de nenhuma fonte, ou nenhuma cidade com
#      estação), sai o inventário com o motivo e a tarefa termina sem a comparação (código 0; o motivo fica no topo do
#      INVENTARIO.md e do EVAONLINE.md).
#
#     python pesquisa/sab_v2/d39_evaonline.py              (na fila: so=d39_evaonline)
#     D39EVA_SINTETICO=1 python pesquisa/sab_v2/d39_evaonline.py   (teste sintético, sem rede)
import glob
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
import zipfile

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
RAIZ = os.path.dirname(PESQ)
for p in (RAIZ, PESQ, AQUI, os.path.join(PESQ, 'chuva'), os.path.join(PESQ, 'solo')):
    sys.path.insert(0, p)

URL = 'https://zenodo.org/records/19339254/files/EVAonline_validation_v1.0.1_zip.zip?download=1'
API = 'https://zenodo.org/api/records/19339254'
NOME_ZIP = 'EVAonline_validation_v1.0.1_zip.zip'
MD5 = 'ca0dc583304114b3e986decf615738c0'
GRANDES = os.path.join(RAIZ, 'grandes', 'd37_m1')                 # cache do M1 (só leitura)
SAIDA = os.path.join(PESQ, 'resultados_d39_evaonline')
ESTACOES = os.path.join(PESQ, 'dados', 'd24', 'estacoes.csv')
MAX_BYTES = 6 * 1024 ** 3
MAX_NIVEL = 3
MAX_CIDADES = 60
DIST_MAX_KM = 30.0
INI, FIM = pd.Timestamp('2000-01-01'), pd.Timestamp('2020-12-31')
MIN_DIAS = 365
N_BOOT = 2000
SEMENTE = 20261209
ETO_FAIXA = (0.5, 12.0)

FONTES = ['EVAonline', 'NASA POWER', 'Open-Meteo', 'Open-Meteo (API)', 'Xavier (no ZIP)', 'INMET (no ZIP)']
COMPARADAS = ['EVAonline', 'NASA POWER', 'Open-Meteo', 'Open-Meteo (API)']        # + SAB; Xavier só como conferência
# palavras de cada fonte (nome normalizado: minúsculas, sem acento, separadores viram '_')
PALAVRAS = {
    'EVAonline': ('evaonline', 'eva_online', 'fusion', 'fused', 'kalman'),
    'NASA POWER': ('nasa', 'power', 'merra'),
    'Open-Meteo': ('open_meteo', 'openmeteo', 'era5'),
    'Xavier (no ZIP)': ('xavier', 'brdwgd', 'br_dwgd'),
    'INMET (no ZIP)': ('inmet', 'station', 'stations', 'estacao', 'estacoes', 'obs', 'observed', 'observado'),
}
# colunas reconhecidas (C5)
RE_DATA = re.compile(r'^(date|data|time|datetime|dia|day|dt)$|(^|_)date($|_)')
RE_CIDADE = re.compile(r'^(city|cidade|site|local|location|municipio|municipality|station|estacao|nome|name|city_name|site_name)$')
RE_LAT = re.compile(r'^(lat|latitude|lat_deg|y)$')
RE_LON = re.compile(r'^(lon|lng|long|longitude|lon_deg|x)$')
RE_FONTE_COL = re.compile(r'^(source|fonte|dataset|provider|origem|model|product)$')
RE_ETO = re.compile(r'(^|_)(eto|et0|et_0|et_o|reference_et|et_ref|fao56|reference_evapotranspiration|fao_evapotranspiration)($|_)|^eto|^et0')
RE_EXCLUI = re.compile(r'(^|_)(diff|dif|difference|error|erro|err|bias|vies|residual|resid|anomaly|anomalia|delta|abs|pct|'
                       r'percent|std|sd|rmse|mae|kge|nse|r2|weight|peso|gain|ganho|var|variance|flag|qc|count|n|pbias|mbe|'
                       r'mape|corr|ratio|uncertainty|uncert|lower|upper|ci|cum|cumsum|actual|aet|eta)($|_)')
RE_EXCLUI_ENT = re.compile(r'(^|_)(max|min|gust|net|toa|extraterrestrial|clear|clrsky|clearsky|rso|rn|ra)($|_)')  # ur, u2, rs
RE_VAR = {
    'tmax': re.compile(r'(^|_)(t2m_max|tmax|temperature_2m_max|tx|t_max|max_temp)($|_)'),
    'tmin': re.compile(r'(^|_)(t2m_min|tmin|temperature_2m_min|tn|t_min|min_temp)($|_)'),
    'ur': re.compile(r'(^|_)(rh2m|rh|relative_humidity_2m_mean|relative_humidity|ur|rh_mean|umidade)($|_)'),
    'u2': re.compile(r'(^|_)(ws2m|u2|wind_speed_2m|ws10m|wind_speed_10m_mean|wind_speed_10m|windspeed_10m_mean|wind_speed|ws)($|_)'),
    'rs': re.compile(r'(^|_)(allsky_sfc_sw_dwn|shortwave_radiation_sum|rs|srad|solar_radiation|radiation)($|_)'),
}
NOME_VAR = {'eto': ('evapotranspiração de referência', 'mm/dia'), 'tmax': ('temperatura máxima do ar', '°C'),
            'tmin': ('temperatura mínima do ar', '°C'), 'ur': ('umidade relativa do ar', '%'),
            'u2': ('velocidade do vento a 2 m', 'm/s'), 'rs': ('radiação solar', 'MJ/m²/dia')}
REL = ('eto', 'u2', 'rs')                                         # PBIAS em % só nestas


def norm(s):
    s = unicodedata.normalize('NFKD', str(s)).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '_', s).strip('_')


def fonte_de(texto):
    """C5: fonte por palavras; None se nenhuma; 'ambígua' se mais de uma. Open-Meteo com 'api' vira a do serviço."""
    t = '_' + norm(texto) + '_'
    achou = {f for f, ps in PALAVRAS.items() if any(('_' + p in t) or (p in t and len(p) > 5) for p in ps)}
    if len(achou) > 1:
        return 'ambígua'
    if not achou:
        return None
    f = achou.pop()
    if f == 'Open-Meteo' and re.search(r'(^|_)api($|_)', t.strip('_')):
        return 'Open-Meteo (API)'
    return f


def fonte_caminho(rel, n_comum=0):
    """C5: pelo caminho, do nome do arquivo para as pastas de cima; vale a primeira parte que apontar alguma fonte
    (ambígua se essa parte apontar duas). As n_comum primeiras pastas (comuns a todos os arquivos do ZIP) não contam;
    EVAonline só pelo nome do arquivo."""
    partes = rel.replace('\\', '/').split('/')
    for i in range(len(partes) - 1, -1, -1):
        if i < n_comum:
            break
        f = fonte_de(partes[i])
        if f == 'EVAonline' and i < len(partes) - 1:          # pasta com "EVAonline" no nome: o pacote todo
            continue
        if f is not None:
            return f
    return None


# ---------------------------------------------------------------- C1 e C2: baixar, conferir e abrir
def md5_de(arq):
    h = hashlib.md5()
    with open(arq, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def baixar(tmp):
    z = os.path.join(tmp, NOME_ZIP)
    for url in (URL,):
        subprocess.run(['curl', '-sSL', '--retry', '5', '--retry-delay', '20', '--max-time', '1800', '-o', z, url], check=False)
        if os.path.exists(z) and md5_de(z) == MD5:
            return z
    # segunda tentativa pelo endereço que a API do Zenodo informa para o arquivo
    try:
        r = subprocess.run(['curl', '-sSL', '--max-time', '120', API], capture_output=True, text=True, check=True)
        for f in json.loads(r.stdout).get('files', []):
            if f.get('key') == NOME_ZIP:
                subprocess.run(['curl', '-sSL', '--retry', '5', '--max-time', '1800', '-o', z, f['links']['self']], check=False)
    except Exception as e:  # noqa: BLE001
        print(f'   ⚠️ API do Zenodo: {str(e)[:120]}', flush=True)
    if not os.path.exists(z):
        raise SystemExit('❌ C1: o ZIP não baixou do Zenodo.')
    m = md5_de(z)
    if m != MD5:
        raise SystemExit(f'❌ C1: md5 diferente ({m} ≠ {MD5}); nada foi lido.')
    return z


def extrair_seguro(z, destino, nivel=1, total=None, avisos=None):
    """C2. Extrai sem sair da pasta; ZIPs internos até MAX_NIVEL; para se passar de MAX_BYTES."""
    total = total if total is not None else [0]
    avisos = avisos if avisos is not None else []
    base = os.path.realpath(destino)
    with zipfile.ZipFile(z) as f:
        for i in f.infolist():
            alvo = os.path.realpath(os.path.join(base, i.filename))
            if i.filename.startswith(('/', '\\')) or '..' in i.filename.replace('\\', '/').split('/') or \
                    not (alvo == base or alvo.startswith(base + os.sep)):
                avisos.append(f'entrada ignorada (caminho fora da pasta): {i.filename}')
                continue
            if i.is_dir():
                os.makedirs(alvo, exist_ok=True)
                continue
            total[0] += i.file_size
            if total[0] > MAX_BYTES:
                raise SystemExit('❌ C2: mais de 6 GB descompactados; parado.')
            os.makedirs(os.path.dirname(alvo), exist_ok=True)
            with f.open(i) as src, open(alvo, 'wb') as dst:
                shutil.copyfileobj(src, dst, 1 << 20)
            if alvo.lower().endswith('.zip') and zipfile.is_zipfile(alvo):
                if nivel >= MAX_NIVEL:
                    avisos.append(f'ZIP interno além de {MAX_NIVEL} níveis não aberto: {i.filename}')
                    continue
                sub = alvo[:-4] + '__zip'
                os.makedirs(sub, exist_ok=True)
                extrair_seguro(alvo, sub, nivel + 1, total, avisos)
                os.remove(alvo)
    return avisos


# ---------------------------------------------------------------- C3: inventário
TABELA = ('.csv', '.csv.gz', '.txt', '.tsv', '.parquet', '.xlsx', '.xls', '.json')


def garantir_libs():
    """Parquet e Excel: instala pyarrow/openpyxl só no Actions, se faltar (não muda o requirements das outras tarefas)."""
    falta = []
    for mod, pkg in (('pyarrow', 'pyarrow'), ('openpyxl', 'openpyxl')):
        try:
            __import__(mod)
        except ImportError:
            falta.append(pkg)
    if falta and os.environ.get('GITHUB_ACTIONS') == 'true':
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q'] + falta, check=False)


def ler_tabela(arq):
    a = arq.lower()
    if a.endswith('.parquet'):
        return pd.read_parquet(arq)
    if a.endswith(('.xlsx', '.xls')):
        return pd.read_excel(arq)
    if a.endswith('.json'):
        with open(arq, encoding='utf-8', errors='replace') as f:
            j = json.load(f)
        if isinstance(j, list) and j and isinstance(j[0], dict):
            return pd.DataFrame(j)
        if isinstance(j, dict):
            linhas = [dict(v, **{'city': k}) for k, v in j.items() if isinstance(v, dict)]
            if linhas:
                return pd.DataFrame(linhas)
        raise ValueError('JSON sem tabela')
    if a.endswith('.txt'):
        with open(arq, 'rb') as f:
            ini = f.read(4096).decode('utf-8', 'replace')
        if ini.count(',') + ini.count(';') + ini.count('\t') < 3:
            raise ValueError('texto sem tabela')
    d = pd.read_csv(arq, sep=',', low_memory=False, encoding_errors='replace')
    if d.shape[1] == 1:
        d = pd.read_csv(arq, sep=';', decimal=',', low_memory=False, encoding_errors='replace')
    if d.shape[1] == 1:
        d = pd.read_csv(arq, sep='\t', low_memory=False, encoding_errors='replace')
    return d


def inventario(pasta):
    arqs, tabs = [], {}
    for a in sorted(glob.glob(os.path.join(pasta, '**', '*'), recursive=True)):
        if os.path.isdir(a):
            continue
        rel = os.path.relpath(a, pasta)
        info = {'arquivo': rel, 'bytes': os.path.getsize(a), 'linhas': None, 'colunas': None, 'nota': ''}
        if rel.lower().endswith(TABELA):
            try:
                d = ler_tabela(a)
                d.columns = [str(c) for c in d.columns]
                info['linhas'], info['colunas'] = len(d), list(d.columns)
                tabs[rel] = d
            except Exception as e:  # noqa: BLE001
                info['nota'] = f'não lido: {str(e)[:80]}'
        arqs.append(info)
    return arqs, tabs


# ---------------------------------------------------------------- C4: cidades
def cidades(tabs):
    cand = []
    for rel, d in tabs.items():
        cols = {norm(c): c for c in d.columns}
        c_cid = next((cols[k] for k in cols if RE_CIDADE.match(k)), None)
        c_lat = next((cols[k] for k in cols if RE_LAT.match(k)), None)
        c_lon = next((cols[k] for k in cols if RE_LON.match(k)), None)
        if not (c_cid and c_lat and c_lon):
            continue
        u = d[[c_cid, c_lat, c_lon]].copy()
        u.columns = ['cidade', 'lat', 'lon']
        u['lat'], u['lon'] = pd.to_numeric(u.lat, errors='coerce'), pd.to_numeric(u.lon, errors='coerce')
        u = u.dropna().drop_duplicates('cidade')
        u = u[u.lat.between(-35, 6) & u.lon.between(-75, -28)]
        if 0 < len(u) <= MAX_CIDADES:
            cand.append((len(u), rel, u))
    if not cand:
        return None, None
    cand.sort(key=lambda x: -x[0])
    return cand[0][2].reset_index(drop=True), cand[0][1]


def cidade_no_texto(texto, cid):
    t = '_' + norm(texto) + '_'
    achou = [c for c in cid.cidade if '_' + norm(c) + '_' in t or (len(norm(c)) > 4 and norm(c) in t)]
    if not achou:      # nome sem a UF (ex.: "piracicaba_sp" na tabela, "piracicaba" no arquivo)
        achou = [c for c in cid.cidade if len(norm(c).split('_')[0]) > 4 and '_' + norm(c).split('_')[0] + '_' in t]
    achou = sorted(set(achou), key=lambda c: -len(norm(c)))
    return achou[0] if achou else None


# ---------------------------------------------------------------- C5–C7: séries do ZIP
def datas_de(s):
    x = pd.to_datetime(s.astype(str).str[:10], format='%Y-%m-%d', errors='coerce')
    if x.notna().mean() < 0.9:
        x = pd.to_datetime(s, errors='coerce', dayfirst=True)
    return x if x.notna().mean() >= 0.9 else None


def unidade_rs(x):
    m = float(np.nanmedian(x)) if np.isfinite(x).any() else np.nan
    if 10 <= m <= 40:
        return x, 'MJ/m²/dia'
    if 2.5 <= m < 10:
        return x * 3.6, 'kWh/m²/dia × 3,6'
    if 80 <= m <= 500:
        return x * 0.0864, 'W/m² × 0,0864'
    return None, f'mediana {m:.2f}: unidade não reconhecida'


def pastas_comuns(rels):
    """Quantas pastas do começo do caminho são comuns a todos os arquivos (nunca o nome do arquivo)."""
    rels = [r.replace('\\', '/') for r in rels]
    if not rels:
        return 0
    if len(rels) == 1:
        return len(rels[0].split('/')) - 1
    comum = os.path.commonpath(rels).replace('\\', '/')
    return len(comum.split('/')) if comum else 0


def series(tabs, cid, n_comum=0):
    """Devolve lista de candidatas: dict(fonte, cidade, var, arquivo, coluna, serie (Series por data), nota)."""
    out, nao = [], []
    for rel, d in tabs.items():
        cols = {norm(c): c for c in d.columns}
        c_data = next((cols[k] for k in cols if RE_DATA.search(k)), None)
        if c_data is None:
            continue
        dt = datas_de(d[c_data])
        if dt is None:
            continue
        c_cid = next((cols[k] for k in cols if RE_CIDADE.match(k)), None)
        c_fon = next((cols[k] for k in cols if RE_FONTE_COL.match(k)), None)
        alvos = []
        for k, c in cols.items():
            if c in (c_data, c_cid, c_fon):
                continue
            if RE_EXCLUI.search(k):
                if RE_ETO.search(k) or any(rx.search(k) for rx in RE_VAR.values()):
                    nao.append({'arquivo': rel, 'coluna': c, 'cidade': '', 'motivo': 'excluída: não é série (RE_EXCLUI)'})
                continue
            if RE_ETO.search(k):
                alvos.append(('eto', c, k))
                continue
            for v, rx in RE_VAR.items():
                if v in ('ur', 'u2', 'rs') and RE_EXCLUI_ENT.search(k):
                    if rx.search(k):
                        nao.append({'arquivo': rel, 'coluna': c, 'cidade': '', 'motivo': 'excluída: máxima, mínima, saldo ou céu limpo (RE_EXCLUI_ENT)'})
                    continue
                if rx.search(k):
                    alvos.append((v, c, k))
                    break
        if not alvos:
            continue
        grupos = [(None, d.index)]
        if c_cid is not None:
            grupos = [(g, idx) for g, idx in d.groupby(c_cid).groups.items()]
        for gc, idx in grupos:
            cidade = cidade_no_texto(str(gc), cid) if gc is not None else cidade_no_texto(rel, cid)
            if cidade is None:
                continue
            sub = d.loc[idx]
            fgrupos = [(None, sub.index)] if c_fon is None else list(sub.groupby(c_fon).groups.items())
            for fv, fidx in fgrupos:
                for v, c, k in alvos:
                    f = fonte_de(k)
                    origem = 'coluna'
                    if f is None and fv is not None:
                        f, origem = fonte_de(str(fv)), 'coluna de fonte'
                    if f is None:
                        f, origem = fonte_caminho(rel, n_comum), 'caminho'
                    if f in (None, 'ambígua'):
                        nao.append({'arquivo': rel, 'coluna': c, 'cidade': cidade, 'motivo': f or 'sem fonte'})
                        continue
                    x = pd.to_numeric(sub.loc[fidx, c], errors='coerce')
                    s = pd.Series(x.to_numpy(float), index=dt.loc[fidx].to_numpy()).dropna()
                    s = s[~s.index.isna()]
                    s = s.groupby(level=0).mean()
                    nota = f'fonte pelo(a) {origem}'
                    if v == 'u2' and '10m' in k.replace('_', ''):
                        s, nota = s * 0.748, nota + '; vento de 10 m × 0,748'
                    if v == 'rs':
                        s2, u = unidade_rs(s.to_numpy())
                        if s2 is None:
                            nao.append({'arquivo': rel, 'coluna': c, 'cidade': cidade, 'motivo': u})
                            continue
                        s, nota = pd.Series(s2, index=s.index), nota + f'; radiação em {u}'
                    if v == 'eto':
                        med = float(s.median()) if len(s) else np.nan
                        if not (ETO_FAIXA[0] <= med <= ETO_FAIXA[1]):
                            nao.append({'arquivo': rel, 'coluna': c, 'cidade': cidade, 'motivo': f'evapotranspiração de referência: mediana {med:.2f} fora de 0,5–12'})
                            continue
                    out.append({'fonte': f, 'cidade': cidade, 'var': v, 'arquivo': rel, 'coluna': c, 'serie': s, 'nota': nota})
    return out, nao


def escolher(cands):
    """C6: por (fonte, cidade, variável), fica a série com mais dias até 2020; anota a maior diferença entre elas."""
    esc, conf = {}, []
    chaves = {}
    for c in cands:
        chaves.setdefault((c['fonte'], c['cidade'], c['var']), []).append(c)
    for k, lst in chaves.items():
        lst = sorted(lst, key=lambda c: (-int((c['serie'].index <= FIM).sum()), c['arquivo'], str(c['coluna'])))
        esc[k] = lst[0]
        for o in lst[1:]:
            a, b = lst[0]['serie'].align(o['serie'], join='inner')
            dif = float(np.nanmax(np.abs(a - b))) if len(a) else np.nan
            conf.append({'fonte': k[0], 'cidade': k[1], 'var': k[2], 'escolhida': f"{lst[0]['arquivo']}:{lst[0]['coluna']}",
                         'outra': f"{o['arquivo']}:{o['coluna']}", 'dias_comuns': len(a), 'maior_diferenca': dif})
    return esc, conf


# ---------------------------------------------------------------- C8: estação de cada cidade
def haversine(la1, lo1, la2, lo2):
    la1, lo1, la2, lo2 = map(np.radians, (la1, lo1, la2, lo2))
    a = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371.0 * np.arcsin(np.sqrt(a))


def estacao_de(cid, meta):
    linhas = []
    for r in cid.itertuples():
        dist = haversine(r.lat, r.lon, meta.lat.to_numpy(), meta.lon.to_numpy())
        i = int(np.argmin(dist))
        linhas.append({'cidade': r.cidade, 'lat': r.lat, 'lon': r.lon, 'codigo': meta.codigo.iloc[i],
                       'dist_km': float(dist[i]), 'entra': bool(dist[i] <= DIST_MAX_KM)})
    return pd.DataFrame(linhas)


# ---------------------------------------------------------------- C12: medidas e bootstrap em blocos
def somas_blocos(o, s, bloco):
    """Somas por bloco: n, Σo, Σs, Σo², Σs², Σos, Σ|s−o|."""
    nb = int(bloco.max()) + 1
    f = lambda w: np.bincount(bloco, weights=w, minlength=nb)  # noqa: E731
    return np.stack([np.bincount(bloco, minlength=nb).astype(float), f(o), f(s), f(o * o), f(s * s), f(o * s),
                     f(np.abs(s - o))], axis=1)


def med(S):
    """S: (..., 7) somas -> dict de arrays: n, media_obs, media_fonte, pbias_mm, pbias_pct, mae, r, kge."""
    n, so, ss, soo, sss, sos, sad = (S[..., i] for i in range(7))
    with np.errstate(all='ignore'):
        mo, ms = so / n, ss / n
        vo, vs = soo / n - mo ** 2, sss / n - ms ** 2
        r = (sos / n - mo * ms) / np.sqrt(vo * vs)
        beta = ms / mo
        gama = (np.sqrt(vs) / ms) / (np.sqrt(vo) / mo)
        return {'n': n, 'media_obs': mo, 'media_fonte': ms, 'pbias_mm': ms - mo, 'pbias_pct': 100 * (ss / so - 1),
                'mae': sad / n, 'r': r, 'kge': 1 - np.sqrt((r - 1) ** 2 + (beta - 1) ** 2 + (gama - 1) ** 2)}


def medir(t, fontes, var, rng_seed=SEMENTE):
    """t: DataFrame com cidade, data, obs e uma coluna por fonte (já na amostra). Medidas por cidade e no conjunto,
    IC 95% por blocos cidade × mês, e diferença de cada fonte para o SAB."""
    linhas = []
    escopos = [('Conjunto', t)] + [(c, g) for c, g in t.groupby('cidade')]
    for esc, g in escopos:
        if len(g) == 0:
            continue
        bl = pd.factorize(g.cidade.astype(str) + '|' + g.data.dt.strftime('%Y-%m'))[0]
        nb = int(bl.max()) + 1
        rng = np.random.default_rng(rng_seed)
        pesos = np.stack([np.bincount(rng.integers(0, nb, nb), minlength=nb) for _ in range(N_BOOT)]).astype(float)
        o = g.obs.to_numpy(float)
        boot = {}
        for f in fontes:
            S = somas_blocos(o, g[f].to_numpy(float), bl)
            ponto = med(S.sum(0))
            bs = med(pesos @ S)
            boot[f] = bs
            linhas.append({'variavel': var, 'escopo': esc, 'fonte': f, **{k: float(v) for k, v in ponto.items()},
                           **{f'{k}_ic': (float(np.nanpercentile(bs[k], 2.5)), float(np.nanpercentile(bs[k], 97.5)))
                              for k in ('mae', 'pbias_mm', 'pbias_pct', 'kge')}})
        if 'SAB' in boot:
            ref = [x for x in linhas if x['escopo'] == esc and x['fonte'] == 'SAB' and x['variavel'] == var][0]
            for x in linhas:
                if x['escopo'] != esc or x['variavel'] != var or x['fonte'] == 'SAB':
                    continue
                b = boot[x['fonte']]
                for k, fn in (('mae', lambda m: m['mae']), ('abs_pbias_pct', lambda m: np.abs(m['pbias_pct'])),
                              ('kge', lambda m: m['kge'])):
                    pv = (abs(x['pbias_pct']) - abs(ref['pbias_pct'])) if k == 'abs_pbias_pct' else (x[k] - ref[k])
                    d = fn(b) - fn(boot['SAB'])
                    x[f'dif_{k}'] = float(pv)
                    x[f'dif_{k}_ic'] = (float(np.nanpercentile(d, 2.5)), float(np.nanpercentile(d, 97.5)))
    return linhas


# ---------------------------------------------------------------- C9: estação e SAB (cache do M1)
def ler_m1(codigos):
    import artefatos_grandes
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        artefatos_grandes.restaurar({'d37_m1'}, exigidos=['d37_m1/estacoes/*.csv.gz', 'd37_m1/sab/*.npz'],
                                    marca=os.path.join(GRANDES, '.restaurado'))
    import d37_m1 as M1
    import d15_analise as A
    anos = range(INI.year, FIM.year + 1)
    est = []
    for f in sorted(glob.glob(os.path.join(GRANDES, 'estacoes', '*.csv.gz'))):
        if int(os.path.basename(f)[:4]) in anos:
            x = pd.read_csv(f, dtype={'codigo': str}, parse_dates=['data'])
            est.append(x[x.codigo.isin(codigos)])
    if not est:
        raise SystemExit('❌ C9: cache de estações do M1 não encontrado em grandes/d37_m1/estacoes.')
    est = pd.concat(est, ignore_index=True)
    est, cont = M1.qc(est)
    A.GRANDES = GRANDES
    sab = A.ler('sab', anos=set(anos))
    sab['codigo'] = sab.ponto.astype(str)
    sab = sab[sab.codigo.isin(codigos)].drop(columns='ponto')
    return est, sab, cont


# ---------------------------------------------------------------- relatório
def fmt(x, nd=2):
    return '—' if x is None or not np.isfinite(x) else f'{x:.{nd}f}'.replace('.', ',')


def fic(ic, nd=2):
    return f'[{fmt(ic[0], nd)}; {fmt(ic[1], nd)}]'


def tabela(linhas, var):
    un = NOME_VAR[var][1]
    L = [f'| Escopo | Fonte | Dias | Estação ({un}) | Fonte ({un}) | PBIAS ({un}) | PBIAS (%) | MAE ({un}) | KGE | r | '
         'Fonte − SAB: MAE | Fonte − SAB: abs(PBIAS %) | Fonte − SAB: KGE |', '|' + '---|' * 13]
    for x in linhas:
        if x['variavel'] != var:
            continue
        pp = f"{fmt(x['pbias_pct'], 1)} {fic(x['pbias_pct_ic'], 1)}" if var in REL else '—'
        dif = ['—'] * 3
        if 'dif_mae' in x:
            dif = [f"{fmt(x['dif_mae'])} {fic(x['dif_mae_ic'])}",
                   (f"{fmt(x['dif_abs_pbias_pct'], 1)} {fic(x['dif_abs_pbias_pct_ic'], 1)}" if var in REL else '—'),
                   f"{fmt(x['dif_kge'], 3)} {fic(x['dif_kge_ic'], 3)}"]
        L.append(f"| {x['escopo']} | {x['fonte']} | {int(x['n']):,} | {fmt(x['media_obs'])} | {fmt(x['media_fonte'])} | "
                 f"{fmt(x['pbias_mm'])} {fic(x['pbias_mm_ic'])} | {pp} | {fmt(x['mae'])} {fic(x['mae_ic'])} | "
                 f"{fmt(x['kge'], 3)} {fic(x['kge_ic'], 3)} | {fmt(x['r'], 3)} | " + ' | '.join(dif) + ' |')
    return L


def mediana_cidades(linhas, var):
    df = pd.DataFrame([x for x in linhas if x['variavel'] == var and x['escopo'] != 'Conjunto'])
    if df.empty:
        return []
    L = ['', f'Mediana das cidades ({NOME_VAR[var][1]}):', '', '| Fonte | Cidades | MAE | PBIAS | PBIAS (%) | KGE |',
         '|---|---|---|---|---|---|']
    for f, g in df.groupby('fonte', sort=False):
        L.append(f"| {f} | {len(g)} | {fmt(g.mae.median())} | {fmt(g.pbias_mm.median())} | "
                 f"{fmt(g.pbias_pct.median(), 1) if var in REL else '—'} | {fmt(g.kge.median(), 3)} |")
    return L


def escrever(nome, L):
    os.makedirs(SAIDA, exist_ok=True)
    with open(os.path.join(SAIDA, nome), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')


def agora():
    from datetime import datetime, timedelta, timezone
    return datetime.now(timezone(timedelta(hours=-3))).strftime('%d/%m/%Y %H:%M')


# ---------------------------------------------------------------- principal
def rodar(z=None, meta=None):
    tmp = tempfile.mkdtemp(prefix='d39eva_', dir=os.environ.get('RUNNER_TEMP') or None)
    try:
        if z is None:
            z = baixar(tmp)
        else:
            m = md5_de(z)
            if m != MD5 and os.environ.get('D39EVA_SINTETICO') != '1':
                raise SystemExit(f'❌ C1: md5 diferente ({m} ≠ {MD5}); nada foi lido.')
        print(f'   ZIP ok: {os.path.getsize(z) / 1e6:.1f} MB, md5 {md5_de(z)}', flush=True)
        pasta = os.path.join(tmp, 'zip')
        os.makedirs(pasta)
        avisos = extrair_seguro(z, pasta)
        garantir_libs()
        arqs, tabs = inventario(pasta)
        cid, cid_arq = cidades(tabs)
        n_comum = pastas_comuns([a['arquivo'] for a in arqs])
        cands, nao = series(tabs, cid, n_comum) if cid is not None else ([], [])
        esc, conf = escolher(cands)
        if meta is None:
            meta = pd.read_csv(ESTACOES, dtype={'codigo': str})
            meta = meta[(meta.lat >= -34) & (meta.lat <= 5.4) & (meta.codigo != 'C891')].reset_index(drop=True)
        liga = estacao_de(cid, meta) if cid is not None else pd.DataFrame()
        # ---- inventário (C3–C8)
        I = [f'# D39 EVAonline: inventário do ZIP do Zenodo ({agora()}, Brasília)', '',
             f'Registro: DOI 10.5281/zenodo.19339254 (v1.0.1), `{NOME_ZIP}`, md5 conferido `{MD5}`. Dados CC BY 4.0. '
             'Critérios fixados antes de ver os dados: `CRITERIOS.md` e cabeçalho de `pesquisa/sab_v2/d39_evaonline.py`.', '',
             f'{len(arqs)} arquivos, {sum(a["bytes"] for a in arqs) / 1e6:.1f} MB descompactados; {len(tabs)} tabelas lidas.']
        if avisos:
            I += ['', 'Avisos da extração:'] + [f'- {a}' for a in avisos]
        I += ['', '## Cidades e coordenadas (C4) e estação do INMET mais próxima (C8)', '']
        if cid is None:
            I.append('Nenhuma tabela com cidade, latitude e longitude.')
        else:
            I += [f'Fonte das coordenadas: `{cid_arq}` ({len(cid)} cidades).', '',
                  '| Cidade | Latitude | Longitude | Automática mais próxima | Distância (km) | Entra (≤ 30 km) |', '|---|---|---|---|---|---|']
            for r in liga.itertuples():
                I.append(f'| {r.cidade} | {r.lat:.4f} | {r.lon:.4f} | {r.codigo} | {fmt(r.dist_km, 1)} | {"sim" if r.entra else "não"} |')
        I += ['', '## Séries reconhecidas (C5–C7)', '', '| Fonte | Cidade | Variável | Arquivo | Coluna | Dias | Até | Nota |',
              '|---|---|---|---|---|---|---|---|']
        for (f, c, v), s in sorted(esc.items()):
            se = s['serie']
            I.append(f"| {f} | {c} | {NOME_VAR[v][0]} | `{s['arquivo']}` | `{s['coluna']}` | {len(se):,} | "
                     f"{se.index.min():%Y-%m-%d}–{se.index.max():%Y-%m-%d} | {s['nota']} |")
        if conf:
            I += ['', 'Séries repetidas (C6; fica a de mais dias):', '', '| Fonte | Cidade | Variável | Escolhida | Outra | Dias comuns | Maior diferença |',
                  '|---|---|---|---|---|---|---|']
            I += [f"| {x['fonte']} | {x['cidade']} | {NOME_VAR[x['var']][0]} | `{x['escolhida']}` | `{x['outra']}` | {x['dias_comuns']} | {fmt(x['maior_diferenca'], 3)} |" for x in conf]
        if nao:
            nd = pd.DataFrame(nao).drop_duplicates(['arquivo', 'coluna', 'motivo'])
            os.makedirs(SAIDA, exist_ok=True)
            pd.DataFrame(nao).to_csv(os.path.join(SAIDA, 'nao_atribuidas.csv'), index=False)
            I += ['', f'Colunas não atribuídas ({len(nd)}; uma linha por arquivo e coluna):', '', '| Arquivo | Coluna | Motivo |', '|---|---|---|']
            I += [f'| `{r.arquivo}` | `{r.coluna}` | {r.motivo} |' for r in nd.itertuples()]
        I += ['', '## Todos os arquivos (C3)', '', '| Arquivo | Tamanho (KB) | Linhas | Colunas | Nota |', '|---|---|---|---|---|']
        for a in arqs:
            cols = ', '.join(f'`{c}`' for c in a['colunas']) if a['colunas'] else ''
            I.append(f"| `{a['arquivo']}` | {a['bytes'] / 1024:,.0f} | {a['linhas'] if a['linhas'] is not None else ''} | {cols} | {a['nota']} |")
        I += ['', '## Três primeiras linhas de cada tabela', '']
        for rel, d in tabs.items():
            I += [f'`{rel}`', '', '```', d.head(3).to_csv(index=False).strip(), '```', '']
        # ---- C15: dá para comparar?
        fontes_eto = sorted({f for (f, c, v) in esc if v == 'eto' and f in COMPARADAS})
        motivo = None
        if cid is None:
            motivo = 'o ZIP não traz tabela de cidades com coordenadas'
        elif not fontes_eto:
            motivo = 'nenhuma série de evapotranspiração de referência do EVAonline, NASA POWER ou Open-Meteo foi reconhecida'
        elif not liga.entra.any():
            motivo = 'nenhuma cidade tem automática do INMET a até 30 km'
        if motivo:
            I[1:1] = ['', f'⚠️ **COMPARAÇÃO NÃO FEITA (C15): {motivo}.**']
        if len(liga) and liga.codigo.duplicated().any():
            I += ['', 'Atenção: mais de uma cidade com a mesma automática (a estação conta mais de uma vez no conjunto e '
                  'as duas cidades entram juntas na escolha do deslocamento do dia): ' +
                  ', '.join(sorted(set(liga.codigo[liga.codigo.duplicated()]))) + '.']
        escrever('INVENTARIO.md', I)
        pd.DataFrame([{'arquivo': a['arquivo'], 'posicao': i, 'coluna': c} for a in arqs for i, c in enumerate(a['colunas'] or [])],
                     columns=['arquivo', 'posicao', 'coluna']).to_csv(os.path.join(SAIDA, 'colunas.csv'), index=False)
        mp = pd.DataFrame([{k: v for k, v in s.items() if k != 'serie'} | {'dias': len(s['serie'])} for s in esc.values()])
        os.makedirs(SAIDA, exist_ok=True)
        mp.to_csv(os.path.join(SAIDA, 'mapeamento.csv'), index=False)
        if motivo:
            escrever('EVAONLINE.md', [f'# D39 EVAonline × automáticas do INMET ({agora()}, Brasília)', '',
                                      f'⚠️ **COMPARAÇÃO NÃO FEITA (C15): {motivo}.** Ver `INVENTARIO.md` para as colunas e os arquivos.'])
            print(f'⚠️ comparação não feita: {motivo}', flush=True)
            return 0
        return comparar(esc, liga[liga.entra], fontes_eto, cid_arq, liga)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def comparar(esc, liga, fontes_eto, cid_arq, liga_todas):
    import d37_m1 as M1
    est, sab, cont = ler_m1(set(liga.codigo))
    R, L = [], [f'# D39 EVAonline × automáticas do INMET: evapotranspiração de referência ({agora()}, Brasília)', '',
                'Só leitura. Verdade: evapotranspiração de referência FAO-56 diária das automáticas do INMET (cache do D37 M1, controle de qualidade do M1), '
                f'{INI:%Y}–{FIM:%Y}. SAB: pixel de 0,1° que contém a estação (BR-DWGD neste período). EVAonline, NASA POWER e '
                'Open-Meteo: séries do ZIP do Zenodo (DOI 10.5281/zenodo.19339254, v1.0.1; CC BY 4.0) nas coordenadas da cidade. '
                'Critérios fixados antes de ver os dados: `CRITERIOS.md`. Nada aqui decide: só mede.', '',
                'Atenção: o EVAonline foi ajustado ao BR-DWGD (Xavier), que é a evapotranspiração de referência do SAB neste período; por isso a conferência '
                'independente é contra as estações, não contra o Xavier.', '']
    if any(cont.values()):
        L += ['Controle de qualidade das estações (valores retirados): ' + '; '.join(f'{k} {v}' for k, v in cont.items() if v) + '.', '']
    fora = liga_todas[~liga_todas.entra]
    if len(fora):
        L += ['Cidades sem automática a até 30 km (fora): ' + '; '.join(f'{r.cidade} ({fmt(r.dist_km, 0)} km de {r.codigo})' for r in fora.itertuples()) + '.', '']
    variaveis = ['eto'] + [v for v in RE_VAR if any(k[2] == v for k in esc)]
    lags = {}
    for var in variaveis:
        fontes = [f for f in (COMPARADAS if var == 'eto' else COMPARADAS) if any((f, c, var) in esc for c in liga.cidade)]
        if not fontes or var not in est:
            continue
        # tabela longa por cidade: estação, SAB e fontes no mesmo dia (C9–C11)
        partes = []
        for r in liga.itertuples():
            e = est[est.codigo == r.codigo].set_index('data')[var]
            s = sab[sab.codigo == r.codigo].set_index('data')[var] if var in sab else pd.Series(dtype=float)
            dias = pd.date_range(INI, FIM, freq='D')
            t = pd.DataFrame({'cidade': r.cidade, 'codigo': r.codigo, 'data': dias, 'obs': e.reindex(dias).to_numpy(),
                              'SAB': s.reindex(dias).to_numpy()})
            for f in fontes:
                if (f, r.cidade, var) in esc:
                    t[f] = esc[(f, r.cidade, var)]['serie'].reindex(dias).to_numpy()
                else:
                    t[f] = np.nan
            partes.append(t)
        t = pd.concat(partes, ignore_index=True)
        # C10: deslocamento do dia de cada fonte (escolhido na ETo e repetido nas variáveis de entrada)
        for f in ['SAB'] + fontes:
            if var == 'eto':
                x = t[['codigo', 'data']].assign(eto_e=t.obs, eto_s=t[f])
                lags[f], rr = M1.melhor_desloc(x, 'eto')
                L.append(f'Deslocamento do dia, {f}: {lags[f]:+d} (r mediano por cidade {fmt(rr, 3)}).')
            lag = lags.get(f, 0)
            if lag:
                t[f] = t.groupby('cidade')[f].shift(-lag)
        if var == 'eto':
            L.append('')
        cols = ['SAB'] + fontes
        principal = t.dropna(subset=['obs'] + cols)
        n_cid = principal.groupby('cidade').size()
        principal = principal[principal.cidade.isin(n_cid[n_cid >= MIN_DIAS].index)]
        nome, un = NOME_VAR[var]
        L += [f'## {nome} ({un})', '',
              f'Amostra principal (C11): {principal.cidade.nunique()} cidades, {len(principal):,} dias com estação e todas as fontes '
              f'({", ".join(cols)}). Valores com IC 95% por bootstrap em blocos cidade × mês (2.000 sorteios).', '']
        if principal.empty:
            L += ['Sem cidade com ≥ 365 dias comuns.', '']
        else:
            lin = medir(principal, cols, var)
            for x in lin:
                x['amostra'] = 'principal'
            R += lin
            L += tabela(lin, var) + mediana_cidades(lin, var) + ['']
        # sensibilidade: cada fonte com todos os seus pares
        sens = []
        for f in cols:
            u = t.dropna(subset=['obs', f])
            nc = u.groupby('cidade').size()
            u = u[u.cidade.isin(nc[nc >= MIN_DIAS].index)]
            if u.empty:
                continue
            lin = [x for x in medir(u, [f], var) if x['escopo'] == 'Conjunto']
            for x in lin:
                x['amostra'] = 'todos os pares da fonte'
            sens += lin
        R += sens
        if sens:
            L += [f'Sensibilidade (C11): cada fonte com todos os seus pares, conjunto ({un}).', '',
                  '| Fonte | Dias | PBIAS | PBIAS (%) | MAE | KGE |', '|---|---|---|---|---|---|']
            L += [f"| {x['fonte']} | {int(x['n']):,} | {fmt(x['pbias_mm'])} {fic(x['pbias_mm_ic'])} | "
                  f"{fmt(x['pbias_pct'], 1) if var in REL else '—'} | {fmt(x['mae'])} {fic(x['mae_ic'])} | {fmt(x['kge'], 3)} {fic(x['kge_ic'], 3)} |"
                  for x in sens] + ['']
    # conferência: Xavier do ZIP × SAB (devem ser quase iguais; só informativo)
    xv = [(c, s) for (f, c, v), s in esc.items() if f == 'Xavier (no ZIP)' and v == 'eto' and c in set(liga.cidade)]
    if xv:
        L += ['## Conferência: evapotranspiração de referência do Xavier no ZIP × a do SAB (mm/dia)', '',
              'Só informativo (o Xavier do ZIP está na coordenada da cidade; o SAB no pixel da estação).', '',
              '| Cidade | Dias | Diferença média | MAE |', '|---|---|---|---|']
        for c, s in xv:
            cod = liga.set_index('cidade').codigo[c]
            sb = sab[sab.codigo == cod].set_index('data')['eto'] if 'eto' in sab else pd.Series(dtype=float)
            a, b = s['serie'].align(sb, join='inner')
            ok = np.isfinite(a) & np.isfinite(b)
            L.append(f'| {c} | {int(ok.sum()):,} | {fmt(float((a[ok] - b[ok]).mean()))} | {fmt(float((a[ok] - b[ok]).abs().mean()))} |')
        L.append('')
    L += ['Arquivos: `INVENTARIO.md` (colunas, cidades, arquivos), `mapeamento.csv` (série usada por fonte e cidade), '
          '`medidas.csv` (todas as medidas e IC).']
    escrever('EVAONLINE.md', L)
    df = pd.DataFrame(R)
    for c in [c for c in df.columns if c.endswith('_ic')]:
        df[c + '_inf'] = df[c].map(lambda x: x[0] if isinstance(x, tuple) else np.nan)
        df[c + '_sup'] = df[c].map(lambda x: x[1] if isinstance(x, tuple) else np.nan)
        df = df.drop(columns=c)
    df.to_csv(os.path.join(SAIDA, 'medidas.csv'), index=False)
    print('✅ D39 EVAonline: comparação pronta', flush=True)
    return 0


# ---------------------------------------------------------------- teste sintético (sem rede)
def sintetico():
    global GRANDES, SAIDA, N_BOOT
    raiz = tempfile.mkdtemp(prefix='d39eva_sint_')
    GRANDES, SAIDA, N_BOOT = os.path.join(raiz, 'grandes'), os.path.join(raiz, 'saida'), 300
    rng = np.random.default_rng(1)
    dias = pd.date_range('1991-01-01', '2020-12-31', freq='D')
    cids = pd.DataFrame({'city': ['Balsas_MA', 'Barreiras_BA', 'Longe_TO'], 'lat': [-7.53, -12.15, -9.0],
                         'lon': [-46.04, -45.00, -40.0]})
    meta = pd.DataFrame({'codigo': ['A001', 'A002', 'A003'], 'lat': [-7.50, -12.10, -20.0], 'lon': [-46.00, -45.05, -50.0]})
    os.makedirs(os.path.join(GRANDES, 'estacoes'))
    os.makedirs(os.path.join(GRANDES, 'sab'))
    verdade, est_rows = {}, []
    doy = dias.dayofyear.to_numpy()
    for k, cod in enumerate(['A001', 'A002']):
        ruido = np.zeros(len(dias))
        e = rng.normal(0, 0.6, len(dias))
        for i in range(1, len(dias)):
            ruido[i] = 0.7 * ruido[i - 1] + e[i]
        v = 4.5 + k * 0.5 + 0.8 * np.sin(2 * np.pi * doy / 365) + ruido
        verdade[cod] = pd.Series(np.clip(v, 0.6, None), index=dias)
        x = pd.DataFrame({'codigo': cod, 'data': dias, 'tmax': 32.0, 'tmin': 20.0, 'ur': 60.0, 'vpd': 1.5,
                          'rs': 20 + ruido, 'u2': 2.0, 'eto': verdade[cod].to_numpy(), 'chuva': 0.0})
        x.loc[x.data.dt.year < 2000, 'eto'] = np.nan
        est_rows.append(x)
    est = pd.concat(est_rows, ignore_index=True)
    est['tmax'] = est['tmax'] + rng.normal(0, 1.5, len(est))           # evita "≥ 10 dias iguais" do qc
    est['tmin'] = est['tmin'] + rng.normal(0, 1.5, len(est))
    est['ur'] = est['ur'] + rng.normal(0, 5, len(est))
    est['u2'] = est['u2'] + rng.uniform(0, 0.5, len(est))
    est['vpd'] = est['vpd'] + rng.uniform(0, 0.5, len(est))
    e2 = est[est.data.dt.year >= 2000]
    for a, g in e2.groupby(e2.data.dt.year):
        g.to_csv(os.path.join(GRANDES, 'estacoes', f'{a}.csv.gz'), index=False)
    # SAB = verdade + 0,10 mm/dia (npz no formato do d15_extrair)
    for a in range(2000, 2021):
        dd = dias[dias.year == a]
        nomes = [f'eto_{d:%Y%m%d}' for d in dd] + [f'rs_{d:%Y%m%d}' for d in dd]
        val = np.stack([np.r_[verdade[c][dd].to_numpy() + 0.10, est[(est.codigo == c) & est.data.isin(dd)].rs.to_numpy() + 1.0]
                        for c in ('A001', 'A002')]).astype(np.float32)
        np.savez_compressed(os.path.join(GRANDES, 'sab', f'{a}_00.npz'), ponto=np.array(['A001', 'A002']),
                            banda=np.array(nomes), val=val)
    # ZIP: externo com um ZIP interno (nível 2) e uma entrada maliciosa
    zpasta = os.path.join(raiz, 'zipsrc')
    os.makedirs(zpasta)
    interno = io.BytesIO()
    with zipfile.ZipFile(interno, 'w') as zi:
        RZ = 'EVAonline_validation_v1.0.1/'                            # pasta raiz do ZIP (não conta como fonte)
        zi.writestr(RZ + 'data/cities.csv', cids.to_csv(index=False))
        for k, (c, cod) in enumerate([('Balsas_MA', 'A001'), ('Barreiras_BA', 'A002'), ('Longe_TO', None)]):
            v = verdade[cod] if cod else pd.Series(4.0, index=dias)
            comp = pd.DataFrame({'date': dias.strftime('%Y-%m-%d'), 'eto_xavier': v.to_numpy() + 0.10,
                                 'eto_evaonline': v.to_numpy() * 1.02,
                                 'eto_nasa_power': np.r_[np.nan, v.to_numpy()[:-1]] + 0.5,        # atrasada 1 dia: lag +1
                                 'eto_open_meteo': v.to_numpy() * 1.10, 'eto_evaonline_pbias': 9.0, 'eto_nasa_weight': 0.5,
                                 'notas': 'x'})
            zi.writestr(RZ + f'data/4_comparison/{c}_comparison.csv', comp.to_csv(index=False))
            zi.writestr(RZ + f'data/raw/{c}.csv', pd.DataFrame({'date': dias.strftime('%Y-%m-%d'), 'eto': 4.0}).to_csv(index=False))
            zi.writestr(RZ + f'data/stations/{c}.csv', pd.DataFrame({'date': dias.strftime('%Y-%m-%d'), 'eto': v.to_numpy()}).to_csv(index=False))
            raw = pd.DataFrame({'date': dias.strftime('%Y-%m-%d'), 'T2M_MAX': 31.0, 'RH2M': 60.0, 'RH2M_MAX': 90.0,
                                'ALLSKY_SFC_SW_DWN': (verdade[cod].reindex(dias).to_numpy() * 0 + 5.5) if cod else 5.5})
            zi.writestr(RZ + f'data/nasa_power_raw/{c}.csv', raw.to_csv(index=False))
    with zipfile.ZipFile(os.path.join(zpasta, 'eva.zip'), 'w') as zo:
        zo.writestr('EVAonline/inner.zip', interno.getvalue())
        zo.writestr('../fora.txt', 'não deveria sair')
        zo.writestr('README.md', 'teste')
    os.environ['D39EVA_SINTETICO'] = '1'
    rodar(os.path.join(zpasta, 'eva.zip'), meta=meta)
    md = open(os.path.join(SAIDA, 'EVAONLINE.md'), encoding='utf-8').read()
    inv = open(os.path.join(SAIDA, 'INVENTARIO.md'), encoding='utf-8').read()
    m = pd.read_csv(os.path.join(SAIDA, 'medidas.csv'))
    c = m[(m.amostra == 'principal') & (m.escopo == 'Conjunto') & (m.variavel == 'eto')].set_index('fonte')
    ok = []
    ok.append(('caminho malicioso ignorado', 'fora da pasta' in inv and not os.path.exists(os.path.join(raiz, 'fora.txt'))))
    ok.append(('ZIP interno aberto e 3 cidades lidas', 'Balsas_MA' in inv and 'Longe_TO' in inv))
    ok.append(('Longe_TO fora (> 30 km)', 'Longe_TO (' in md))
    ok.append(('SAB PBIAS +0,10 mm/dia', abs(c.loc['SAB', 'pbias_mm'] - 0.10) < 1e-3 and abs(c.loc['SAB', 'mae'] - 0.10) < 1e-3))
    pb_eva = 100 * 0.02
    ok.append(('EVAonline PBIAS +2,0%', abs(c.loc['EVAonline', 'pbias_pct'] - pb_eva) < 0.05))
    ok.append(('Open-Meteo PBIAS +10,0%', abs(c.loc['Open-Meteo', 'pbias_pct'] - 10.0) < 0.05))
    ok.append(('NASA POWER: deslocamento +1 e PBIAS +0,50 mm/dia', 'NASA POWER: +1' in md and abs(c.loc['NASA POWER', 'pbias_mm'] - 0.5) < 1e-3))
    ok.append(('Xavier do ZIP fora da comparação, só conferência', 'Xavier (no ZIP)' not in set(c.index) and 'do Xavier no ZIP × a do SAB' in md))
    ok.append(('IC contém o valor (SAB MAE)', c.loc['SAB', 'mae_ic_inf'] <= 0.1 + 1e-6 <= c.loc['SAB', 'mae_ic_sup'] + 2e-6))
    ok.append(('diferença EVAonline − SAB no MAE', np.isfinite(c.loc['EVAonline', 'dif_mae'])))
    mp = pd.read_csv(os.path.join(SAIDA, 'mapeamento.csv'))
    ok.append(('pasta raiz não vira fonte; estações do ZIP = INMET (no ZIP), fora da comparação',
               set(mp[mp.arquivo.str.contains('stations')].fonte) == {'INMET (no ZIP)'} and 'INMET (no ZIP)' not in set(c.index)))
    ok.append(('colunas excluídas (pbias, máxima da umidade)', not mp.coluna.isin(['eto_evaonline_pbias', 'RH2M_MAX']).any()
               and (mp[(mp.fonte == 'NASA POWER') & (mp['var'] == 'ur')].coluna == 'RH2M').all()))
    na = pd.read_csv(os.path.join(SAIDA, 'nao_atribuidas.csv'))
    ok.append(('pasta comum não vira fonte (data/raw/eto sai não atribuída)',
               not mp.arquivo.str.contains('/raw/').any() and na.arquivo.str.contains('/raw/').any()))
    ok.append(('excluídas registradas (pbias, weight, RH2M_MAX)', {'eto_evaonline_pbias', 'eto_nasa_weight', 'RH2M_MAX'} <= set(na.coluna)))
    ok.append(('colunas.csv completo', 'RH2M_MAX' in set(pd.read_csv(os.path.join(SAIDA, 'colunas.csv')).coluna)))
    ok.append(('radiação em kWh convertida (× 3,6)', 'kWh/m²/dia × 3,6' in inv))
    ok.append(('radiação de entrada comparada', 'radiação solar (MJ/m²/dia)' in md))
    # md5 errado para (sem modo sintético)
    os.environ['D39EVA_SINTETICO'] = '0'
    try:
        rodar(os.path.join(zpasta, 'eva.zip'), meta=meta)
        ok.append(('md5 errado para', False))
    except SystemExit as e:
        ok.append(('md5 errado para', 'md5 diferente' in str(e)))
    os.environ['D39EVA_SINTETICO'] = '1'
    # C15: ZIP sem coordenadas
    with zipfile.ZipFile(os.path.join(zpasta, 'vazio.zip'), 'w') as zo:
        zo.writestr('a.csv', 'x,y\n1,2\n')
    rodar(os.path.join(zpasta, 'vazio.zip'), meta=meta)
    ok.append(('sem coordenadas: comparação não feita (C15), nos dois arquivos',
               'COMPARAÇÃO NÃO FEITA' in open(os.path.join(SAIDA, 'EVAONLINE.md'), encoding='utf-8').read()
               and 'COMPARAÇÃO NÃO FEITA' in open(os.path.join(SAIDA, 'INVENTARIO.md'), encoding='utf-8').read()))
    for nome, b in ok:
        print(f"   {'✅' if b else '❌'} {nome}", flush=True)
    print(c[['n', 'pbias_mm', 'pbias_pct', 'mae', 'kge']].round(3).to_string(), flush=True)
    shutil.rmtree(raiz, ignore_errors=True)
    if not all(b for _, b in ok):
        raise SystemExit('❌ teste sintético falhou')
    print('✅ teste sintético ok', flush=True)


if __name__ == '__main__':
    if os.environ.get('D39EVA_SINTETICO') == '1':
        sintetico()
    else:
        sys.exit(rodar())
