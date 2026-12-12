# V1.8 DIÁRIA (pedido do responsável em 06/12/2026 ~15h50: "seguir com 1"). O motor no ar (sab-motor V1.7b) grava os
# dias novos de 2026 com as contas da V1.7 e MANTÉM os dias V1.8 (ALGORITMOS_PROVISORIOS_ACEITOS). Este script leva
# cada dia provisório ERA5 novo (versao_algoritmo = 'V1.7') para a V1.8, com a MESMA conta da gravação de 04/12
# (pesquisa/cascata/sim.py, corrigir_v18e + transição suave = SAB_SIM/V18S; λ de resultados_cascata/V18E_DECISAO.json)
# e as mesmas travas do rotinas/gravacao/gravar_v18.py. Os dias de previsão GFS ficam na V1.7, como na gravação de 04/12
# (a previsão na V1.8 é trabalho do motor V1.8). Só dias de 2026 (o fator da precipitação e o k3 são de 2026).
#   ensaio  (padrão; SÓ LÊ): lista os dias novos e confere autorização, motor e dias.
#   prova   (grava SÓ no SAB_SIM/V18D_PROVA): refaz por este caminho 2 dias que já estão no SAB_SIM/V18S, a partir da
#           cópia V1.7 (SAB_BACKUP_2026_V17), e mede a maior diferença banda a banda. Tem de dar ~0.
#   rodar   (GRAVA no SAB_V1, só com "pode gravar" em AUTORIZACAO_V18_DIARIO.txt): backup do dia V1.7 →
#           SAB_SIM/V18S/<id> → troca no SAB_V1 (versao_algoritmo 'V1.8') → conferência SAB_V1 = V18S no dia.
# k3 do escoamento (E3): Σ escoamento superficial V1.7 ÷ Σ precipitação do ERA5-Land do mês, até o último dia novo (a
# gravação de 04/12 usou os meses até 23/11; nos meses novos o k3 é o do mês até o dia).
#     python rotinas/gravacao/v18_diario.py [ensaio|prova|rodar]        (V18D_SINTETICO=1: só o teste sintético)
import json
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
for p in (AQUI, RAIZ, os.path.join(RAIZ, 'pesquisa'), os.path.join(RAIZ, 'pesquisa', 'cascata'),
          os.path.join(RAIZ, 'pesquisa', 'escoamento')):
    sys.path.insert(0, p)
import re  # noqa: E402

import gravar_v18 as G  # noqa: E402

ID_DIA = re.compile(r'^SAB_\d{4}_\d{2}_\d{2}$')

# [08/12, D35 emenda 9] com GRAVAR_VERSAO=V1.9 (gravar_v18.VERSAO) os dias novos vão para a V1.9 (SAB_SIM/V19S,
# expoente da precipitação da V1.9); o motor continua gravando 'V1.7' e a cópia dos dias V1.7 continua a mesma.
ALG_MOTOR = 'V1.7'
BACKUP_V17 = f'projects/{G.PROJETO}/assets/SAB_BACKUP_2026_V17'
AUTORIZACAO = os.path.join(AQUI, f'AUTORIZACAO_{G.CONF["suf"].upper()}_DIARIO.txt')
PROVA = f'projects/{G.PROJETO}/assets/SAB_SIM/V18D_PROVA'
# [08/12, D35 emenda 9] a mesma prova para a V1.9 (fator da precipitação f^e por região, sim.EXP_PR_V19)
PROVA19 = f'projects/{G.PROJETO}/assets/SAB_SIM/V19D_PROVA'
V19S = f'projects/{G.PROJETO}/assets/SAB_SIM/V19S'
PROVA19R = f'projects/{G.PROJETO}/assets/SAB_SIM/V19RD_PROVA'   # [11/12] prova da V1.9 diária pela V19R
DIAS_PROVA = ('SAB_2026_11_10', 'SAB_2026_11_20')
# [11/12 ~19h50, "Pode corrigir os dois" do responsável] A auditoria do pacote da V1.9 achou que a diária reaproveitava
# dias velhos: (1) o SAB_SIM/V19R já tem 26_11_24 a 26_12_16 feitos do congelamento (previsão GFS), e a diária pulava a
# exportação de um dia que já existisse lá; (2) o SAB_BACKUP_2026_V17 (04/12) tem esses dias na versão da previsão, e a
# diária nunca refaz uma cópia que já existe, então a conta sairia da previsão. A conferência SAB_V1 = coleção não pega
# isso (compara a cópia com a própria origem). Agora a diária usa coleções próprias, que a cadeia nunca toca:
#   DIARIA   = SAB_SIM/<SIM>D (V19RD): a V1.9 de cada dia novo, com o ids da etapa; dia com outro ids é apagado e refeito;
#   BACKUP_D = SAB_BACKUP_2026_V17D: a cópia do dia V1.7 ERA5 como está HOJE no SAB_V1 (nunca a do congelamento);
# e antes da troca confere que o dia do SAB_V1 ainda é igual à cópia (senão não troca e anota).
DIARIA = f'{G.V18S}D'
BACKUP_D = f'projects/{G.PROJETO}/assets/SAB_BACKUP_2026_V17D'
BANDAS_CONFERIR = ['pr_mm', 'u2', 'rs', 'et_potencial', 'runoff_sup_mm', 'runoff_sub_mm', 'soil_moisture_0_5cm_m3_m3']
TOL = 1e-3


