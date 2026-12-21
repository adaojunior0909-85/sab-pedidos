# [21/12/2026] Teste do risco do "nan" (etapa 5 da varredura completa de 21/12/2026,
# sab/varredura_completa_sab_pedidos_2026-12-21.docx: "Riscos com tabela do pandas: status vazio da ANA vira NaN e
# marca 'sem dado'; código OMM vazio vira o texto 'nan' e liga estações; concorrente sem dia em comum faz o decidir
# parar"; qc_d39.py l.389-391 na versão 213de8e, duplicatas_d39.py l.287, limites_d39.py l.457).
# Escrito ANTES da correção (regra 5 do CLAUDE.md: teste sintético antes) e rodado primeiro contra o código sem a
# correção (a rodada que falha fica registrada no relato).
#
# Autorização: "pode" do responsável de 21/12/2026 05:14:50 UTC, item (4), palavras dele: "escrever e rodar a correção
# do risco do "nan" (etapa 5 da varredura)", sem commit, com teste antes e revisão do decisor-sab. O commit deste teste
# e da correção pede "pode" próprio. SEM Earth Engine, sem rede, sem dado real, sem fila.
#
# Regra 5: nenhum critério, margem, número ou ordem muda. O que o teste pede é só que um valor AUSENTE escrito de outro
# jeito (float NaN, como o pandas põe numa coluna com vazios; o texto 'nan', como sai de um .astype(str); o texto
# vazio '', como sai de um CSV lido como texto) seja tratado como o código já trata o None, que é o "ausente" do
# contrato dos testes gravados (teste_qc_d39.py l.23: 'status_ana' None fora da ANA convencional; teste_duplicatas_d39.py
# cadastro CE-1: código OMM e ICAO '' quando a fonte não traz; FI-1: 'passo' None se a ficha não o dá; VM-1: 'altura_m'
# None; teste_limites_d39.py: 'valor' None = falta). Por isso a maior parte dos casos é DIFERENCIAL: a saída com o
# ausente escrito de outro jeito tem de ser IGUAL à saída com None (ou com o valor ausente que o caso gravado já usa),
# campo a campo e na mesma ordem; onde há resultado escrito à mão (ST-1 do teste_qc_d39.py, o par ligado só pelo código
# da 3A, o DEC-1 do teste_limites_d39.py), ele também é conferido.
#
# Casos:
#   NAN-QC-ST   status da ANA (escolha 7, PROTOCOLO_D39 l.482; ⚠ do qc_d39.py: "status vazio não muda"): o ST-1 do
#               teste_qc_d39.py (resultado à mão: AN01 em 03, 05 e 07/04/2005 "sem dado") mais uma estação do INMET a
#               mais de 500 km, sem status; o status vazio do INMET escrito como None (controle), NaN, '', 'nan' e
#               numa tabela do pandas (DataFrame, onde o pandas põe NaN). Esperado: só as 3 marcas do ST-1.
#   NAN-QC-GU   chave 'guardada' (GQ-1, D39 l.644): NaN, '' e 'nan' no lugar do False não guardado → mesma saída que
#               com False (casos G-1 e GQ1-a do teste_qc_d39.py; hoje bool(NaN) é True e a estação vira guardada).
#   NAN-QC-TR   'trocas_de_metadado' (homogeneidade, item 9): NaN e '' no lugar de [] → mesma saída (caso HG-1).
#   NAN-QC-VA   'valor' do diário: '' e 'nan' (texto) → mesma saída que NaN (o código já tira o NaN).
#   NAN-QC-HO   'horas_com_dado' (MH-1): NaN e 'nan' → mesma saída que None.
#   NAN-DUP-OMM código OMM e ICAO (3A, D39 l.414-415: só para achar candidatos; duplicatas_d39.py: "igual e não vazio
#               nas duas"): duas estações a 50,04 km, com o código ausente escrito como '', None, NaN, 'nan', '  ' e
#               lido de CSV pelo pandas; esperado: nenhum par. Controle: o mesmo código '83743' nas duas → um par
#               VERIFICAR_COORDENADA (resultado gravado da 3A).
#   NAN-DUP-PA  'passo' da ficha (TR-1, D39 l.422-423: "sem ficha, o menor intervalo positivo"): NaN → mesma saída que
#               None (radiação solar, duas automáticas a 0,556 km com valores iguais).
#   NAN-LIM-ER  'erro' do decidir (⚠ do limites_d39.py: "só nos pares (estação, data) que os dois têm"; D39 l.186):
#               erro NaN, None ou 'nan' num par é par ausente; com isso o DEC-1 não muda (o RMSE de ±e alternado em 9
#               dias continua e) e o resultado à mão do DEC-1 tem de sair.
#   NAN-LIM-IN  'valor' do interpolar (MN-1: valor None = falta): uma vizinha a mais com valor NaN ou 'nan' → mesma
#               saída e o resultado à mão dos casos INT-MP e INT-ZD-d.
#   NAN-LIM-VE  'altura_do_vento_m' (VC-4: sem a altura do cadastro, a da ficha da rede): NaN e '' no lugar da chave
#               ausente → resultado à mão do VEN-1.
#   NAN-LIM-RG  'dias_com_valor_por_ano' (TS-1): NaN no lugar do dicionário só de precipitação → resultado à mão do
#               RG-RE.
#   NAN-LIM-SD  concorrente sem nenhum dia em comum com a referência no decidir. [21/12/2026, nota datada] Era o
#               PENDENTE-LIM-SD (o protocolo não fixa: IN-2 l.598, HF-1 l.602, IH-1 l.611 e D39 l.186 falam da
#               comparação nos mesmos pontos e dias, não do concorrente sem nenhum); escolha do responsável de
#               21/12/2026 17:03:32 UTC, item (2): "concorrente sem nenhum dia em comum com a referência entra na
#               família de Holm com p = 1 e aviso". Resultado à mão, a partir do DEC-1 com um concorrente Z na
#               temperatura máxima do ar, com as mesmas linhas do A 100 dias depois (nenhum dia em comum): o decidir não
#               para; Z sai com p = 1, p de Holm = 1, diferença e IC vazios (None), veredito 'referência' e um aviso
#               não vazio; a família da temperatura máxima passa a ter 3 (A, B e Z), então o p de Holm de A passa de
#               4 ÷ 2.001 para 3 × 2 ÷ 2.001 = 6 ÷ 2.001 e A continua 'troca'; a umidade relativa (D) e a radiação (E)
#               não mudam (E com p de Holm 2 ÷ 2.001).
#
# Rodar (só com "pode"): cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_nan_d39.py
# Sai com 0 só se todos os casos (fora o PENDENTE) passarem; com 1 se algum falhar. Usa o pandas se estiver instalado;
# sem ele, os casos de tabela do pandas são pulados e ditos no fim (o NaN fica simulado com float('nan')).
import copy
import importlib.util
import io
import math
import os
import sys
import traceback
from datetime import date, timedelta

