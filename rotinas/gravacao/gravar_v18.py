# GRAVAÇÃO DA V1.8 NO SAB_V1 (dias provisórios ERA5 de 2026), a partir do SAB_SIM/V18S. PREPARADO em 04/12/2026 ~02h
# (Brasília) a pedido do responsável ("deixe pronto, sem executar"); SÓ GRAVA com o "pode gravar" dele.
# Plano: registro/PLANO_GRAVACAO_V18.md. Passos (cada um retomável; estado em rotinas/gravacao/estado_gravar_v18.json):
#   ensaio   (padrão; SÓ LÊ): lista o que seria feito e confere que cada dia do SAB_V1 ainda é o congelado na E0.
#   backup   copia TODAS as imagens de 2026 do SAB_V1 para SAB_BACKUP_2026_V17 (cópia no servidor, ee.data.copyAsset).
#   conferir_backup  mesma contagem, mesmas propriedades e bandas, e os mesmos valores em pontos sorteados.
#   trocar   para cada dia do plano: copia SAB_SIM/V18S/<dia> por cima de SAB_V1/SAB_2026_MM_DD e marca
#            versao_algoritmo = 'V1.8' (tira as marcas da simulação). Só com: backup conferido, GRAVAR_V18 = 'pode gravar'
#            e o motor diário aceitando a V1.8 (senão o motor V1.7 refaz os dias na noite seguinte: status_dia do
#            05b, "provisórios acompanham sempre a versão atual").
#   voltar   copia de volta, da cópia de segurança, os dias trocados (desfaz a troca).
# Depois de 'trocar' ok, o encadeamento dispara conferencia_v18_gravada (SAB_V1 = V18S nos dias trocados) e a K16.
#     python rotinas/gravacao/gravar_v18.py [ensaio|backup|conferir_backup|trocar|voltar]   (GRAVAR_SINTETICO=1: testes)
import json
import os
import random
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, RAIZ)
PROJETO = 'clima-492922'
SAB = f'projects/{PROJETO}/assets/SAB_V1'
# [08/12, D35 emenda 9] o mesmo caminho serve à V1.9 (GRAVAR_VERSAO=V1.9): troca os dias V1.8 de 2026 pela SAB_SIM/V19S,
# com cópia de segurança própria (SAB_BACKUP_2026_V18), estado, registro e autorização próprios. Sem a variável: V1.8.
VERSAO = os.environ.get('GRAVAR_VERSAO', 'V1.8').strip()
CONF = {'V1.8': {'sim': 'V18S', 'backup': 'SAB_BACKUP_2026_V17', 'antes': 'V1.7', 'ref': 'E0', 'suf': 'v18'},
        'V1.9': {'sim': 'V19S', 'backup': 'SAB_BACKUP_2026_V18', 'antes': 'V1.8', 'ref': 'V18S', 'suf': 'v19'}}[VERSAO]
SIM_NOME = os.environ.get('GRAVAR_SIM') or CONF['sim']   # [08/12, emenda 10] V1.9 tratada: GRAVAR_SIM=V19T
V18S = f'projects/{PROJETO}/assets/SAB_SIM/{SIM_NOME}'          # (nome antigo: a coleção simulada que vai ao SAB_V1)
REF_ATUAL = f'projects/{PROJETO}/assets/SAB_SIM/{CONF["ref"]}'  # o que o SAB_V1 tem hoje nesses dias (ensaio)
BACKUP = f'projects/{PROJETO}/assets/{CONF["backup"]}'
DIAS_JSON = os.path.join(RAIZ, 'pesquisa', 'resultados_cascata', 'dias.json')
ESTADO = os.path.join(AQUI, f'estado_gravar_{CONF["suf"]}.json')
REGISTRO = os.path.join(AQUI, f'GRAVAR_{CONF["suf"].upper()}.md')
AUTORIZACAO = os.path.join(AQUI, f'AUTORIZACAO_GRAVAR_{CONF["suf"].upper()}.txt')   # 1ª linha "pode gravar"; depois quem, quando e onde
BRT = timezone(timedelta(hours=-3))
ALG_ANTES, ALG_NOVO = CONF['antes'], VERSAO
MARCAS_SIM = ('etapa', 'etapa_nome', 'simulacao', 'ids', 'ensaio', 'exp_pr')
FRASE = 'pode gravar'
MOTOR_REPO = 'adaojunior0909-85/sab-motor'
ID_OK = re.compile(r'^SAB_2026_\d{2}_\d{2}$')