def autorizado():
    try:
        return open(AUTORIZACAO, encoding='utf-8').readline().strip().lower() == G.FRASE
    except OSError:
        return False


def id_curto(origem):
    """'SAB_2026_11_24' → '26_11_24' (o id do dia no SAB_SIM, como o dias.json da cascata)."""
    return origem[-8:]


def escolher(registros):
    """Dias novos a levar para a V1.8: provisórios ERA5, V1.7, de 2026. registros: [(origem, versao, algoritmo)]."""
    out, fora = [], []
    for origem, versao, alg in registros:
        if versao != 'provisoria_era5' or alg != ALG_MOTOR or not ID_DIA.match(origem or ''):
            continue
        (out if G.ID_OK.match(origem) else fora).append(origem)
    return sorted(out), sorted(fora)


def novos(ee):
    col = ee.ImageCollection(G.SAB).filterDate('2026-01-01', '2100-01-01')
    reg = list(zip(col.aggregate_array('system:index').getInfo(), col.aggregate_array('versao').getInfo(),
                   col.aggregate_array('versao_algoritmo').getInfo()))
    return escolher(reg)


def montar_aux(ee, origens, base, expo=None):
    """O mesmo aux da V18S (sim.montar_aux('V18S')), com o k3 tirado da cópia V1.7 ('base') até o último dia novo.
    expo (V1.9): expoente do fator da precipitação por região."""
    import sim as S
    dias = [{'id': id_curto(o), 'origem': o, 'versao': 'provisoria_era5'} for o in origens]
    aux = {}
    for e in ('E1', 'E2', 'E3', 'E5'):
        aux.update(S.montar_aux(ee, e, dias))
    import d11_extrair as d11
    ultimo = max(S.ymd(x) for x in dias)
    meses = sorted({int(S.ymd(x)[4:6]) for x in dias})
    aux['k3'] = {m: S.k3_do_mes(ee, base, m, ultimo) for m in meses}
    aux['f_rsub'] = {m: d11.fator_rsub(m) for m in range(1, 13)}
    dec, cli = S.decisao_v18(), S.clima_img(ee)
    aux['lam'] = {v: S.lam_img(ee, dec[v], cli) for v in ('pr', 'rs', 'u2', 'esc', 'solo')}
    aux['terra'] = S.terra_img(ee)
    aux['f_rs'] = S.suavizar(ee, aux['f_rs'], aux['terra'])
    aux['f_u2'] = S.suavizar(ee, aux['f_u2'], aux['terra'])
    if expo:
        aux['exp_pr'] = dict(expo)
    if G.SIM_NOME == 'V19T':                     # [08/12, emenda 10] os tratamentos aprovados por célula, como a V19T
        aux.update(S.tratamentos_img(ee, cli))
    if G.SIM_NOME == 'V19R':                     # [11/12] V1.9 revista: o U0b (só onde entra), como a SAB_SIM/V19R
        aux['rev'] = S.revisao_img(ee, cli, aux['terra'])
        if any(a['var'] == 'pr' and a['param'][0] == 'garoa' for a in aux['rev']['aceitos']):   # como o sim.py
            aux['garoa_t'], aux['garoa_k'] = aux['rev']['garoa_t'], aux['rev']['garoa_k']
    return aux, dias