sys.dont_write_bytecode = True
AQUI = os.path.dirname(os.path.abspath(__file__))
NAN = float('nan')

try:
    import pandas as pd
except ImportError:                                   # sem pandas: só a simulação com float('nan')
    pd = None


def _carrega(nome):
    spec = importlib.util.spec_from_file_location(nome.replace('.py', ''), os.path.join(AQUI, nome))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


qc_mod = _carrega('qc_d39.py')
dup_mod = _carrega('duplicatas_d39.py')
lim_mod = _carrega('limites_d39.py')
tq = _carrega('teste_qc_d39.py')            # REGRAS, ajudas e CASOS gravados (só montam dados)
td = _carrega('teste_duplicatas_d39.py')
tl = _carrega('teste_limites_d39.py')

CASOS, PULADOS = [], []


def caso(ident, fonte, func, pendente=False):
    CASOS.append({'id': ident, 'fonte': fonte, 'func': func, 'pendente': pendente})


def igual(a, b):
    """Igualdade exata, campo a campo e na mesma ordem; NaN só é igual a NaN na mesma posição."""
    if isinstance(a, float) and isinstance(b, float):
        return (math.isnan(a) and math.isnan(b)) or a == b
    if isinstance(a, dict) and isinstance(b, dict):
        return list(a.keys()) == list(b.keys()) and all(igual(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(igual(x, y) for x, y in zip(a, b))
    return type(a) == type(b) and a == b


def tem_nan(x):
    if isinstance(x, float):
        return math.isnan(x)
    if isinstance(x, dict):
        return any(tem_nan(v) for v in x.values())
    if isinstance(x, (list, tuple)):
        return any(tem_nan(v) for v in x)
    return False


def roda(f, *args):
    """(saída, None) ou (None, texto do erro)."""
    try:
        return f(*args), None
    except Exception as e:                            # noqa: BLE001 (o teste registra qualquer erro como falha)
        return None, f'{type(e).__name__}: {e}'


def diferencial(rotulo, f, args_ref, args_var, probs, sem_nan=True):
    ref, e1 = roda(f, *copy.deepcopy(args_ref))
    if e1:
        probs.append(f'{rotulo}: a referência (ausente = None) falhou: {e1}')
        return None
    var, e2 = roda(f, *args_var)
    if e2:
        probs.append(f'{rotulo}: {e2}')
        return None
    if not igual(ref, var):
        probs.append(f'{rotulo}: saída diferente da com o ausente em None')
    elif sem_nan and tem_nan(var):
        probs.append(f'{rotulo}: a saída traz NaN')
    return var


def marcas(saida):
    return sorted((m['estação'], m['variável'], tq.para_data(m['data_inicial']), m['ação'], m['teste'])
                  for m in saida)


def caso_gravado(mod, ident):
    for c in mod.CASOS:
        if c['id'] == ident:
            return copy.deepcopy(c)
    raise KeyError(ident)


# ================================================================================================ qc_d39
P, ANA_C, INMET_C = tq.P, tq.ANA_C, tq.INMET_C
QC_REGRAS = tq.REGRAS


def _base_status():
    st1 = caso_gravado(tq, 'ST-1')
    lat_longe = tq.LAT0 + 5.0                          # 556 km ao norte: fora de todo raio de vizinhas (≤ 150 km)
    inmet = tq.serie('IN01', INMET_C, P, '2005-04-01', [1.2, 0.0, 5.3, 2.2, 0.0, 9.1, 3.3, 0.0, 4.8, 6.6])
    diario = st1['diario'] + inmet
    cadastro = st1['cadastro'] + [tq.estacao('IN01', INMET_C, lat_longe)]
    return diario, cadastro


ESPERADO_ST = sorted((('AN01', P, date(2005, 4, d), tq.SEM_DADO, 'status da ANA') for d in (3, 5, 7)))


def t_qc_status():
    probs = []
    diario, cadastro = _base_status()
    assert all(r['status_ana'] is None for r in diario if r['estação'] == 'IN01')
    for rot, ausente in (('None (controle)', None), ('NaN', NAN), ("''", ''), ("'nan'", 'nan')):
        d = copy.deepcopy(diario)
        for r in d:
            if r['estação'] == 'IN01':
                r['status_ana'] = ausente
        s, e = roda(qc_mod.qc, d, copy.deepcopy(cadastro), QC_REGRAS)
        if e:
            probs.append(f'status {rot}: {e}')
        elif marcas(s) != ESPERADO_ST:
            a_mais = [m for m in marcas(s) if m not in ESPERADO_ST]
            probs.append(f'status {rot}: {len(marcas(s))} marcas; esperado as 3 do ST-1; a mais (até 3): {a_mais[:3]}')
    if pd is None:
        PULADOS.append('NAN-QC-ST, variante da tabela do pandas (pandas não instalado)')
    else:
        df = pd.DataFrame(copy.deepcopy(diario))
        st_in01 = df.loc[df['estação'] == 'IN01', 'status_ana'].tolist()
        if not all(isinstance(x, float) and math.isnan(x) for x in st_in01):
            probs.append(f'pandas: o status do INMET não virou NaN ({st_in01[:2]}); o caso não reproduz o risco')
        s, e = roda(qc_mod.qc, df, pd.DataFrame(copy.deepcopy(cadastro)), QC_REGRAS)
        if e:
            probs.append(f'status pela tabela do pandas: {e}')
        elif marcas(s) != ESPERADO_ST:
            probs.append(f'status pela tabela do pandas: {len(marcas(s))} marcas; esperado as 3 do ST-1')
    return probs


caso('NAN-QC-ST', 'escolha 7, D39 l.482; ST-1 do teste_qc_d39.py', t_qc_status)


def t_qc_guardada():
    probs = []
    for ident in ('G-1', 'GQ1-a'):
        c = caso_gravado(tq, ident)
        args_ref = (c['diario'], c['cadastro'], QC_REGRAS)
        for rot, ausente in (('NaN', NAN), ("''", ''), ("'nan'", 'nan'), ('None', None)):
            cad = copy.deepcopy(c['cadastro'])
            for e in cad:
                if not e.get('guardada'):
                    e['guardada'] = ausente
            diferencial(f'{ident}, guardada {rot}', qc_mod.qc, args_ref, (copy.deepcopy(c['diario']), cad,
                                                                           QC_REGRAS), probs)
    return probs


caso('NAN-QC-GU', 'GQ-1, D39 l.644; G-1 e GQ1-a do teste_qc_d39.py', t_qc_guardada)


def t_qc_trocas():
    probs = []
    c = caso_gravado(tq, 'HG-1')
    args_ref = (c['diario'], c['cadastro'], QC_REGRAS)
    for rot, ausente in (('NaN', NAN), ("''", '')):
        cad = copy.deepcopy(c['cadastro'])
        for e in cad:
            e['trocas_de_metadado'] = ausente
        diferencial(f'HG-1, trocas {rot}', qc_mod.qc, args_ref, (copy.deepcopy(c['diario']), cad, QC_REGRAS), probs)
    return probs


caso('NAN-QC-TR', 'homogeneidade, item 9 (D39 l.531-535); HG-1 do teste_qc_d39.py', t_qc_trocas)


def t_qc_valor():
    probs = []
    diario, cadastro = _base_status()
    extra_dias = [date(2005, 4, 11), date(2005, 4, 12)]
    base = copy.deepcopy(diario) + [tq.reg('IN01', INMET_C, d, P, 0.0) for d in extra_dias]
    for r in base[-2:]:
        r['valor'] = NAN
    args_ref = (base, cadastro, QC_REGRAS)
    for rot, ausente in (("''", ''), ("'nan'", 'nan'), ("' NaN '", ' NaN ')):
        d = copy.deepcopy(base)
        for r in d[-2:]:
            r['valor'] = ausente
        diferencial(f'valor {rot}', qc_mod.qc, args_ref, (d, copy.deepcopy(cadastro), QC_REGRAS), probs)
    return probs


caso('NAN-QC-VA', 'valor ausente (o NaN já é tirado no qc_d39.py)', t_qc_valor)


def t_qc_horas():
    probs = []
    # o ST-1 com a estação do INMET (diários, horas None): horas ausentes escritas de outro jeito não mudam nada
    diario, cadastro = _base_status()
    for rot, ausente in (('NaN', NAN), ("'nan'", 'nan'), ("''", '')):
        d = copy.deepcopy(diario)
        for r in d:
            r['horas_com_dado'] = ausente
        diferencial(f'ST-1, horas {rot}', qc_mod.qc, (diario, cadastro, QC_REGRAS),
                    (d, copy.deepcopy(cadastro), QC_REGRAS), probs)
    return probs


caso('NAN-QC-HO', 'MH-1 (E3 l.460-464)', t_qc_horas)


# ================================================================================================ duplicatas_d39
DR = td.REGRAS


def _par_longe(omm_a, omm_b, icao_a='', icao_b=''):
    """Duas convencionais do INMET a 0,45° de latitude (6.371,0 × 0,45 × π/180 = 50,0379 km), precipitação de 400 dias
    sem nada igual entre elas (só servem para participar)."""
    a = td.estacao('90001', INMET_C, td.LAT0, omm=omm_a, icao=icao_a)
    b = td.estacao('90002', INMET_C, td.LAT0 - 0.45, omm=omm_b, icao=icao_b)
    da = td.serie('90001', INMET_C, P, '2001-01-01', [round(1.0 + (i * 7) % 13, 1) for i in range(400)])
    db = td.serie('90002', INMET_C, P, '2001-01-01', [round(2.0 + (i * 5) % 11, 1) for i in range(400)])
    return da + db, [a, b]


def _pares(saida):
    return [p for p in td.tres_tabelas(saida)[1]
            if {p['codigo_a'], p['codigo_b']} == {'90001', '90002'}]


def t_dup_omm():
    probs = []
    diario, cad = _par_longe('83743', '83743')
    s, e = roda(dup_mod.duplicatas, diario, cad, td.FICHAS, [], DR)
    if e:
        probs.append(f"controle (o mesmo código '83743'): {e}")
    else:
        ps = _pares(s)
        if len(ps) != 1 or ps[0]['decisao'] != 'VERIFICAR_COORDENADA':
            probs.append(f"controle (o mesmo código '83743'): esperado 1 par VERIFICAR_COORDENADA; saiu "
                         f"{[p['decisao'] for p in ps]}")
    variantes = [("'' (controle)", '', '', '', ''), ('None', None, None, None, None), ('NaN', NAN, NAN, NAN, NAN),
                 ("'nan'", 'nan', 'nan', 'nan', 'nan'), ("'  '", '  ', '  ', '', ''), ("NaN e ''", NAN, '', '', NAN),
                 ("OMM 'nan', ICAO NaN", 'nan', 'nan', NAN, NAN)]
    for rot, oa, ob, ia, ib in variantes:
        diario, cad = _par_longe(oa, ob, ia, ib)
        s, e = roda(dup_mod.duplicatas, diario, cad, td.FICHAS, [], DR)
        if e:
            probs.append(f'código {rot}: {e}')
        elif _pares(s):
            probs.append(f"código {rot}: as duas estações a 50 km saíram ligadas ({_pares(s)[0]['decisao']})")
    if pd is None:
        PULADOS.append('NAN-DUP-OMM, variante do CSV lido pelo pandas (pandas não instalado)')
    else:
        diario, cad = _par_longe('', '')
        txt = 'estação,rede,latitude,longitude,altitude,UF,região,operadora,código_OMM,código_ICAO\n' + ''.join(
            f"{e['estação']},{e['rede']},{e['latitude']},{e['longitude']},{e['altitude']},{e['UF']},{e['região']},,,\n"
            for e in cad)
        for rot, kw in (('pandas, read_csv', {}), ('pandas, read_csv(dtype=str)', {'dtype': str})):
            df = pd.read_csv(io.StringIO(txt), **kw)
            df['trocas_de_metadado'] = [[] for _ in range(len(df))]
            if kw:
                for col in ('latitude', 'longitude', 'altitude'):
                    df[col] = df[col].astype(float)
            omm = df['código_OMM'].tolist()
            if not all(isinstance(x, float) and math.isnan(x) for x in omm):
                probs.append(f'{rot}: o código OMM vazio não virou NaN ({omm}); o caso não reproduz o risco')
            s, e = roda(dup_mod.duplicatas, diario, df, td.FICHAS, [], DR)
            if e:
                probs.append(f'{rot}: {e}')
            elif _pares(s):
                probs.append(f"{rot}: as duas estações a 50 km saíram ligadas ({_pares(s)[0]['decisao']})")
            df2 = df.astype(str)                       # o 'nan' como texto, de um .astype(str)
            for col in ('latitude', 'longitude', 'altitude'):
                df2[col] = df2[col].astype(float)
            df2['trocas_de_metadado'] = [[] for _ in range(len(df2))]
            s, e = roda(dup_mod.duplicatas, diario, df2, td.FICHAS, [], DR)
            if e:
                probs.append(f'{rot} + astype(str): {e}')
            elif _pares(s):
                probs.append(f"{rot} + astype(str): as duas estações a 50 km saíram ligadas")
    return probs


caso('NAN-DUP-OMM', '3A (D39 l.414-415; ESP l.35); duplicatas_d39.py l.287', t_dup_omm)


def t_dup_passo():
    probs = []
    INMET_A, RS = td.INMET_A, td.RS
    a = td.estacao('A801', INMET_A, td.LAT0)
    b = td.estacao('A802', INMET_A, td.LAT1)
    vals = [round(10.0 + (i * 37) % 200 / 10.0, 2) for i in range(365)]
    diario = td.serie('A801', INMET_A, RS, '2001-01-01', vals) + td.serie('A802', INMET_A, RS, '2001-01-01', vals)
    fichas_none = [dict(f, passo=None) if (f['rede'], f['variável']) == (INMET_A, RS) else dict(f) for f in td.FICHAS]
    fichas_nan = [dict(f, passo=NAN) if (f['rede'], f['variável']) == (INMET_A, RS) else dict(f) for f in td.FICHAS]
    fichas_txt = [dict(f, passo='') if (f['rede'], f['variável']) == (INMET_A, RS) else dict(f) for f in td.FICHAS]
    ref = (diario, [a, b], fichas_none, [], DR)
    for rot, fi in (('NaN', fichas_nan), ("''", fichas_txt)):
        diferencial(f'passo {rot}', dup_mod.duplicatas, ref, (copy.deepcopy(diario), copy.deepcopy([a, b]), fi, [],
                                                               DR), probs)
    return probs


caso('NAN-DUP-PA', 'TR-1 (D39 l.422-423)', t_dup_passo)


# ================================================================================================ limites_d39
def _erros_dec1():
    return copy.deepcopy(caso_gravado(tl, 'DEC-1')['args'][0])


def t_lim_erro():
    probs = []
    TX, RS = tl.TX, tl.RS
    for rot, ausente in (('NaN', NAN), ('None', None), ("'nan'", 'nan'), ("''", '')):
        er = _erros_dec1()
        feitos = set()
        for r in er:                                 # um par por série, no 1º dia de uma estação (9 dias ficam)
            ch = (r['variável'], r['método'])
            if ch in {(TX, 'referência'), (TX, 'A'), (RS, 'E')} and ch not in feitos and r['data'] == tl.DIAS_DEC[0]:
                r['erro'] = ausente
                feitos.add(ch)
        s, e = roda(lim_mod.decidir, er, tl.REGRAS)
        if e:
            probs.append(f'erro {rot}: {e}')
            continue
        pr = tl.confere_decisao(s)
        if pr:
            probs.append(f'erro {rot}: ' + '; '.join(pr[:3]))
    return probs


caso('NAN-LIM-ER', '⚠ decidir do limites_d39.py (D39 l.186); DEC-1 do teste_limites_d39.py', t_lim_erro)


def t_lim_interpolar():
    probs = []
    for ident in ('INT-MP', 'INT-ZD-d'):
        c = caso_gravado(tl, ident)
        valores, pontos, metodo, par, regras = c['args']
        for rot, ausente in (('NaN', NAN), ("'nan'", 'nan'), ("''", '')):
            vs = copy.deepcopy(valores) + [tl.v('EXTRA', 0.0, 0.001, ausente)]   # a 0,11 km do (0, 0)
            s, e = roda(lim_mod.interpolar, vs, copy.deepcopy(pontos), metodo, par, regras)
            if e:
                probs.append(f'{ident}, valor {rot}: {e}')
                continue
            pr = c['confere'](s)
            if pr:
                probs.append(f'{ident}, valor {rot}: ' + '; '.join(pr[:3]))
    return probs


caso('NAN-LIM-IN', 'MN-1 (valor None = falta); INT-MP e INT-ZD-d do teste_limites_d39.py', t_lim_interpolar)


def t_lim_vento():
    probs = []
    c = caso_gravado(tl, 'VEN-1')
    pares, cad, guardada, regras = c['args']
    for rot, ausente in (('NaN', NAN), ("''", '')):
        cd = copy.deepcopy(cad)
        n = 0
        for e in cd:
            if 'altura_do_vento_m' not in e or e['altura_do_vento_m'] is None:
                e['altura_do_vento_m'] = ausente
                n += 1
        if n == 0:
            probs.append('VEN-1 não tem estação sem altura: o caso não reproduz o risco')
        s, e = roda(lim_mod.vento, copy.deepcopy(pares), cd, guardada, regras)
        if e:
            probs.append(f'altura {rot}: {e}')
            continue
        pr = c['confere'](s)
        if pr:
            probs.append(f'altura {rot}: ' + '; '.join(pr[:3]))
    return probs


caso('NAN-LIM-VE', 'VC-4; VEN-1 do teste_limites_d39.py', t_lim_vento)


def t_lim_guardada():
    probs = []
    c = caso_gravado(tl, 'RG-RE')
    cad, regras = c['args']
    so_ar = set(regras['rede_guardada']['variáveis_do_ar'])
    cd = copy.deepcopy(cad)
    n = 0
    for e in cd:
        dd = e.get('dias_com_valor_por_ano') or {}
        if not (set(dd) & so_ar):                     # só precipitação: ausente dá o mesmo tipo (TS-1)
            e['dias_com_valor_por_ano'] = NAN
            n += 1
    if n == 0:
        probs.append('RG-RE não tem estação só de precipitação: o caso não reproduz o risco')
    s, e = roda(lim_mod.rede_guardada, cd, regras)
    if e:
        probs.append(f'dias_com_valor_por_ano NaN: {e}')
    else:
        pr = c['confere'](s)
        if pr:
            probs.append('dias_com_valor_por_ano NaN: ' + '; '.join(pr[:3]))
    return probs


caso('NAN-LIM-RG', 'TS-1; RG-RE do teste_limites_d39.py', t_lim_guardada)


def t_lim_sem_dia():
    """[21/12/2026] Escolha do responsável (item (2) de 17:03:32 UTC): p = 1 na família de Holm, com aviso."""
    er = _erros_dec1()
    for r in [x for x in er if x['variável'] == tl.TX and x['método'] == 'A']:
        z = dict(r)
        z['método'] = 'Z'
        z['data'] = r['data'] + timedelta(days=100)   # nenhum dia em comum com a referência
        er.append(z)
    s, e = roda(lim_mod.decidir, er, tl.REGRAS)
    if e:
        return [f'o decidir PARA: {e}']
    probs = []
    dec = {(r['variável'], r['concorrente']): r for r in s}
    esperadas = {(tl.TX, 'A'), (tl.TX, 'B'), (tl.TX, 'Z'), (tl.UR, 'D'), (tl.RS, 'E')}
    if set(dec) != esperadas:
        return [f'comparações devolvidas: {sorted(dec)}']
    z = dec[(tl.TX, 'Z')]
    if not (z['p'] == 1.0 and z['p_holm'] == 1.0 and z['veredito'] == 'referência'):
        probs.append(f'Z: p {z["p"]}, p de Holm {z["p_holm"]}, veredito {z["veredito"]!r}; esperado 1, 1, referência')
    if not (z['diferença'] is None and z['ic_inferior'] is None and z['ic_superior'] is None):
        probs.append(f'Z: diferença e IC deviam ser None: {z}')
    if not (isinstance(z.get('aviso'), str) and z['aviso'].strip()):
        probs.append(f'Z: falta o aviso: {z}')
    a = dec[(tl.TX, 'A')]
    if abs(a['p_holm'] - 6.0 / 2001.0) > 1e-12 or a['veredito'] != 'troca':
        probs.append(f'A: p de Holm {a["p_holm"]} (esperado 6 ÷ 2.001), veredito {a["veredito"]!r} (esperado troca)')
    if dec[(tl.UR, 'D')]['veredito'] != 'troca':
        probs.append(f'D: veredito {dec[(tl.UR, "D")]["veredito"]!r}; esperado troca')
    ee = dec[(tl.RS, 'E')]
    if abs(ee['p_holm'] - 2.0 / 2001.0) > 1e-12 or ee['veredito'] != 'referência':
        probs.append(f'E: p de Holm {ee["p_holm"]} (esperado 2 ÷ 2.001), veredito {ee["veredito"]!r}')
    return probs


caso('NAN-LIM-SD', 'IN-2 l.598, HF-1 l.602, IH-1 l.611, D39 l.186; escolha do responsável de 21/12/2026 17:03:32 UTC',
     t_lim_sem_dia)


# ================================================================================================ execução
def main():
    print(f'Python {sys.version.split()[0]}; pandas {pd.__version__ if pd is not None else "NÃO INSTALADO"}')
    falhas, passou = [], 0
    for c in CASOS:
        try:
            probs = c['func']()
        except Exception:                             # noqa: BLE001
            probs = ['erro no próprio teste:\n' + traceback.format_exc()]
        if c['pendente']:
            print(f"PENDENTE (não conta)  {c['id']}  [{c['fonte']}]")
            for p in probs:
                print(f'      · {p}')
            continue
        if probs:
            falhas.append(c['id'])
            print(f"FALHOU  {c['id']}  [{c['fonte']}]")
            for p in probs:
                print(f'      · {p}')
        else:
            passou += 1
            print(f"ok      {c['id']}")
    n = sum(1 for c in CASOS if not c['pendente'])
    for p in PULADOS:
        print(f'PULADO: {p}')
    print(f'\n{passou} de {n} casos passaram; falharam: {falhas if falhas else "nenhum"}; '
          f'{sum(1 for c in CASOS if c["pendente"])} pendente de escolha do responsável')
    return 0 if not falhas else 1


if __name__ == '__main__':
    sys.exit(main())