def agora():
    return datetime.now(BRT).strftime('%d/%m/%Y %H:%M')


def ler_estado():
    return json.load(open(ESTADO)) if os.path.exists(ESTADO) else {}


def gravar_estado(st):
    json.dump(st, open(ESTADO, 'w'), indent=1, ensure_ascii=False)


def anotar(txt):
    novo = not os.path.exists(REGISTRO)
    with open(REGISTRO, 'a', encoding='utf-8') as f:
        if novo:
            f.write(f'# Gravação da {ALG_NOVO} no SAB_V1: registro automático de cada passo\n\n')
        f.write(f'- {agora()} (Brasília): {txt}\n')
    print(txt, flush=True)


def autorizado():
    """O "pode gravar" do responsável: variável GRAVAR_V18 ou o arquivo AUTORIZACAO_GRAVAR_V18.txt (commitado, com quem
    autorizou, quando e a mensagem; fica no histórico do Git para a auditoria)."""
    if os.environ.get('GRAVAR_V18', '').strip().lower() == FRASE:
        return True
    if os.path.exists(AUTORIZACAO):
        return open(AUTORIZACAO, encoding='utf-8').readline().strip().lower() == FRASE
    return False


def destino_sab(nome):
    """Única porta de escrita no SAB_V1: só dias de 2026 (o histórico 1961–2025 nunca)."""
    if not ID_OK.match(nome):
        raise RuntimeError(f'destino recusado: {nome} não é um dia de 2026')
    return f'{SAB}/{nome}'


# ---------------------------------------------------------------- leitura
def listar(ee, pasta):
    out, tok = {}, None
    while True:
        r = ee.data.listAssets({'parent': pasta, 'pageSize': 1000, **({'pageToken': tok} if tok else {})})
        for a in r.get('assets', []):
            out[a['name'].split('/')[-1]] = a
        tok = r.get('nextPageToken')
        if not tok:
            return out


def props(ee, asset_id):
    return ee.data.getAsset(asset_id).get('properties', {}) or {}


def inventario_2026(ee):
    """{nome: {'versao', 'alg'}} dos dias de 2026 em diante no SAB_V1."""
    col = ee.ImageCollection(SAB).filterDate('2026-01-01', '2028-01-01')
    ids, ver, alg = ee.List([col.aggregate_array('system:index'), col.aggregate_array('versao'),
                             col.aggregate_array('versao_algoritmo')]).getInfo()
    return {i: {'versao': v, 'alg': a} for i, v, a in zip(ids, ver, alg)}


# [12/12, "pode corrigir a trava"; auditoria total, achado A1] a V1.9 gravada vem só das imagens da V19R refeitas com os
# ids aprovados (sim.IDS_OK_ETAPA) e só depois das conferências dela mais novas que o último v19r_asset.
PROVAS_SIM = {'V19R': ('v19r_asset', ('v19r_conferir', 'v19r_tecnica', 'v19d_prova'))}
FALTA, IDS_RUINS = 'falta no SAB_SIM/', 'ids diferentes de '


def ids_exigidos():
    """ids que cada imagem da SAB_SIM/<SIM_NOME> tem de ter (None: coleção sem ids próprios, como a V18S)."""
    sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'cascata'))
    import sim as S
    return S.IDS_OK_ETAPA.get(SIM_NOME)