def exportar(ee, img, destino, desc):
    import sim as S
    regiao = ee.FeatureCollection('FAO/GAUL/2015/level0').filter(ee.Filter.eq('ADM0_NAME', 'Brazil')).geometry().bounds()
    ee.batch.Export.image.toAsset(image=img, description=desc, assetId=S.destino_ok(destino), region=regiao,
                                  crs='EPSG:4326', crsTransform=S.TRANSFORM, maxPixels=1e13).start()


def esperar(ee, col, ids, limite):
    while True:
        prontos = set(G.listar(ee, col))
        falta = [i for i in ids if i not in prontos]
        if not falta:
            return
        if time.time() > limite:
            G.anotar(f'V1.8 diária: {len(ids) - len(falta)} de {len(ids)} exportações prontas em {col}; a próxima rodada continua.')
            raise SystemExit(3)
        time.sleep(60)


def maior_dif(ee, a, b):
    """Maior |a − b| de cada banda no Brasil (escala de 0,1°)."""
    import sim as S
    regiao = ee.FeatureCollection('FAO/GAUL/2015/level0').filter(ee.Filter.eq('ADM0_NAME', 'Brazil')).geometry()
    d = ee.Image(a).select(BANDAS_CONFERIR).subtract(ee.Image(b).select(BANDAS_CONFERIR)).abs()
    r = d.reduceRegion(reducer=ee.Reducer.max(), geometry=regiao, crs='EPSG:4326', crsTransform=S.TRANSFORM,
                       maxPixels=1e10, tileScale=4).getInfo()
    return {k: (v if v is not None else 0.0) for k, v in r.items()}


def ensaio(ee):
    novos_, fora = novos(ee)
    ok_m, motivo = G.motor_aceita_v18()
    txt = (f'ENSAIO V1.8 diária: {len(novos_)} dia(s) novo(s) V1.7 de 2026 para levar à V1.8'
           + (f' ({novos_[0]} a {novos_[-1]})' if novos_ else '') + f'; {len(fora)} fora de 2026 (não tratados); '
           f'motor: {motivo}; autorização: {"sim" if autorizado() else "NÃO (AUTORIZACAO_V18_DIARIO.txt)"}.')
    if novos_ and G.SIM_NOME == 'V19R':
        def ler(col, f):
            try:
                return {n: f(G.props(ee, f'{col}/{n}')) for n in G.listar(ee, col)}
            except Exception:  # noqa: BLE001  (coleção ainda não existe: nada copiado nem exportado)
                return {}
        bk, dia = ler(BACKUP_D, lambda q: q), ler(DIARIA, lambda q: q.get('ids'))
        import sim as S
        c, a, e, p = plano_diario(novos_, bk, dia, S.ids_ok(G.V18S))
        txt += (f' Plano da diária: {len(c)} cópia(s) novas no SAB_BACKUP_2026_V17D; {len(a)} dia(s) velhos apagados e '
                f'{len(e)} exportação(ões) no SAB_SIM/{G.SIM_NOME}D; {len(p)} parado(s).')
    G.anotar(txt)
    return 0


def prova19(ee):
    """[08/12, D35 emenda 9] A prova da V1.9 diária: os mesmos 2 dias, com o expoente da V1.9, contra o SAB_SIM/V19S.
    [11/12] Com GRAVAR_SIM=V19R: sem o expoente e com o U0b (aux['rev']), contra o SAB_SIM/V19R, numa coleção nova
    (SAB_SIM/V19RD_PROVA), para não reaproveitar os 2 dias antigos da prova da V19S."""
    import sim as S
    if G.SIM_NOME == 'V19R':
        return prova(ee, PROVA19R, G.V18S, None, 'V1.9 (V19R)')
    return prova(ee, PROVA19, V19S, dict(S.EXP_PR_V19), 'V1.9')


def prova(ee, destino=PROVA, referencia=G.V18S, expo=None, versao='V1.8'):
    """Refaz 2 dias conhecidos pelo caminho diário e compara com o SAB_SIM/V18S (só grava no SAB_SIM/V18D_PROVA)."""
    import sim as S
    col = destino
    S.garantir(ee, col, 'IMAGE_COLLECTION')
    base = ee.ImageCollection(BACKUP_V17)
    dias_json = {x['origem']: x for x in json.load(open(G.DIAS_JSON))}
    ultimo_v18s = max(S.ymd(x) for x in dias_json.values() if x['versao'] == 'provisoria_era5')
    aux, dias = montar_aux(ee, list(DIAS_PROVA), base, expo)
    aux['k3'] = {m: S.k3_do_mes(ee, base, m, ultimo_v18s) for m in sorted({int(S.ymd(x)[4:6]) for x in dias})}
    # [11/12 ~19h50] a prova refaz sempre: um dia de prova de rodada anterior (outra V19R) é apagado antes
    for i in set(G.listar(ee, col)) & {x['id'] for x in dias}:
        ee.data.deleteAsset(S.destino_ok(f'{col}/{i}'))
    for x in dias:
        if x['id']:
            img = S.corrigir_v18e(ee, ee.Image(f'{BACKUP_V17}/{x["origem"]}'), x, aux)
            exportar(ee, ee.Image(img).set({'prova': f'{versao} diária'}), f'{col}/{x["id"]}',
                     f'{col.split("/")[-1]}_{x["id"]}_{int(time.time())}')
    esperar(ee, col, [x['id'] for x in dias], time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 120))
    pior, linhas = 0.0, []
    for x in dias:
        d = maior_dif(ee, f'{col}/{x["id"]}', f'{referencia}/{x["id"]}')
        pior = max(pior, max(d.values()))
        linhas.append(f'{x["origem"]}: ' + ', '.join(f'{k} {v:.2e}' for k, v in d.items()))
    ok = pior <= TOL
    G.anotar(f'PROVA {versao} diária: {"OK" if ok else "FALHOU"} (maior diferença {pior:.2e}; tolerância {TOL}). ' + ' | '.join(linhas))
    return 0 if ok else 1


def plano_diario(novos_, bk, dia, tag):
    """Puro (testado). novos_: dias V1.7 ERA5 do SAB_V1 hoje; bk: {origem: propriedades} do BACKUP_D; dia: {id: ids} da
    DIARIA; tag: o ids da etapa. Devolve (copiar para o BACKUP_D, apagar da DIARIA, exportar, parar com motivo)."""
    copiar, apagar, exportar_, parar = [], [], [], []
    for o in novos_:
        p = bk.get(o)
        if p is None:
            copiar.append(o)
        elif p.get('versao') != 'provisoria_era5' or p.get('versao_algoritmo') != ALG_MOTOR:
            parar.append((o, f"a cópia diária não é ERA5 {ALG_MOTOR}: {p.get('versao')} {p.get('versao_algoritmo')}"))
            continue
        i = id_curto(o)
        if i in dia and dia[i] != tag:
            apagar.append(i)
            exportar_.append(o)
        elif i not in dia:
            exportar_.append(o)
    return copiar, apagar, exportar_, parar


def base_k3(ee):
    """Dias V1.7 ERA5 para o k3: os do congelamento (BACKUP_V17 até o último dia ERA5 do dias.json) e os da diária."""
    import sim as S
    ult = max(S.ymd(x) for x in json.load(open(G.DIAS_JSON)) if x['versao'] == 'provisoria_era5')
    fim = ee.Date.fromYMD(int(ult[:4]), int(ult[4:6]), int(ult[6:])).advance(1, 'day')
    return ee.ImageCollection(BACKUP_V17).filterDate('2026-01-01', fim).merge(ee.ImageCollection(BACKUP_D))