def com_ids_ok(ee):
    """Nomes das imagens da SAB_SIM/<SIM_NOME> com os ids exigidos."""
    sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'cascata'))
    import sim as S
    return S.validos(ee, V18S)


def problemas_sim(pular):
    """Dias provisórios ERA5 que faltam na SAB_SIM ou estão com ids errados: com ids exigidos, param a troca toda."""
    return [(o, m) for o, m in pular if m.startswith(FALTA) or m.startswith(IDS_RUINS)] if ids_exigidos() else []


def entrada_fila(x):
    """Entrada mais nova da tarefa x entre os arquivos de estado das cadeias da fila (a mesma regra da fila)."""
    sys.path.insert(0, os.path.join(RAIZ, 'rotinas', 'conferencia'))
    import fila as F
    return F.entrada_dep(x, F.ler()), F._quando


def provas_ok():
    """(ok, motivo): as conferências da SAB_SIM ficaram ok DEPOIS da última rodada ok do asset (prova velha não vale)."""
    if SIM_NOME not in PROVAS_SIM:
        return True, 'sem provas exigidas'
    ref_id, provas = PROVAS_SIM[SIM_NOME]
    ref, quando = entrada_fila(ref_id)
    if not ref or ref.get('situacao') != 'ok' or not (ref.get('fim') or ref.get('inicio')):
        return False, f"{ref_id} não está ok ({(ref or {}).get('situacao') or 'sem registro'}) ou sem horário"
    ruins = []
    for x in provas:
        e, _ = entrada_fila(x)
        ini = {k: v for k, v in (e or {}).items() if k != 'fim'} if (e or {}).get('inicio') else (e or {})
        if not e or e.get('situacao') != 'ok' or not ini.get('inicio', ini.get('fim')) or quando(ini) <= quando(ref):
            ruins.append(f"{x} ({(e or {}).get('situacao') or 'sem registro'} {(e or {}).get('fim') or ''})".replace(' )', ')'))
    if ruins:
        return False, f"não ok ou mais velhas que o {ref_id} de {ref.get('fim')}: " + ', '.join(ruins)
    return True, f"{', '.join(provas)} ok depois do {ref_id} de {ref.get('fim')}"


def commit_atual():
    r = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=RAIZ, capture_output=True, text=True)
    return r.stdout.strip() or '?'


def plano(ee):
    dias = json.load(open(DIAS_JSON))
    inv = inventario_2026(ee)
    v18 = set(listar(ee, V18S))
    exige = ids_exigidos()
    bons = com_ids_ok(ee) if exige else v18
    trocar, pular = [], []
    for x in dias:
        if x['versao'] != 'provisoria_era5':
            pular.append((x['origem'], 'previsão GFS no congelamento: o motor refaz'))
            continue
        if x['id'] not in v18:
            pular.append((x['origem'], f'{FALTA}{SIM_NOME}'))
            continue
        if x['id'] not in bons:
            pular.append((x['origem'], f"{IDS_RUINS}'{exige}' no SAB_SIM/{SIM_NOME}"))
            continue
        agora_v1 = inv.get(x['origem'])
        if agora_v1 is None:
            pular.append((x['origem'], 'não existe mais no SAB_V1'))
        elif agora_v1['versao'] != 'provisoria_era5' or agora_v1['alg'] != ALG_ANTES:
            pular.append((x['origem'], f"mudou desde o congelamento: {agora_v1['versao']} {agora_v1['alg']}"))
        else:
            trocar.append({'origem': x['origem'], 'id': x['id']})
    return trocar, pular, inv


def igual_e0(ee, dias, n_pts=50):
    """O dia do SAB_V1 continua igual ao congelado (SAB_SIM/E0)? Maior diferença absoluta em pontos sorteados."""
    regiao = ee.Geometry.Rectangle([-74, -34, -34, 6])
    out = {}
    for x in dias:
        a = ee.Image(f'{SAB}/{x["origem"]}')
        b = ee.Image(f'{REF_ATUAL}/{x["id"]}')
        bandas = b.bandNames()
        dif = a.select(bandas).subtract(b.select(bandas)).abs()
        pts = dif.sample(region=regiao, scale=11132, numPixels=n_pts, seed=7, geometries=False)
        mx = pts.reduceColumns(ee.Reducer.max().repeat(bandas.size()), bandas).get('max').getInfo()
        vals = [m for m in mx if m is not None]
        out[x['origem']] = max(vals) if vals else None
    return out


# ---------------------------------------------------------------- passos
def ensaio(ee):
    trocar, pular, inv = plano(ee)
    random.seed(20261204)
    amostra = random.sample(trocar, min(10, len(trocar)))
    e0 = igual_e0(ee, amostra)
    st = ler_estado()
    st['ensaio'] = {'quando': agora(), 'trocar': len(trocar), 'pular': len(pular), 'dias_2026_no_sab': len(inv),
                    'amostra_igual_e0': {k: v for k, v in e0.items()}}
    gravar_estado(st)
    motivos = {}
    for _, m in pular:
        motivos[m] = motivos.get(m, 0) + 1
    ruins = {k: v for k, v in e0.items() if v is None or v > 1e-4}
    prob = problemas_sim(pular)
    pv_ok, pv = provas_ok()
    trava = ''
    if ids_exigidos():
        trava = (f" Trava da {SIM_NOME} (ids '{ids_exigidos()}'): " +
                 (f"{len(prob)} dias faltam ou têm ids errados ({', '.join(o for o, _ in prob[:5])}); a troca para." if prob
                  else 'todos os dias com os ids certos.') + f" Provas: {'ok' if pv_ok else 'NÃO'} ({pv}).")
    anotar(f'ENSAIO (só leitura): {len(inv)} dias de 2026 no SAB_V1; {len(trocar)} dias seriam trocados pela {ALG_NOVO} '
           f'({trocar[0]["origem"] if trocar else "-"} a {trocar[-1]["origem"] if trocar else "-"}); '
           f'{len(pular)} ficam como estão (' + '; '.join(f'{m}: {n}' for m, n in motivos.items()) + '). '
           f'Amostra de {len(e0)} dias igual à {CONF["ref"]} congelada: {"sim" if not ruins else "NÃO em " + ", ".join(ruins)}. '
           f'Motor aceita a {ALG_NOVO}: {"sim" if motor_aceita_v18()[0] else "não (" + motor_aceita_v18()[1] + ")"}.' + trava)
    return 0 if not ruins and not prob and pv_ok else 1


def backup(ee):
    if not autorizado():
        raise SystemExit('Parado: o backup grava no Earth Engine; falta o "pode gravar" (AUTORIZACAO_GRAVAR_V18.txt).')
    inv = inventario_2026(ee)
    try:
        ee.data.getAsset(BACKUP)
    except Exception:  # noqa: BLE001
        ee.data.createAsset({'type': 'IMAGE_COLLECTION'}, BACKUP)
    feitos = set(listar(ee, BACKUP))
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    n = 0
    for nome in sorted(inv):
        if nome in feitos:
            continue
        if time.time() > limite:
            anotar(f'BACKUP parcial: {len(feitos) + n} de {len(inv)}; a próxima rodada continua.')
            raise SystemExit(3)
        ee.data.copyAsset(f'{SAB}/{nome}', f'{BACKUP}/{nome}')
        n += 1
    st = ler_estado()
    st['backup'] = {'quando': agora(), 'imagens': len(inv), 'copiadas_agora': n}
    st.pop('backup_ok', None)
    gravar_estado(st)
    anotar(f'BACKUP: {len(inv)} imagens de 2026 do SAB_V1 em {BACKUP} ({n} copiadas nesta rodada).')
    return 0