def rodar(ee):
    if not autorizado():
        raise SystemExit(f'Parado: falta o "pode gravar" do responsável ({os.path.basename(AUTORIZACAO)}).')
    ok_m, motivo = G.motor_aceita_v18()
    if not ok_m:
        raise SystemExit(f'Parado: o motor não aceita a {G.ALG_NOVO} ({motivo}).')
    novos_, fora = novos(ee)
    if not novos_:
        G.anotar(f'{G.ALG_NOVO} diária: nenhum dia novo {ALG_MOTOR} de 2026 ({len(fora)} fora de 2026).')
        return 0
    import sim as S
    try:                                     # [12/12] a cópia de segurança fica fora do SAB_SIM, como a SAB_BACKUP_2026_V18
        ee.data.getAsset(BACKUP_D)          # da gravação: o S.garantir recusa criar fora do SAB_SIM ("pode" de 12/12 04h06)
    except Exception:  # noqa: BLE001
        ee.data.createAsset({'type': 'IMAGE_COLLECTION'}, BACKUP_D)
    S.garantir(ee, DIARIA, 'IMAGE_COLLECTION')
    tag = S.ids_ok(G.V18S)
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    # 1. cópia do dia V1.7 ERA5 como está hoje (nunca sobrescreve; uma cópia que não é ERA5 V1.7 para o dia)
    bk = {n: G.props(ee, f'{BACKUP_D}/{n}') for n in G.listar(ee, BACKUP_D)}
    dia = {i: G.props(ee, f'{DIARIA}/{i}').get('ids') for i in G.listar(ee, DIARIA)}
    copiar, apagar, _, _ = plano_diario(novos_, bk, dia, tag)
    for o in copiar:
        ee.data.copyAsset(f'{G.SAB}/{o}', f'{BACKUP_D}/{o}')
    bk = {n: G.props(ee, f'{BACKUP_D}/{n}') for n in G.listar(ee, BACKUP_D)}
    for i in apagar:
        ee.data.deleteAsset(S.destino_ok(f'{DIARIA}/{i}'))
    dia = {i: v for i, v in dia.items() if i not in apagar}
    _, _, exp_, parar = plano_diario(novos_, bk, dia, tag)
    for o, m in parar:
        G.anotar(f'{G.ALG_NOVO} diária: {o} não tratado ({m}).')
    validos_ = [o for o in novos_ if o not in {o_ for o_, _ in parar}]
    # 2. a V1.9 do dia na DIARIA, a partir da cópia de hoje
    aux, dias = montar_aux(ee, validos_, base_k3(ee), S.EXP_PR_V19 if G.VERSAO == 'V1.9' and G.SIM_NOME != 'V19R' else None)   # [11/12] a V19R não usa o expoente
    ativos = {t['description'] for t in ee.data.getTaskList() if t.get('state') in ('READY', 'RUNNING')}
    for x in dias:
        desc = f'{G.SIM_NOME}D_{x["id"]}'
        if x['origem'] not in exp_ or desc in ativos:
            continue
        img = ee.Image(S.corrigir_v18e(ee, ee.Image(f'{BACKUP_D}/{x["origem"]}'), x, aux))
        exportar(ee, img.set({'etapa': f'{G.SIM_NOME}D', 'simulacao': 'v18_diario', 'ids': tag,
                              'copia_de': f'SAB_BACKUP_2026_V17D/{x["origem"]}'}), f'{DIARIA}/{x["id"]}', desc)   # 'fonte' do motor fica
    esperar(ee, DIARIA, [x['id'] for x in dias], limite)
    # 3. troca no SAB_V1 (só se o dia ainda for o mesmo V1.7 da cópia) e 4. conferência da cópia
    trocados, pior, mudou = [], 0.0, []
    for x in dias:
        p = G.props(ee, G.destino_sab(x['origem']))
        if p.get('versao_algoritmo') != ALG_MOTOR or p.get('versao') != 'provisoria_era5':
            continue
        if max(maior_dif(ee, G.destino_sab(x['origem']), f'{BACKUP_D}/{x["origem"]}').values()) > TOL:
            mudou.append(x['origem'])                # o motor regravou o dia depois da cópia: não troca
            continue
        ee.data.copyAsset(f'{DIARIA}/{x["id"]}', G.destino_sab(x['origem']), True)
        novos_p = {'versao_algoritmo': G.ALG_NOVO, 'gravado_por': 'v18_diario',
                   f'origem_{G.CONF["suf"]}': f'SAB_SIM/{G.SIM_NOME}D/{x["id"]}'}
        ee.data.updateAsset(G.destino_sab(x['origem']), {'properties': novos_p},
                            [f'properties.{k}' for k in list(novos_p) + list(G.MARCAS_SIM) + ['copia_de']])
        pior = max(pior, max(maior_dif(ee, G.destino_sab(x['origem']), f'{DIARIA}/{x["id"]}').values()))
        trocados.append(x['origem'])
    G.anotar(f'{G.ALG_NOVO} diária: {len(trocados)} dia(s) trocado(s) no SAB_V1 ({", ".join(trocados)}), de SAB_SIM/{G.SIM_NOME}D; '
             f'cópia conferida: {"OK" if pior <= TOL else "FALHOU"} (maior diferença {pior:.2e}); '
             f'{len(mudou)} dia(s) mudaram depois da cópia e não foram trocados ({", ".join(mudou) or "nenhum"}); {len(fora)} fora de 2026.')
    return 0 if pior <= TOL else 1