def conferir_backup(ee):
    inv = inventario_2026(ee)
    bk = listar(ee, BACKUP)
    faltam = sorted(set(inv) - set(bk))
    difs = []
    for nome in sorted(inv):
        if nome in faltam:
            continue
        pa, pb = props(ee, f'{SAB}/{nome}'), props(ee, f'{BACKUP}/{nome}')
        if pa != pb:
            difs.append(f'{nome}: propriedades')
    random.seed(20261204)
    regiao = ee.Geometry.Rectangle([-74, -34, -34, 6])
    for nome in random.sample(sorted(set(inv) - set(faltam)), min(20, len(inv) - len(faltam))):
        a, b = ee.Image(f'{SAB}/{nome}'), ee.Image(f'{BACKUP}/{nome}')
        if a.bandNames().getInfo() != b.bandNames().getInfo():
            difs.append(f'{nome}: bandas')
            continue
        bandas = a.bandNames()
        pts = a.subtract(b).abs().sample(region=regiao, scale=11132, numPixels=100, seed=3, geometries=False)
        mx = [m for m in pts.reduceColumns(ee.Reducer.max().repeat(bandas.size()), bandas).get('max').getInfo() if m is not None]
        if mx and max(mx) > 0:
            difs.append(f'{nome}: valores (até {max(mx)})')
    ok = not faltam and not difs
    st = ler_estado()
    st['backup_ok'] = ok
    st['conferencia_backup'] = {'quando': agora(), 'faltam': faltam[:20], 'diferencas': difs[:20]}
    gravar_estado(st)
    anotar(f'CONFERÊNCIA DO BACKUP: {"OK" if ok else "FALHOU"} ({len(inv)} imagens; faltam {len(faltam)}; '
           f'diferenças {len(difs)}).')
    return 0 if ok else 1


def motor_aceita_v18():
    """O motor diário que grava (rodar_motor.py do sab-motor, ARQUIVOS['gravar']) aceita dias 'V1.8'?"""
    if os.environ.get('MOTOR_TESTE'):
        return os.environ['MOTOR_TESTE'] == 'sim', 'teste'
    try:
        def ler(caminho):
            r = subprocess.run(['gh', 'api', f'repos/{MOTOR_REPO}/contents/{caminho}', '-H',
                                'Accept: application/vnd.github.raw'], capture_output=True, text=True, timeout=60)
            if r.returncode != 0:
                raise RuntimeError(r.stderr.strip()[:200])
            return r.stdout
        lanc = ler('rodar_motor.py')
        m = re.search(r"'gravar'\s*:\s*'([^']+)'", lanc)
        if not m:
            return False, 'não achei o arquivo de gravação no rodar_motor.py'
        motor = ler(m.group(1))
        va = re.search(r"^VERSAO_ALGORITMO\s*=\s*'([^']+)'", motor, re.M)
        aceitos = re.search(r"^ALGORITMOS_PROVISORIOS_ACEITOS\s*=\s*\(([^)]*)\)", motor, re.M)
        if va and va.group(1) == ALG_NOVO:
            return True, f'{m.group(1)} grava a {ALG_NOVO}'
        if aceitos and f"'{ALG_NOVO}'" in aceitos.group(1):
            return True, f'{m.group(1)} mantém os dias {ALG_NOVO} (ALGORITMOS_PROVISORIOS_ACEITOS)'
        return False, f'{m.group(1)} grava {va.group(1) if va else "?"} e refaria os dias {ALG_NOVO}'
    except Exception as x:  # noqa: BLE001
        return False, f'não consegui ler o motor ({str(x)[:120]})'