def sintetico():
    reg = [('SAB_2026_11_24', 'provisoria_era5', 'V1.7'), ('SAB_2026_11_20', 'provisoria_era5', 'V1.8'),
           ('SAB_2026_12_01', 'provisoria_gfs', 'V1.7'), ('SAB_2027_01_02', 'provisoria_era5', 'V1.7'),
           ('SAB_2026_11_25', 'provisoria_era5', 'V1.7'), ('lixo', 'provisoria_era5', 'V1.7'),
           ('SAB_2025_12_31', 'definitiva', 'V1.0')]
    out, fora = escolher(reg)
    assert out == ['SAB_2026_11_24', 'SAB_2026_11_25'] and fora == ['SAB_2027_01_02'], (out, fora)
    assert id_curto('SAB_2026_11_24') == '26_11_24'
    import sim as S
    assert S.ymd(id_curto('SAB_2026_11_24')) == '20261124'
    assert not autorizado() or open(AUTORIZACAO).readline().strip().lower() == 'pode gravar'
    # [11/12] a diária nunca reaproveita o congelamento: cópia de hoje, coleção própria, dia velho refeito
    novos_ = ['SAB_2026_11_24', 'SAB_2026_11_25', 'SAB_2026_11_26', 'SAB_2026_11_27']
    bk = {'SAB_2026_11_25': {'versao': 'provisoria_era5', 'versao_algoritmo': 'V1.7'},
          'SAB_2026_11_26': {'versao': 'provisoria_gfs', 'versao_algoritmo': 'V1.7'},     # cópia da previsão: para
          'SAB_2026_11_27': {'versao': 'provisoria_era5', 'versao_algoritmo': 'V1.7'}}
    dia = {'26_11_25': 'v3_u0b', '26_11_27': 'v4_sem_sul'}
    c, a, e, p = plano_diario(novos_, bk, dia, 'v4_sem_sul')
    assert c == ['SAB_2026_11_24'], c
    assert a == ['26_11_25'] and e == ['SAB_2026_11_24', 'SAB_2026_11_25'], (a, e)   # 27/11 já pronto com o ids certo
    assert [o for o, _ in p] == ['SAB_2026_11_26'], p
    c, a, e, p = plano_diario(['SAB_2026_11_24'], {'SAB_2026_11_24': bk['SAB_2026_11_25']}, {}, 'v4_sem_sul')
    assert (c, a, e, p) == ([], [], ['SAB_2026_11_24'], []), (c, a, e, p)
    assert DIARIA.endswith(f'SAB_SIM/{G.SIM_NOME}D') and DIARIA != G.V18S and BACKUP_D != BACKUP_V17
    # [11/12, revisão do decisor-sab] nenhuma função definida duas vezes (a segunda apagaria a primeira em silêncio)
    import ast
    nomes = [n.name for n in ast.parse(open(os.path.abspath(__file__)).read()).body if isinstance(n, ast.FunctionDef)]
    assert len(nomes) == len(set(nomes)), sorted({n for n in nomes if nomes.count(n) > 1})
    print('✅ teste sintético da V1.8 diária: ok (escolhe só os provisórios ERA5 V1.7 de 2026; nomes dos dias; '
          'coleção e cópia próprias da diária, sem reaproveitar o congelamento)', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('V18D_SINTETICO') == '1':
        sys.exit(0)
    passo = sys.argv[1] if len(sys.argv) > 1 else 'ensaio'
    import sim as S
    ee = S._ee()
    sys.exit({'ensaio': ensaio, 'prova': prova, 'prova19': prova19, 'rodar': rodar}[passo](ee))