def trocar(ee):
    st = ler_estado()
    if not autorizado():
        raise SystemExit('Parado: falta o "pode gravar" do responsável (AUTORIZACAO_GRAVAR_V18.txt).')
    if not st.get('backup_ok'):
        raise SystemExit('Parado: a cópia de segurança não foi conferida (rode backup e conferir_backup).')
    ok, motivo = motor_aceita_v18()
    if not ok:
        raise SystemExit(f'Parado: o motor diário ainda não aceita a {ALG_NOVO} ({motivo}).')
    pv_ok, pv = provas_ok()
    if not pv_ok:
        raise SystemExit(f'Parado: as conferências da SAB_SIM/{SIM_NOME} não valem para o asset atual ({pv}).')
    trocar_, pular, _ = plano(ee)
    prob = problemas_sim(pular)
    if prob:
        raise SystemExit(f'Parado antes de copiar: {len(prob)} dias da SAB_SIM/{SIM_NOME} faltam ou têm ids errados '
                         f"({'; '.join(f'{o}: {m}' for o, m in prob[:5])}).")
    marca = f"ids '{ids_exigidos()}', código {commit_atual()}" if ids_exigidos() else f'código {commit_atual()}'
    feitos = set(st.get('trocados', []))
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    for x in trocar_:
        if x['origem'] in feitos:
            continue
        if time.time() > limite:
            gravar_estado(st)
            anotar(f'TROCA parcial: {len(feitos)} dias; a próxima rodada continua.')
            raise SystemExit(3)
        p_atual = props(ee, destino_sab(x['origem']))
        if p_atual.get('versao_algoritmo') != ALG_ANTES or p_atual.get('versao') != 'provisoria_era5':
            continue                                   # mudou desde o plano: não mexe
        ee.data.copyAsset(f'{V18S}/{x["id"]}', destino_sab(x['origem']), True)
        novos = {'versao_algoritmo': ALG_NOVO, 'gravado_por': f'gravar_{CONF["suf"]}',
                 f'origem_{CONF["suf"]}': f'SAB_SIM/{SIM_NOME}/{x["id"]}'}
        mascara = [f'properties.{k}' for k in list(novos) + list(MARCAS_SIM)]
        ee.data.updateAsset(destino_sab(x['origem']), {'properties': novos}, mascara)
        feitos.add(x['origem'])
        st['trocados'] = sorted(feitos)
        if len(feitos) % 20 == 0:
            gravar_estado(st)
    st['trocados'] = sorted(feitos)
    st['troca'] = {'quando': agora(), 'dias': len(feitos), 'pulados': len(pular), 'marca': marca, 'provas': pv}
    gravar_estado(st)
    anotar(f'TROCA: {len(feitos)} dias de 2026 do SAB_V1 agora na {ALG_NOVO} (de SAB_SIM/{SIM_NOME}; {marca}); '
           f'{len(pular)} ficaram como estavam.')
    return 0


def voltar(ee):
    st = ler_estado()
    if not autorizado():
        raise SystemExit('Parado: voltar também grava no SAB_V1; precisa do "pode gravar".')
    bk = set(listar(ee, BACKUP))
    feitos = [o for o in st.get('trocados', []) if o in bk]
    for o in feitos:
        ee.data.copyAsset(f'{BACKUP}/{o}', destino_sab(o), True)
    st['voltou'] = {'quando': agora(), 'dias': len(feitos)}
    st['trocados'] = []
    gravar_estado(st)
    anotar(f'VOLTAR: {len(feitos)} dias restaurados da cópia de segurança ({ALG_ANTES}).')
    return 0


# ---------------------------------------------------------------- testes sintéticos (sem Earth Engine)
class _FakeData:
    def __init__(self):
        self.a = {}

    def listAssets(self, q):
        p = q['parent'] + '/'
        return {'assets': [{'name': k} for k in sorted(self.a) if k.startswith(p) and '/' not in k[len(p):]]}

    def getAsset(self, i):
        if i not in self.a:
            raise RuntimeError('não existe')
        return {'properties': dict(self.a[i])}

    def createAsset(self, d, i):
        self.a[i] = {}

    def copyAsset(self, s, d, allow=False):
        if d in self.a and not allow:
            raise RuntimeError('já existe')
        self.a[d] = dict(self.a[s])

    def updateAsset(self, i, d, mask):
        for k in mask:
            k = k.split('.', 1)[1]
            if k in d['properties']:
                self.a[i][k] = d['properties'][k]
            else:
                self.a[i].pop(k, None)


def sintetico():
    global inventario_2026, listar, DIAS_JSON, ESTADO, REGISTRO, igual_e0, AUTORIZACAO, com_ids_ok, entrada_fila
    import tempfile
    tmp = tempfile.mkdtemp()
    ESTADO, REGISTRO, AUTORIZACAO = os.path.join(tmp, 'e.json'), os.path.join(tmp, 'r.md'), os.path.join(tmp, 'a.txt')
    fake = type('EE', (), {})()
    fake.data = _FakeData()
    dias = []
    for k in range(1, 6):
        o = f'SAB_2026_01_{k:02d}'
        dias.append({'id': o[-8:], 'origem': o, 'versao': 'provisoria_era5' if k <= 4 else 'provisoria_gfs'})
        fake.data.a[f'{SAB}/{o}'] = {'versao': dias[-1]['versao'], 'versao_algoritmo': ALG_ANTES, 'x': k}
        fake.data.a[f'{V18S}/{o[-8:]}'] = {'versao': dias[-1]['versao'], 'versao_algoritmo': ALG_ANTES, 'etapa': SIM_NOME, 'exp_pr': '{}',
                                          'simulacao': 'D34', 'x': k, 'ids': ids_exigidos() or 'v2'}
    fake.data.a[f'{SAB}/SAB_2026_01_03']['versao_algoritmo'] = 'V1.6'      # mudou desde o congelamento
    DIAS_JSON = os.path.join(tmp, 'dias.json')
    json.dump(dias, open(DIAS_JSON, 'w'))
    inventario_2026 = lambda ee: {k.split('/')[-1]: {'versao': v['versao'], 'alg': v['versao_algoritmo']}  # noqa: E731
                                  for k, v in fake.data.a.items() if k.startswith(SAB + '/')}
    listar = lambda ee, p: {k.split('/')[-1]: {} for k in fake.data.a if k.startswith(p + '/')}  # noqa: E731
    igual_e0 = lambda ee, d, n_pts=50: {x['origem']: 0.0 for x in d}  # noqa: E731
    com_ids_ok = lambda ee: {k.split('/')[-1] for k, v in fake.data.a.items()  # noqa: E731
                             if k.startswith(V18S + '/') and v.get('ids') == ids_exigidos()}
    from datetime import datetime as _dt
    fila_fake = {}
    entrada_fila = lambda x: (fila_fake.get(x), lambda e: _dt.strptime('2026/' + (e.get('fim') or e['inicio']), '%Y/%d/%m %H:%M'))  # noqa: E731
    if SIM_NOME in PROVAS_SIM:
        ref_id, provas = PROVAS_SIM[SIM_NOME]
        fila_fake.update({ref_id: {'situacao': 'ok', 'fim': '11/12 10:00'}},
                         **{x: {'situacao': 'ok', 'fim': '11/12 12:00'} for x in provas})
    tr, pu, _ = plano(fake)
    assert [x['origem'] for x in tr] == ['SAB_2026_01_01', 'SAB_2026_01_02', 'SAB_2026_01_04'], tr
    assert len(pu) == 2
    os.environ.pop('GRAVAR_V18', None)
    try:
        trocar(fake)
        raise AssertionError('trocou sem "pode gravar"')
    except SystemExit as e:
        assert 'pode gravar' in str(e)
    try:
        backup(fake)
        raise AssertionError('backup sem "pode gravar"')
    except SystemExit as e:
        assert 'pode gravar' in str(e)
    os.environ['GRAVAR_V18'] = 'pode gravar'
    try:
        trocar(fake)
        raise AssertionError('trocou sem backup conferido')
    except SystemExit as e:
        assert 'segurança' in str(e)
    backup(fake)
    assert len([k for k in fake.data.a if k.startswith(BACKUP + '/')]) == 5
    st = ler_estado()
    st['backup_ok'] = True
    gravar_estado(st)
    os.environ['MOTOR_TESTE'] = 'nao'
    try:
        trocar(fake)
        raise AssertionError('trocou com o motor na V1.7')
    except SystemExit as e:
        assert 'motor' in str(e)
    os.environ['MOTOR_TESTE'] = 'sim'
    a = fake.data.a
    if ids_exigidos():
        # [12/12, trava] ids errados, dia faltando ou prova velha: para antes de copiar qualquer dia
        sab_antes = {k: dict(v) for k, v in a.items() if k.startswith(SAB + '/')}
        a[f'{V18S}/26_01_02']['ids'] = 'v3'
        assert ensaio(fake) == 1 and len(problemas_sim(plano(fake)[1])) == 1
        for caso in ('ids', 'falta', 'prova', 'comecou_antes', 'asset'):
            if caso == 'falta':
                a[f'{V18S}/26_01_02']['ids'] = ids_exigidos()
                guardado = a.pop(f'{V18S}/26_01_04')
            if caso == 'prova':
                a[f'{V18S}/26_01_04'] = guardado
                fila_fake[provas[0]] = {'situacao': 'ok', 'fim': '11/12 09:00'}
            if caso == 'comecou_antes':
                fila_fake[provas[0]] = {'situacao': 'ok', 'inicio': '11/12 09:50', 'fim': '11/12 12:00'}
            if caso == 'asset':
                fila_fake[provas[0]] = {'situacao': 'ok', 'fim': '11/12 12:00'}
                fila_fake[ref_id] = {'situacao': 'rodando', 'fim': '11/12 13:00'}
            try:
                trocar(fake)
                raise AssertionError(f'trocou com {caso} errado')
            except SystemExit as e:
                assert ('ids errados' if caso in ('ids', 'falta') else 'não valem') in str(e), (caso, str(e))
            assert {k: v for k, v in a.items() if k.startswith(SAB + '/')} == sab_antes, f'mexeu no SAB_V1 ({caso})'
        fila_fake[ref_id] = {'situacao': 'ok', 'fim': '11/12 10:00'}
        assert ensaio(fake) == 0 and provas_ok()[0]
    trocar(fake)
    if ids_exigidos():
        assert f"ids '{ids_exigidos()}'" in ler_estado()['troca']['marca']
    assert a[f'{SAB}/SAB_2026_01_01']['versao_algoritmo'] == ALG_NOVO and 'etapa' not in a[f'{SAB}/SAB_2026_01_01'] and 'exp_pr' not in a[f'{SAB}/SAB_2026_01_01']
    assert a[f'{SAB}/SAB_2026_01_03']['versao_algoritmo'] == 'V1.6', 'dia que mudou não pode ser trocado'
    assert a[f'{SAB}/SAB_2026_01_05']['versao_algoritmo'] == ALG_ANTES, 'previsão não é trocada'
    assert ler_estado()['trocados'] == ['SAB_2026_01_01', 'SAB_2026_01_02', 'SAB_2026_01_04']
    voltar(fake)
    assert a[f'{SAB}/SAB_2026_01_01']['versao_algoritmo'] == ALG_ANTES and 'gravado_por' not in a[f'{SAB}/SAB_2026_01_01']
    try:
        destino_sab('SAB_2025_12_31')
        raise AssertionError('deixou escrever no histórico')
    except RuntimeError:
        pass
    os.environ.pop('MOTOR_TESTE')
    os.environ.pop('GRAVAR_V18')
    print(f'sintético da gravação da {ALG_NOVO} (plano, travas, backup, troca, voltar, histórico protegido): ok', flush=True)


if __name__ == '__main__':
    if os.environ.get('GRAVAR_SINTETICO') == '1':
        sintetico()
        sys.exit(0)
    passo = sys.argv[1] if len(sys.argv) > 1 else 'ensaio'
    import ee
    ee.Initialize(project=PROJETO)
    sys.exit({'ensaio': ensaio, 'backup': backup, 'conferir_backup': conferir_backup, 'trocar': trocar,
              'voltar': voltar}[passo](ee))
