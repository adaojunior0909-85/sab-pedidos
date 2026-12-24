# D38 (07/12/2026): decisões pela regra de não inferioridade, registro dos degraus das referências e controle de
# qualidade (QC) das estações. Protocolo: pesquisa/PROTOCOLO_D38_TRATAMENTOS.md (regras fixadas ANTES de rodar).
# Pedido do responsável em 07/12/2026 ~03h20: "Execute a melhor decisão possível, sempre fazendo testes, simulações e
# etc e pedir a minha aprovação para gravar ... rodando no GitHub". SÓ LÊ arquivos do repositório; não usa o Earth
# Engine; não grava nada fora de pesquisa/resultados_d38/.
#     python pesquisa/sab_v2/d38.py quadro     (§1 e §2: não inferioridade nos quadros do D37 + degraus das referências)
#     python pesquisa/sab_v2/d38.py qc         (§3: QC iterativo das estações, V1.7 → V1.8 com e sem as reprovadas)
#     D38_SINTETICO=1 python pesquisa/sab_v2/d38.py   (só os testes sintéticos)
# [12/12/2026] §1 refeito pela emenda 5, item 1 (lista fixa de quadros; estações do ano viram aviso; o quadro de 11/12
# fica guardado ao lado), pela emenda 1, item 1 (margem de detecção e alarme falso do D37) e pela emenda 6 (Brasil com
# menos de 10 unidades; grupo sem dado; alcance do P1; precipitação de 2026). classificar() não muda (o v19r.py o usa).
import csv
import glob
import math
import os
import random
import sys
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
SAI = os.path.join(RAIZ, 'pesquisa', 'resultados_d38')
BRT = timezone(timedelta(hours=-3))
SEMENTE = 20261201

# ---------------------------------------------------------------- §1 não inferioridade (regras do protocolo, §1)
# margem de cada métrica (mudança na direção ruim que ainda é "não pior"): as do D35 (emendas 1, 2, 7 e 8) e, onde o
# D35 não tem, as convenções do §1.2 do protocolo (fixadas antes de ler os quadros com esta regra)
# [Emenda 1, 09/12/2026] item 1: onde o §1.2 não tinha margem valem as que o D37 fixou antes de rodar (3 pontos para o erro do
# R95p, do Rx1day e do p99; 0,02 para o ETS e para o r das anomalias); nenhuma margem nova. Item 2: margem única da umidade
# volumétrica do solo = 0,005 m³/m³ (|viés| e ubRMSE), no lugar dos 0,01 m³/m³ do §1.2 (fixada em 09/12/2026, 09h52).
MARGEM_UMIDADE = 0.005                              # m³/m³
MARGEM_ABS = {'|viés| %': 3.0, 'KGE': 0.05, 'NSE': 0.05, 'r': 0.02, 'ubRMSE': MARGEM_UMIDADE,
              '|viés| (unidade)': MARGEM_UMIDADE,
              # [24/12/2026, código único do responsável, item 5] só no D39, nas temperaturas máxima e mínima do ar
              '|viés| (°C)': 0.2,
              'erro do R95p %': 3.0, 'erro do Rx1day %': 3.0, 'erro do p99 %': 3.0,
              'ETS ≥ 1 mm': 0.02, 'ETS ≥ 10 mm': 0.02, 'ETS ≥ 20 mm': 0.02, 'ETS ≥ 50 mm': 0.02, 'r das anomalias': 0.02,
              # [12/12/2026, emenda 1 item 1] as do D37 (d37_aprovacao.py, QUADRO 'pod' e 'far': 3 pontos)
              'detecção ≥ 1 mm %': 3.0, 'alarme falso ≥ 1 mm %': 3.0}
MARGEM_REL = {'MAE': 0.05, 'RMSE': 0.05}            # fração do valor atual
MENOR_MELHOR = {'|viés| %', '|viés| (unidade)', '|viés| (°C)', 'MAE', 'RMSE', 'ubRMSE', 'erro do R95p %', 'erro do Rx1day %',
                'erro do p99 %', 'alarme falso ≥ 1 mm %'}         # detecção: maior é melhor
VARIAVEL = {'B': 'escoamento total', 'T1': 'evapotranspiração real', 'T2': 'evapotranspiração real',
            'T3': 'evapotranspiração real', 'T4': 'evapotranspiração real × modelos (GLEAM, MOD16, MGB)',
            'T5a': 'evapotranspiração real × GLEAM (T5a)', 'T5b': 'transpiração × GLEAM (T5b, só leitura)',
            'P': 'precipitação', 'U': 'umidade do solo 0–5 cm'}
# [Emenda 1, item 3, lido pela emenda 2, itens a e g, e pela emenda 7] Só a evapotranspiração real junta testes: o balanço
# (T1, T2, T3) com T4 (GLEAM, MOD16 e MGB) e T5a, dentro do período do balanço (o T4 já vem com o rótulo dele, emenda 7). Não se juntam: umidade do solo antiga × nova, P1 × P2 × P2A, as etapas do B5 e o T5b.
FAMILIA = {'T1': 'evapotranspiração real', 'T2': 'evapotranspiração real', 'T3': 'evapotranspiração real',
           'T4': 'evapotranspiração real', 'T5a': 'evapotranspiração real'}
BALANCO = ('T1', 'T2', 'T3')                         # métrica principal do grupo: |viés| do balanço (emenda 2, item b)
# [Emenda 1, item 6] unidade das métricas que dependem da variável (escalas do código do D37: B em mm/mês; T em mm/ano,
# exceto o T5b, mensal; precipitação em mm/dia; umidade do solo em m³/m³)
UNIDADE_VAR = {'B': 'mm/mês', 'T': 'mm/ano', 'P': 'mm/dia', 'U': 'm³/m³'}   # [12/12] T1 a T5a são anuais (ano hidrológico)
PERIODO_LOCAL = {'B1': '2019–2025', 'B2': '1961–1979', 'T1': '2020–2025', 'U1': '2026',
                 'B5': '2001–2018'}                  # [12/12] B5: grupos 5–9 em 2001–2018 (resultados_d37/B5.md:3)

# [12/12/2026, emenda 5, item 1.1] Lista fixa dos quadros que decidem: arquivo → testes (None = todos os testes do arquivo).
# Ficam como leitura: U2b (anos do ajuste), U1 e U2 antigos (LOCAL e HIST, superados pelo U_quadro.csv de 10/12) e T5b.
# O T4 entra inteiro: o 'T4 MGB (CAMELS-BR)' da emenda 13 do D37 decide quando estiver no quadro.
QUADROS_DECIDEM = {'B5_quadro.csv': None, 'HIST_quadro.csv': ('B3', 'B4', 'T2', 'T3'),
                   'LOCAL_quadro.csv': ('B1', 'B2', 'T1'), 'P1_quadro.csv': None, 'P2_quadro.csv': None,
                   'P2A_quadro.csv': None, 'T4_quadro.csv': None, 'T5_quadro.csv': ('T5a',),
                   'U_quadro.csv': ('U1', 'U2')}

# [12/12/2026, emenda 6, itens 3 e 4] Alcance de cada grupo da precipitação (fonte, teste, período). P1: D37 §4 (correção
# medida só sobre a base ERA5-Land que não melhora no P2 fica só para 2026 e a previsão); 2000–2026 não é período fixado e
# contém os anos do ajuste do X7reg (2000–2012); 2026: P1, P2 e P2A não se juntam e a decisão vai à releitura de 2026.
ALCANCE = {('P1', '2000–2012'): 'só 2026 e previsão (D37 §4: o P2 não melhora no histórico)',
           ('P1', '2013–2025'): 'só 2026 e previsão (D37 §4: o P2 não melhora no histórico)',
           ('P1', '2026'): 'releitura de 2026 da fase 2 (emenda 6, item 4)',
           ('P2', '2026'): 'releitura de 2026 da fase 2 (emenda 6, item 4)',
           ('P2A', '2026'): 'releitura de 2026 da fase 2 (emenda 6, item 4)'}
SO_LEITURA_PERIODO = {('P1', '2000–2026'): 'só leitura (emenda 6, item 3: período não fixado, com os anos do ajuste do X7reg)'}


def periodo_local(teste):
    for k in sorted(PERIODO_LOCAL, key=len, reverse=True):
        if teste.startswith(k):
            return PERIODO_LOCAL[k]
    return '—'


def decide(fonte, teste):
    """[Emenda 5, item 1.1] True se a linha está na lista fixa dos quadros que decidem."""
    if fonte not in QUADROS_DECIDEM:
        return False
    ts = QUADROS_DECIDEM[fonte]
    return ts is None or teste in ts


def base_estacao(periodo):
    """'2000–2012 · DJF' → ('2000–2012', 'DJF'); '2026' → ('2026', None)."""
    if ' · ' in periodo:
        b, e = periodo.split(' · ', 1)
        return b, e
    return periodo, None
N_MIN = 10                                          # D35 emenda 1, item D (estrato pequeno)


def familia(teste):
    """Família de testes que se juntam (emenda 2, itens a e g); None = o teste decide sozinho (T5b, umidade do solo, P, B)."""
    for k in sorted(FAMILIA, key=len, reverse=True):
        if teste.startswith(k):
            return FAMILIA[k]
    return None


def unidade(teste, metrica):
    """Unidade do valor e da diferença de uma linha ('' = adimensional; '%' vira 'pontos' na diferença)."""
    if metrica.endswith('%'):
        return '%'
    if metrica == '|viés| (°C)':
        return '°C'
    if metrica in ('MAE', 'RMSE', 'ubRMSE', '|viés| (unidade)'):
        if teste.startswith('T5b'):
            return 'mm/mês'                          # [12/12] o T5b é mensal (resultados_d37/T5.md:179 e 187)
        return UNIDADE_VAR.get(teste[:1], '')
    return ''


def com_unidade(v, u, sinal=False, dif=False):
    if u == '%' and dif:
        u = ' pontos'
    elif u:
        u = ' ' + u if u != '%' else '%'
    return f'{v:+.3f}{u}' if sinal else f'{v:.3f}{u}'


def variavel(teste):
    for k in sorted(VARIAVEL, key=len, reverse=True):
        if teste.startswith(k):
            return VARIAVEL[k]
    return teste


def margem(metrica, atual, fator=1.0):
    if metrica in MARGEM_ABS:
        return MARGEM_ABS[metrica] * fator
    if metrica in MARGEM_REL:
        return abs(atual) * MARGEM_REL[metrica] * fator
    return None


def classificar(metrica, atual, mud, lo, hi, n, fator=1.0, p_holm=0.0):
    """Classe de uma linha do quadro: melhora | nao_inferior | neutro_pior | veto | aviso | pequeno | sem_margem.
    Tudo na direção "positivo = pior" (as métricas em que maior é melhor têm o sinal trocado)."""
    m = margem(metrica, atual, fator)
    if m is None:
        return 'sem_margem'
    if metrica not in MENOR_MELHOR:
        mud, lo, hi = -mud, -hi, -lo
    if n is not None and n < N_MIN:
        return 'pequeno'
    if hi < 0 and p_holm < 0.05:
        return 'melhora'                             # IC inteiro do lado bom e p de Holm < 0,05 (D37 emenda 4)
    if lo > 0 and mud > m and p_holm < 0.05:
        return 'veto'                                # D35 emenda 2: piora acima da margem com IC inteiro acima de 0
    if mud > m:
        return 'aviso'                               # piora estimada acima da margem, IC cruza o zero
    if mud <= 0 and hi < m:
        return 'nao_inferior'                        # §1.1: estimativa do lado bom e IC superior abaixo da margem
    return 'neutro_pior'                             # estimativa do lado ruim (sem passar a margem) ou IC largo


def principal(metricas):
    for m in ('|viés| %', '|viés| (unidade)'):
        if m in metricas:
            return m
    return sorted(metricas)[0]


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return float('nan')


def ler_quadros():
    """[07/12/2026] Linhas sem unidade (n = 0: estrato sem dado, como Norte no DJF do P2A) vêm com os números vazios:
    ficam de fora (antes derrubavam a leitura).
    [12/12/2026, emenda 6, item 2] Devolve (linhas, sem_dado): sem_dado conta, por (fonte, teste, período), as linhas que
    ficaram de fora; cada linha leva 'decide' (emenda 5, item 1.1)."""
    linhas = []
    sem_dado = {}
    for f in sorted(glob.glob(os.path.join(RAIZ, 'pesquisa', 'resultados_d37', '*_quadro.csv'))):
        for x in csv.DictReader(open(f, encoding='utf-8-sig')):
            nums = {k: _num(x.get(c)) for k, c in (('atual', 'atual'), ('v2', 'v2'), ('mud', 'mudanca'), ('lo', 'ic_lo'),
                                                   ('hi', 'ic_hi'), ('ph', 'p_holm'))}
            n = _num(x.get('n'))
            if not (n > 0) or any(v != v for k, v in nums.items() if k != 'ph'):
                k = (os.path.basename(f), x['teste'], x.get('periodo') or periodo_local(x['teste']))
                sem_dado[k] = sem_dado.get(k, 0) + 1
                continue
            if nums['ph'] != nums['ph']:
                nums['ph'] = 1.0
            per = x.get('periodo') or periodo_local(x['teste'])
            pbh = _num(x.get('p_bh'))
            est = x['estrato'].split(' · ')[0]       # 'Brasil · DJF' no período '2000–2012 · DJF' (estação do ano)
            linhas.append(dict(fonte=os.path.basename(f), teste=x['teste'], periodo=per, estrato=est,
                               valor=x['valor'], n=int(n), metrica=x['metrica'], d37=x['situacao'],
                               pbh=pbh if pbh == pbh else nums['ph'], decide=decide(os.path.basename(f), x['teste']),
                               anos=(x.get('anos_cobertos') or '').strip(), **nums))   # [12/12/2026] emenda 7
    return linhas, sem_dado


def anos_cobertos(g, per):
    """[12/12/2026, emenda 7, item 2] Anos que a referência cobre de fato (coluna anos_cobertos do T4) e o aviso quando
    cobre menos que o período do balanço. Devolve (texto da coluna, aviso)."""
    anos = sorted({x.get('anos', '') for x in g} - {''})
    parcial = [a for a in anos if a != per]
    return ', '.join(anos) or '—', (f"referência cobre só {', '.join(parcial)} do período" if parcial else '')


def decisao_grupo(g, fator=1.0, chave='ph'):
    """g: linhas de um teste × período. Devolve (decisão, motivo, estratos para tratamento individual).
    chave='pbh': o mesmo com o p de Benjamini e Hochberg no lugar do Holm (emenda 12 do D37: só leitura)."""
    br = [x for x in g if x['estrato'] == 'Brasil']
    if not br:
        return 'sem Brasil', 'quadro sem a linha do Brasil', []
    pm = principal({x['metrica'] for x in br})
    p = next(x for x in br if x['metrica'] == pm)
    cp = classificar(pm, p['atual'], p['mud'], p['lo'], p['hi'], p['n'], fator, p[chave])
    veto_br = [x['metrica'] for x in br if x['metrica'] != pm and
               classificar(x['metrica'], x['atual'], x['mud'], x['lo'], x['hi'], x['n'], fator, x[chave]) == 'veto']
    vetados = sorted({f"{x['valor']} ({x['metrica']})" for x in g if x['estrato'] in ('região', 'clima') and
                      classificar(x['metrica'], x['atual'], x['mud'], x['lo'], x['hi'], x['n'], fator, x[chave]) == 'veto'})
    if cp == 'melhora' and not veto_br:
        d = 'executar' if not vetados else 'executar onde não há veto'
    elif cp == 'nao_inferior' and not veto_br:
        d = 'executar com aviso (não inferior)' if not vetados else 'executar com aviso onde não há veto'
    elif cp in ('melhora', 'nao_inferior') and veto_br:
        d = 'tratar individualmente (o Brasil piora em outra métrica)'
    elif cp == 'pequeno':
        d = f"sem decisão (amostra pequena no Brasil, n = {p['n']})"   # [12/12/2026] emenda 6, item 1
    else:
        d = 'tratar individualmente'
    motivo = f"{pm}: {p['atual']:.3f} → {p['v2']:.3f} ({p['mud']:+.3f}; IC {p['lo']:+.3f} a {p['hi']:+.3f}; p Holm {p['ph']:.3f}) = {cp}"
    if veto_br:
        motivo += f"; Brasil com veto em {', '.join(veto_br)}"
    return d, motivo, vetados


def agrupar(L):
    """Grupos fonte × teste × período (emenda 1, item 3: fontes diferentes não se juntam)."""
    grupos = {}
    for x in L:
        grupos.setdefault((x['fonte'], x['teste'], x['periodo']), []).append(x)
    return grupos


REGRA_PEQUENO = {'região': 'região pequena: segue o clima de cada pixel', 'clima': 'clima pequeno: segue o Brasil'}


def estratos_pequenos(g):
    """[Emenda 1, item 4; emenda 3, itens a–c] Estrato (região ou clima) com menos de 10 unidades: não aprova nem veta sozinho
    (a classe 'pequeno' nunca entra na lista de vetos) e fica sob aviso, com o n e a regra à vista: região pequena segue o
    clima de cada pixel; clima pequeno segue o Brasil. Só o rótulo: nenhuma lista de vetos depende desta função."""
    return sorted({f"{x['valor']} (n = {x['n']}): {REGRA_PEQUENO[x['estrato']]}" for x in g
                   if x['estrato'] in ('região', 'clima') and x['n'] < N_MIN})


def classes_brasil(g, fator=1.0, chave='ph'):
    """Classe de cada métrica na linha do Brasil de um teste × período."""
    return [(x['metrica'], classificar(x['metrica'], x['atual'], x['mud'], x['lo'], x['hi'], x['n'], fator, x[chave]))
            for x in g if x['estrato'] == 'Brasil']


def consolidar(itens):
    """[Emenda 2, itens a–f] Testes da evapotranspiração real do mesmo período. itens: dicts com teste, decisao (a do próprio
    teste), vetados (estratos vetados dele) e classes (as do Brasil). Devolve (decisão conjunta, estratos vetados somados, avisos).
    b) decide o balanço (T1, T2, T3); c) veto no Brasil em T4 ou T5a (qualquer métrica) leva ao tratamento individual;
    d) os estratos vetados de todos os testes se somam; e) aviso ou neutro em T4/T5a só dão aviso; f) sem T4/T5a, decide o
    balanço, com aviso."""
    bal = [i for i in itens if i['teste'].startswith(BALANCO)]
    fora = [i for i in itens if not i['teste'].startswith(BALANCO)]
    vetados = sorted({v for i in itens for v in i['vetados']})
    avisos = []
    if not fora:
        avisos.append('período sem T4/T5a: decide o balanço, com aviso')
    for i in fora:
        if i.get('aviso_cob'):                                 # [12/12/2026] emenda 7, item 2
            avisos.append(f"{i['teste']}: {i['aviso_cob']}")
    for i in fora:
        if any(c in ('aviso', 'neutro_pior') for _, c in i['classes']):
            avisos.append(f"{i['teste']}: aviso no Brasil (não muda a decisão)")
    if not bal:
        return 'sem decisão (período sem teste do balanço)', vetados, avisos
    veto_fora = sorted(i['teste'] for i in fora if any(c == 'veto' for _, c in i['classes']))
    if veto_fora:
        return f"tratar individualmente (veto no Brasil em {', '.join(veto_fora)})", vetados, avisos
    rot = {i['decisao'] for i in bal}
    exe = {d for d in rot if d.startswith('executar')}
    nao = rot - exe
    if exe and nao:
        return 'tratar individualmente (testes do balanço discordam)', vetados, avisos
    d = ' / '.join(sorted(rot))
    if vetados and d in ('executar', 'executar com aviso (não inferior)'):
        d = 'executar onde não há veto' if d == 'executar' else 'executar com aviso onde não há veto'
    return d, vetados, avisos


def guardar_11_12():
    """[Emenda 5, item 1.2] O quadro de 11/12 fica guardado ao lado para comparação: copia uma vez só, só se o arquivo atual
    for mesmo o de 11/12, e nunca sobrescreve a cópia."""
    import shutil
    md = os.path.join(SAI, 'NAO_INFERIORIDADE.md')
    if not os.path.exists(md):
        return
    with open(md, encoding='utf-8') as f:
        topo = f.readline()
    if '(11/12/2026' not in topo:
        return
    for nome, copia in (('NAO_INFERIORIDADE.md', 'NAO_INFERIORIDADE_2026-12-11.md'),
                        ('nao_inferioridade.csv', 'nao_inferioridade_2026-12-11.csv')):
        a, b = os.path.join(SAI, nome), os.path.join(SAI, copia)
        if os.path.exists(a) and not os.path.exists(b):
            shutil.copy2(a, b)


def alcance(teste, periodo):
    """[Emenda 6, itens 3 e 4] Para que vale a decisão do grupo ('' = sem restrição além da regra)."""
    return SO_LEITURA_PERIODO.get((teste, periodo)) or ALCANCE.get((teste, periodo), '')


def avisos_das_estacoes(estac, sem_dado):
    """[Emenda 5, item 1.3] Estação do ano não decide: o resultado de cada uma (decisão diferente de 'executar' ou estrato
    vetado) vai como aviso no caso anual do mesmo arquivo, teste e período. Estação sem nenhuma linha: 'sem dado'."""
    av = {}
    for (fonte, t, per), g in sorted(estac.items()):
        b, e = base_estacao(per)
        d, _, vet = decisao_grupo(g)
        if d != 'executar' or vet:
            av.setdefault((fonte, t, b), []).append(f"{e}: {d}" + (f" (vetos: {', '.join(vet)})" if vet else ''))
    for (fonte, t, per), nl in sorted(sem_dado.items()):
        b, e = base_estacao(per)
        if e is not None and (fonte, t, per) not in estac and decide(fonte, t):
            av.setdefault((fonte, t, b), []).append(f'{e}: sem dado ({nl} linhas vazias)')
    return av


def quadro():
    os.makedirs(SAI, exist_ok=True)
    guardar_11_12()
    L, sem_dado = ler_quadros()
    grupos = agrupar([x for x in L if x['decide']])
    leitura = agrupar([x for x in L if not x['decide']])
    anuais = {k: g for k, g in grupos.items() if base_estacao(k[2])[1] is None}
    estac = {k: g for k, g in grupos.items() if base_estacao(k[2])[1] is not None}
    av_est = avisos_das_estacoes(estac, sem_dado)
    agora = datetime.now(BRT)
    md = [f'# D38 §1: decisões pela não inferioridade, sobre os quadros do D37 ({agora:%d/%m/%Y %H:%M}, Brasília)', '',
          'Regras: `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`, §1 (fixadas antes de rodar), com as emendas 1 a 7. Só lê os '
          'quadros da lista fixa da emenda 5 (item 1.1); os números são os do D37 (bootstrap por blocos de 2°, Holm). '
          'Margens (emenda 1, 09/12/2026): |viés| 3 pontos; erro do R95p, do Rx1day e do p99 3 pontos; detecção e alarme falso '
          '≥ 1 mm 3 pontos (as do D37); KGE e NSE 0,05; r e r das anomalias 0,02; ETS 0,02; ubRMSE e |viés| da umidade do solo '
          '0,005 m³/m³; MAE e RMSE 5% do valor atual. Quadros separados por fonte (arquivo). Estações do ano não decidem: '
          'viram aviso no caso anual (emenda 5, item 1.3). Brasil com menos de 10 unidades: sem decisão (emenda 6, item 1). '
          'Cada referência do T4 (GLEAM, MOD16 e MGB) entra no período do balanço que contém os anos dela, com os anos '
          'cobertos à vista (emenda 7). '
          'Sensibilidade: margens × 0,5 e × 2 e, pela emenda 12 do D37, o p de Benjamini e Hochberg no lugar do Holm (só '
          'informação); compara também a lista de estratos vetados. O quadro de 11/12 está guardado ao lado '
          '(`NAO_INFERIORIDADE_2026-12-11.md`).', '',
          '## Decisão por fonte, teste e período (casos anuais)', '',
          '| Variável | Fonte | Teste | Período | Decisão (margem do protocolo) | Vale para | Margem × 0,5 | Margem × 2 | Com BH (leitura) | Métrica principal no Brasil | Estratos com veto (tratamento individual) | Estratos pequenos sob aviso (< 10 unidades: região segue o clima de cada pixel; clima segue o Brasil) | Avisos das estações do ano | Anos cobertos (emenda 7) | Linhas sem dado |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    linhas_csv = []
    por_var = {}
    for (fonte, t, per), g in anuais.items():
        d, mot, vet = decisao_grupo(g)
        d05, _, v05 = decisao_grupo(g, 0.5)
        d2, _, v2 = decisao_grupo(g, 2.0)
        dbh, _, vbh = decisao_grupo(g, 1.0, 'pbh')
        peq = estratos_pequenos(g)
        alc = alcance(t, per)
        so_leitura = (t, per) in SO_LEITURA_PERIODO
        marca = '' if d == d05 == d2 else ' ⚠️ depende da margem'
        if dbh != d:
            marca += ' ⚠️ muda com BH'
        for nome, v in (('× 0,5', v05), ('× 2', v2), ('BH', vbh)):      # emenda 1, item 5: a lista, não só o rótulo
            if set(v) != set(vet):
                entra, sai = sorted(set(v) - set(vet)), sorted(set(vet) - set(v))
                marca += f" ⚠️ lista de vetos muda ({nome}: entra {', '.join(entra) or '—'}; sai {', '.join(sai) or '—'})"
        dec = f'só leitura (pela regra daria: {d})' if so_leitura else d
        aves = av_est.get((fonte, t, per), [])
        nsd = sem_dado.get((fonte, t, per), 0)
        cob, aviso_cob = anos_cobertos(g, per)                 # [12/12/2026] emenda 7, item 2
        cob_md = f'{cob} ({aviso_cob})' if aviso_cob else cob
        md.append(f'| {variavel(t)} | {fonte} | {t} | {per} | **{dec}**{marca} | {alc or "—"} | {d05} | {d2} | {dbh} | {mot} | '
                  f'{"; ".join(vet) or "—"} | {"; ".join(peq) or "—"} | {"; ".join(aves) or "—"} | {cob_md} | {nsd} |')
        linhas_csv.append(dict(variavel=variavel(t), fonte=fonte, teste=t, periodo=per, decisao=dec, alcance=alc,
                               decisao_m05=d05, decisao_m2=d2, decisao_bh=dbh, principal=mot, vetados='; '.join(vet),
                               vetados_m05='; '.join(v05), vetados_m2='; '.join(v2), vetados_bh='; '.join(vbh),
                               pequenos='; '.join(peq), avisos_estacao='; '.join(aves),
                               anos_cobertos='' if cob == '—' else cob, aviso_cobertura=aviso_cob, linhas_sem_dado=nsd))
        if familia(t) and not so_leitura:
            por_var.setdefault((familia(t), per), []).append(dict(teste=t, decisao=d, vetados=vet, classes=classes_brasil(g),
                                                                  aviso_cob=aviso_cob))
    # [Emenda 6, item 2] grupo anual que decide e não tem nenhuma linha com dado
    vazios = sorted(k for k in sem_dado if decide(k[0], k[1]) and base_estacao(k[2])[1] is None and k not in anuais)
    for fonte, t, per in vazios:
        nsd = sem_dado[(fonte, t, per)]
        md.append(f'| {variavel(t)} | {fonte} | {t} | {per} | **sem dado** | {alcance(t, per) or "—"} | — | — | — | — | — | — | — | — | {nsd} |')
        linhas_csv.append(dict(variavel=variavel(t), fonte=fonte, teste=t, periodo=per, decisao='sem dado',
                               alcance=alcance(t, per), decisao_m05='', decisao_m2='', decisao_bh='', principal='',
                               vetados='', vetados_m05='', vetados_m2='', vetados_bh='', pequenos='', avisos_estacao='',
                               anos_cobertos='', aviso_cobertura='', linhas_sem_dado=nsd))
    orfas = sorted(k for k in av_est if k not in anuais)
    if orfas:
        md += ['', '## Avisos de estação do ano sem caso anual no mesmo quadro', '']
        md += [f'- {f} · {t} · {per}: {"; ".join(av_est[(f, t, per)])}' for f, t, per in orfas]
    consol = [(v, per, sorted(i['teste'] for i in L2), *consolidar(L2)) for (v, per), L2 in sorted(por_var.items())]
    if consol:
        md += ['', '## Decisão por variável × período (evapotranspiração real: balanço com T4 e T5a do mesmo período, emendas 2 e 7)', '',
               '| Variável | Período | Testes | Decisão conjunta | Estratos vetados (soma dos testes) | Aviso |', '|---|---|---|---|---|---|']
        md += [f'| {v} | {per} | {", ".join(ts)} | **{c}** | {"; ".join(vet) or "—"} | {"; ".join(av) or "—"} |'
               for v, per, ts, c, vet, av in consol]
    extra_csv = []
    md += ['', '## Estações do ano (só aviso: emenda 5, item 1.3)', '',
           '| Fonte | Teste | Período | Resultado pela regra (não decide) | Estratos com veto | Linhas sem dado |',
           '|---|---|---|---|---|---|']
    for (fonte, t, per), g in sorted(estac.items()):
        d, mot, vet = decisao_grupo(g)
        nsd = sem_dado.get((fonte, t, per), 0)
        md.append(f'| {fonte} | {t} | {per} | {d} | {"; ".join(vet) or "—"} | {nsd} |')
        extra_csv.append(dict(papel='estação do ano (aviso)', fonte=fonte, teste=t, periodo=per, resultado=d,
                              principal=mot, vetados='; '.join(vet), linhas_sem_dado=nsd))
    md += ['', '## Quadros fora da lista fixa (só leitura: emenda 5, item 1.1)', '',
           '| Fonte | Teste | Período | Resultado pela regra (não decide) | Estratos com veto | Linhas sem dado |',
           '|---|---|---|---|---|---|']
    for (fonte, t, per), g in sorted(leitura.items()):
        d, mot, vet = decisao_grupo(g)
        nsd = sem_dado.get((fonte, t, per), 0)
        md.append(f'| {fonte} | {t} | {per} | {d} | {"; ".join(vet) or "—"} | {nsd} |')
        extra_csv.append(dict(papel='só leitura', fonte=fonte, teste=t, periodo=per, resultado=d, principal=mot,
                              vetados='; '.join(vet), linhas_sem_dado=nsd))
    md += ['', f'Linhas sem dado (n = 0 ou números vazios), fora da conta: {sum(sem_dado.values())} no total.', '',
           '## Todas as linhas (classe pela regra do D38 ao lado da situação do D37)', '',
           '| Fonte | Teste | Período | Papel | Estrato | Valor | n | Métrica | Atual | SAB_V2 | Mudança (IC 95%) | p Holm | D37 | D38 |',
           '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for x in L:
        c = classificar(x['metrica'], x['atual'], x['mud'], x['lo'], x['hi'], x['n'], 1.0, x['ph'])
        u = unidade(x['teste'], x['metrica'])                      # emenda 1, item 6: valor e diferença, com a unidade
        papel = 'só leitura' if not x['decide'] else ('estação (aviso)' if base_estacao(x['periodo'])[1] else 'decide')
        md.append(f"| {x['fonte']} | {x['teste']} | {x['periodo']} | {papel} | {x['estrato']} | {x['valor']} | {x['n']} | {x['metrica']} | "
                  f"{com_unidade(x['atual'], u)} | {com_unidade(x['v2'], u)} | {com_unidade(x['mud'], u, True, True)} "
                  f"(IC {x['lo']:+.3f} a {x['hi']:+.3f}) | {x['ph']:.3f} | {x['d37']} | {c} |")
    md += ['', 'Classes: **melhora** (IC inteiro do lado bom e p de Holm < 0,05); **nao_inferior** (estimativa do lado bom e limite do IC '
           'abaixo da margem; o IC é o de 95% do D37, sem ajuste de Holm); **neutro_pior** (estimativa do lado ruim sem passar a margem, ou IC largo); **aviso** '
           '(piora estimada acima da margem, IC cruza o zero); **veto** (piora acima da margem com IC inteiro do lado '
           'ruim e p de Holm < 0,05); **pequeno** (< 10 unidades, não decide nem veta: região pequena segue o clima de cada pixel e clima pequeno segue o Brasil, emenda 3 e D35 emenda 1 item D). '
           'Decisão **sem decisão (amostra pequena no Brasil)**: o Brasil tem menos de 10 unidades na métrica principal (emenda 6, item 1). '
           '**sem dado**: o grupo não tem nenhuma linha com número (emenda 6, item 2).']
    open(os.path.join(SAI, 'NAO_INFERIORIDADE.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    with open(os.path.join(SAI, 'nao_inferioridade.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(linhas_csv[0]))
        w.writeheader()
        w.writerows(linhas_csv)
    if extra_csv:
        with open(os.path.join(SAI, 'nao_inferioridade_estacoes_e_leitura.csv'), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(extra_csv[0]))
            w.writeheader()
            w.writerows(extra_csv)
    rastro()
    print(f'✅ D38 §1: {len(anuais) + len(vazios)} casos anuais ({len(estac)} estações como aviso, {len(leitura)} grupos só '
          f'leitura); resultado em pesquisa/resultados_d38/NAO_INFERIORIDADE.md', flush=True)


# ---------------------------------------------------------------- §2 degraus das referências (só registro)
NOME_VAR = {'tmax': 'temperatura máxima do ar', 'tmin': 'temperatura mínima do ar', 'ur': 'umidade relativa do ar',
            'vpd': 'déficit de pressão de vapor', 'rs': 'radiação solar', 'u2': 'velocidade do vento a 2 m',
            'eto': 'evapotranspiração de referência', 'pr': 'precipitação'}


def rastro():
    f = os.path.join(RAIZ, 'pesquisa', 'resultados_d10', 'etapa2_EC.csv')
    L = [x for x in csv.DictReader(open(f, encoding='utf-8-sig')) if x['decisao'].strip().upper().startswith('REFER')]
    md = ['# D38 §2: degraus que estão nas REFERÊNCIAS, não no SAB (registro para rastreabilidade)', '',
          'Decisão do responsável (07/12/2026 ~03h10): "Se os degraus são dos modelos então deve ficar sem correção e com '
          'a informação para rastreabilidade futura". **Nenhum destes degraus muda o SAB.** Fonte: D10 etapa 2 '
          '(`pesquisa/resultados_d10/etapa2_EC.csv`, Pettitt + SNHT, α = 0,01) e D13 (degrau de 2015 da umidade do solo).',
          '', 'Famílias: S1 automáticas do INMET; S2 convencionais; F2 TerraClimate; F5 ERA5-Land. Degrau = 5 anos depois '
          '− 5 anos antes (°C, p.p., kPa) ou razão em ln (radiação, vento, ETo, precipitação).', '',
          '| Variável | Região | Data | Achada em | S1 | S2 | F2 (TerraClimate) | F5 (ERA5-Land) | Entre as referências |',
          '|---|---|---|---|---|---|---|---|---|']

    def fm(v):
        return '—' if v in ('', None) else f'{float(v):+.3f}'
    for x in L:
        md.append(f"| {NOME_VAR.get(x['var'], x['var'])} | {x['regiao']} | {x['data']} | {x['achada_em']} | {fm(x['S1_degrau'])} | "
                  f"{fm(x['S2_degrau'])} | {fm(x['F2_degrau'])} | {fm(x['F5_degrau'])} | {fm(x['entre_refs'])} |")
    md += ['', '| umidade do solo 0–5 cm | Brasil | 2015 | GLDAS × SAB | — | — | — | — | SAB − GLDAS +0,0043 m³/m³ '
           '(IC +0,0034 a +0,0057); só GLDAS −0,0085; só SAB −0,0038. Comum (mediana dos outros anos 0,0038; maior '
           '0,0072): do lado do GLDAS (`pesquisa/resultados_d13/DEGRAU_2015_VIES_SECO.md`) |', '',
          f'Total: {len(L) + 1} degraus registrados; nenhum vai para correção.']
    open(os.path.join(SAI, 'RASTRO_DEGRAUS_REFERENCIAS.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')


# ---------------------------------------------------------------- §3 QC iterativo das estações
LIM = math.log(2)                     # o mesmo limite da emenda 7 do D35 (fator 2)
RAIO_KM, N_VIZ, MIN_VIZ = 150.0, 5, 3


def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371.0 * 2 * math.asin(math.sqrt(min(1.0, h)))


def desvios(est, ativos):
    """desvio_i = ln(SAB/estação)_i − mediana do mesmo nas até 5 vizinhas ativas da mesma rede a ≤ 150 km."""
    out = {}
    for c in ativos:
        e = est[c]
        viz = sorted((km((e['lat'], e['lon']), (est[o]['lat'], est[o]['lon'])), o) for o in ativos
                     if o != c and est[o]['fonte'] == e['fonte'])
        viz = [o for d, o in viz if d <= RAIO_KM][:N_VIZ]
        if len(viz) < MIN_VIZ or e['x'] is None:
            continue
        xs = sorted(est[o]['x'] for o in viz if est[o]['x'] is not None)
        if len(xs) < MIN_VIZ:
            continue
        med = xs[len(xs) // 2] if len(xs) % 2 else (xs[len(xs) // 2 - 1] + xs[len(xs) // 2]) / 2
        out[c] = (e['x'] - med, len(xs))
    return out


def qc_iterativo(est):
    """Tira uma estação por vez (a de maior |desvio| > ln 2) e recalcula as vizinhas (Durre et al. 2010)."""
    ativos = [c for c in est]
    fora = []
    while True:
        d = desvios(est, ativos)
        pior = max(d.items(), key=lambda kv: abs(kv[1][0]), default=None)
        if pior is None or abs(pior[1][0]) <= LIM:
            return fora, d
        c, (dv, nv) = pior
        fora.append((c, dv, nv, len(fora) + 1))
        ativos.remove(c)


def ler_estacoes():
    f = os.path.join(RAIZ, 'pesquisa', 'resultados_sab_v2', 'E7_Q_estacoes.csv')
    est = {}
    for x in csv.DictReader(open(f, encoding='utf-8-sig')):
        e, s17, s18 = float(x['e']), float(x['s17']), float(x['s18'])
        est[x['codigo']] = dict(e=e, s17=s17, s18=s18, meses=int(x['meses']), lat=float(x['lat']), lon=float(x['lon']),
                                regiao=x['regiao'], fonte=x['fonte'], marcada7=x['marcada'] == 'True',
                                x=math.log(s17 / e) if e > 0 and s17 > 0 else None)
    return est


def vies(s, e):
    return abs(s / e - 1) * 100 if e > 0 else None


def mediana(v):
    v = sorted(v)
    if not v:
        return float('nan')
    return v[len(v) // 2] if len(v) % 2 else (v[len(v) // 2 - 1] + v[len(v) // 2]) / 2


def ic_mudanca(pares, sorteios=1000):
    """IC 95% (bootstrap das estações) da mudança da mediana do |viés| V1.7 → V1.8."""
    rnd = random.Random(SEMENTE)
    mud = []
    for _ in range(sorteios):
        a = [pares[rnd.randrange(len(pares))] for _ in pares]
        mud.append(mediana([p[1] for p in a]) - mediana([p[0] for p in a]))
    mud.sort()
    return mud[int(0.025 * sorteios)], mud[int(0.975 * sorteios) - 1]


def tabela(est, conjunto):
    out = []
    for fonte in ('automáticas', 'ANA no Sul'):
        for reg in ('Brasil', 'Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul'):
            pares = [(vies(est[c]['s17'], est[c]['e']), vies(est[c]['s18'], est[c]['e'])) for c in conjunto
                     if est[c]['fonte'] == fonte and (reg == 'Brasil' or est[c]['regiao'] == reg) and est[c]['e'] > 0]
            if len(pares) < 3:
                continue
            a, b = mediana([p[0] for p in pares]), mediana([p[1] for p in pares])
            lo, hi = ic_mudanca(pares)
            out.append((fonte, reg, len(pares), a, b, b - a, lo, hi))
    return out


def qc():
    os.makedirs(SAI, exist_ok=True)
    est = ler_estacoes()
    fora, d = qc_iterativo(est)
    cod_fora = {c for c, *_ in fora}
    todas = list(est)
    sem = [c for c in todas if c not in cod_fora]
    sem6 = [c for c in sem if est[c]['meses'] >= 6]
    agora = datetime.now(BRT)
    md = [f'# D38 §3: controle de qualidade iterativo das estações ({agora:%d/%m/%Y %H:%M}, Brasília)', '',
          'Regras: `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`, §3 (fixadas antes de rodar). Dados: '
          '`pesquisa/resultados_sab_v2/E7_Q_estacoes.csv` (totais de 2026 da estação e do SAB V1.7/V1.8 nos mesmos '
          'meses). Teste: desvio = ln(SAB ÷ estação) − mediana das até 5 vizinhas da mesma rede a ≤ 150 km (≥ 3). '
          '**Iterativo** (Durre et al., 2010): sai uma estação por vez, a de maior |desvio| > ln 2, e as vizinhas são '
          'recalculadas. Assim uma estação boa cercada de vizinhas com defeito não é tirada por engano.', '',
          f'## Reprovadas: {len(fora)} de {len(todas)} (a emenda 7 do D35 marcou {sum(e["marcada7"] for e in est.values())})', '',
          '| Ordem | Estação | Rede | Região | Meses | Estação (mm) | SAB V1.7 (mm) | Razão SAB ÷ estação | Desvio (ln) | Vizinhas | Marcada na emenda 7? | Leitura |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for c, dv, nv, o in fora:
        e = est[c]
        r = e['s17'] / e['e'] if e['e'] > 0 else float('inf')
        leit = ('falha provável: a estação marca muito menos que as vizinhas indicam' if dv > 0 else
                'a estação marca muito mais que as vizinhas indicam')
        if e['meses'] < 6:
            leit += f"; só {e['meses']} mês(es)"
        md.append(f"| {o} | {c} | {e['fonte']} | {e['regiao']} | {e['meses']} | {e['e']:.0f} | {e['s17']:.0f} | "
                  f"{r:.2f} | {dv:+.2f} | {nv} | {'sim' if e['marcada7'] else 'não'} | {leit} |")
    voltam = sorted(c for c, e in est.items() if e['marcada7'] and c not in cod_fora)
    md += ['', f"**Marcadas na emenda 7 que o QC iterativo mantém:** {', '.join(voltam) or 'nenhuma'}"
           " (a vizinhança delas tinha estações com defeito).", '']
    for titulo, conj in (('Todas as estações', todas), ('Sem as reprovadas pelo QC (principal)', sem),
                         ('Sem as reprovadas e só com ≥ 6 meses (sensibilidade)', sem6)):
        md += [f'## V1.7 → V1.8, |viés| mediano por estação: {titulo}', '',
               '| Rede | Região | Estações | V1.7 | V1.8 | Mudança (IC 95%) | Leitura |', '|---|---|---|---|---|---|---|']
        for fonte, reg, n, a, b, m, lo, hi in tabela(est, conj):
            leit = 'melhora' if hi < 0 else ('piora' if lo > 0 else 'neutro')
            md.append(f'| {fonte} | {reg} | {n} | {a:.1f}% | {b:.1f}% | {m:+.1f} ({lo:+.1f} a {hi:+.1f}) pontos | {leit} |')
        md.append('')
    md += ['Uso: as reprovadas saem **só das tabelas de validação** (a grade não muda). A decisão V1.7 → V1.8 é robusta '
           'onde a leitura é a mesma nas três tabelas.']
    open(os.path.join(SAI, 'QC_ESTACOES.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    with open(os.path.join(SAI, 'qc_estacoes_reprovadas.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['ordem', 'codigo', 'rede', 'regiao', 'meses', 'estacao_mm', 'sab_v17_mm', 'desvio_ln', 'vizinhas'])
        for c, dv, nv, o in fora:
            e = est[c]
            w.writerow([o, c, e['fonte'], e['regiao'], e['meses'], round(e['e'], 1), round(e['s17'], 1), round(dv, 4), nv])
    print(f'✅ D38 §3: {len(fora)} reprovadas; resultado em pesquisa/resultados_d38/QC_ESTACOES.md', flush=True)


# ---------------------------------------------------------------- testes sintéticos
def sinteticos():
    # §1: melhora; não inferior; veto; maior-é-melhor
    assert classificar('|viés| %', 10, -2, -3, -1, 50) == 'melhora'
    assert classificar('|viés| %', 10, -2, -3, -1, 50, 1.0, 0.2) == 'nao_inferior'   # Holm não confirma
    assert classificar('|viés| %', 10, -1, -2.5, 1.0, 50) == 'nao_inferior'
    assert classificar('|viés| %', 10, -1, -2.5, 3.5, 50) == 'neutro_pior'     # IC passa da margem
    assert classificar('|viés| %', 10, 4, 1, 6, 50) == 'veto'
    assert classificar('|viés| %', 10, 4, -1, 6, 50) == 'aviso'
    assert classificar('KGE', 0.4, 0.1, 0.05, 0.2, 50) == 'melhora'
    assert classificar('KGE', 0.4, -1.0, -1.2, -0.7, 50) == 'veto'
    assert classificar('KGE', 0.4, -1.0, -1.2, -0.7, 5) == 'pequeno'
    assert classificar('MAE', 100, 3, -1, 4.9, 50) == 'neutro_pior'
    g = [dict(estrato='Brasil', valor='Brasil', metrica='|viés| %', atual=10, v2=9, mud=-1, lo=-2, hi=0.5, n=100, ph=0.3),
         dict(estrato='região', valor='Norte', metrica='|viés| %', atual=10, v2=15, mud=5, lo=1, hi=8, n=30, ph=0.01)]
    assert decisao_grupo(g)[0] == 'executar com aviso onde não há veto', decisao_grupo(g)
    # §3: estação com 0,1 × o esperado entre 5 vizinhas coerentes sai; estação boa cercada de 3 ruins volta
    est = {}
    for i in range(6):
        est[f'b{i}'] = dict(e=1000, s17=1000, s18=1000, meses=10, lat=-25 + 0.1 * i, lon=-50, regiao='Sul',
                            fonte='a', marcada7=False, x=0.0)
    est['ruim'] = dict(e=50, s17=1000, s18=1000, meses=10, lat=-25.05, lon=-50.05, regiao='Sul', fonte='a',
                       marcada7=False, x=math.log(1000 / 50))
    fora, _ = qc_iterativo(est)
    assert [c for c, *_ in fora] == ['ruim'], fora
    est2 = {'boa': dict(e=1000, s17=1000, s18=1000, meses=10, lat=-20, lon=-45, regiao='Sudeste', fonte='a',
                        marcada7=True, x=0.0)}
    for i in range(3):
        est2[f'r{i}'] = dict(e=100, s17=1000, s18=1000, meses=10, lat=-20 + 0.1 * (i + 1), lon=-45, regiao='Sudeste',
                             fonte='a', marcada7=False, x=math.log(10))
    for i in range(4):
        est2[f'n{i}'] = dict(e=1000, s17=1000, s18=1000, meses=10, lat=-20 - 0.1 * (i + 1), lon=-45,
                             regiao='Sudeste', fonte='a', marcada7=False, x=0.0)
    fora2, _ = qc_iterativo(est2)
    assert 'boa' not in {c for c, *_ in fora2} and {f'r{i}' for i in range(3)} <= {c for c, *_ in fora2}, fora2
    sinteticos_emenda1()
    sinteticos_emendas_5_6()
    sinteticos_emenda7()
    print('D38: testes sintéticos ok', flush=True)


def sinteticos_emenda1():
    """Um teste para cada item da emenda 1 (09/12/2026) do protocolo."""
    import tempfile
    # item 1: margens do D37 onde o §1.2 não tinha (3 pontos: R95p, Rx1day, p99; 0,02: ETS e r das anomalias)
    for m, v in (('erro do R95p %', 3.0), ('erro do Rx1day %', 3.0), ('erro do p99 %', 3.0), ('ETS ≥ 1 mm', 0.02),
                 ('ETS ≥ 10 mm', 0.02), ('ETS ≥ 20 mm', 0.02), ('ETS ≥ 50 mm', 0.02), ('r das anomalias', 0.02)):
        assert margem(m, 1.0) == v, m
    assert classificar('erro do p99 %', 10, 4, 1, 6, 50) == 'veto'            # menor é melhor: +4 pontos > 3
    assert classificar('erro do p99 %', 10, -4, -5, -3, 50) == 'melhora'
    assert classificar('ETS ≥ 10 mm', 0.30, -0.05, -0.08, -0.02, 50) == 'veto'  # maior é melhor: −0,05 > 0,02 na direção ruim
    assert classificar('ETS ≥ 10 mm', 0.30, 0.05, 0.02, 0.08, 50) == 'melhora'
    assert classificar('r das anomalias', 0.5, -0.05, -0.08, -0.03, 50) == 'veto'
    # item 2: margem única da umidade do solo 0,005 m³/m³ (|viés| e ubRMSE); com 0,01 esta linha seria 'aviso'/'neutra'
    assert margem('|viés| (unidade)', 0.06) == 0.005 and margem('ubRMSE', 0.06) == 0.005
    assert classificar('|viés| (unidade)', 0.06, 0.007, 0.004, 0.010, 50) == 'veto'
    assert classificar('ubRMSE', 0.06, 0.007, 0.004, 0.010, 50) == 'veto'
    # itens 3, 5 e 6, de ponta a ponta com quadros sintéticos em pasta temporária (nada do repositório é lido ou gravado)
    cab = 'teste,periodo,estrato,valor,n,blocos,metrica,atual,v2,mudanca,ic_lo,ic_hi,p,p_holm,situacao\n'
    cabl = 'teste,estrato,valor,n,blocos,metrica,atual,v2,mudanca,ic_lo,ic_hi,p,p_holm,situacao\n'

    def lin(t, per, est, val, n, met, a, v, lo, hi, ph, loc=False):
        pre = f'{t},' if loc else f'{t},{per},'
        return f'{pre}{est},{val},{n},5,{met},{a},{v},{v - a},{lo},{hi},0.01,{ph},x\n'
    tmp = tempfile.mkdtemp()
    qd = os.path.join(tmp, 'pesquisa', 'resultados_d37')
    os.makedirs(qd)
    u = '|viés| (unidade)'
    # fonte A (LOCAL): U1 2026, Norte piora 0,006 (> 0,005): veto; clima 'úmido' com 8 unidades: pequeno
    open(os.path.join(qd, 'LOCAL_quadro.csv'), 'w', encoding='utf-8').write(
        cabl + lin('U1', '', 'Brasil', 'Brasil', 50, u, 0.06, 0.05, -0.015, -0.005, 0.01, True) +
        lin('U1', '', 'região', 'Norte', 30, u, 0.06, 0.066, 0.004, 0.008, 0.01, True))
    # fonte B (U novo): mesmo teste e período, Norte piora só 0,004: sem veto na margem cheia, veto com a margem × 0,5
    open(os.path.join(qd, 'U_quadro.csv'), 'w', encoding='utf-8').write(
        cab + lin('U1', '2026', 'Brasil', 'Brasil', 50, u, 0.06, 0.05, -0.015, -0.005, 0.01) +
        lin('U1', '2026', 'região', 'Norte', 30, u, 0.06, 0.064, 0.003, 0.005, 0.01) +
        lin('U1', '2026', 'clima', 'úmido', 8, u, 0.06, 0.09, 0.02, 0.04, 0.01) +
        lin('U1', '2026', 'região', 'Sul', 6, u, 0.06, 0.09, 0.02, 0.04, 0.01))
    # evapotranspiração real (emenda 2), nos períodos reais dos quadros: T2 1961–1979 (sem T4/T5a), T3 1981–2000 e 2001–2018
    vb = '|viés| %'
    open(os.path.join(qd, 'HIST_quadro.csv'), 'w', encoding='utf-8').write(
        cab + lin('T2', '1961–1979', 'Brasil', 'Brasil', 100, vb, 10, 7, -4, -2, 0.01) +
        lin('T3', '1981–2000', 'Brasil', 'Brasil', 100, vb, 10, 7, -4, -2, 0.01) +
        lin('T3', '2001–2018', 'Brasil', 'Brasil', 100, vb, 10, 7, -4, -2, 0.01))
    # T4 GLEAM 1981–2000: veto no Brasil (KGE) com o balanço em melhora: a decisão conjunta não pode sair 'executar'
    # T4 MOD16 2001–2018: Brasil ok, mas a região Norte tem veto: o estrato vetado chega à decisão conjunta
    open(os.path.join(qd, 'T4_quadro.csv'), 'w', encoding='utf-8').write(
        cab + lin('T4 GLEAM (CAMELS-BR)', '1981–2000', 'Brasil', 'Brasil', 100, 'KGE', 0.45, -0.55, -1.2, -0.8, 0.01) +
        lin('T4 MOD16', '2001–2018', 'Brasil', 'Brasil', 100, 'KGE', 0.45, 0.50, 0.0, 0.1, 0.3) +
        lin('T4 MOD16', '2001–2018', 'região', 'Norte', 30, 'KGE', 0.4, -0.3, -0.9, -0.5, 0.01))
    # T5a 2001–2018: aviso no Brasil (só aviso, não muda a decisão); T5b com veto no Brasil não entra na conta (item g)
    open(os.path.join(qd, 'T5_quadro.csv'), 'w', encoding='utf-8').write(
        cab + lin('T5a', '2001–2018', 'Brasil', 'Brasil', 100, vb, 10, 14, -1, 8, 0.3) +
        lin('T5b r: Et → Eb', '2001–2018', 'Brasil', 'Brasil', 100, 'KGE', 0.45, -0.55, -1.2, -0.8, 0.01))
    g_ant = globals()['RAIZ'], globals()['SAI'], globals()['rastro']
    try:
        globals()['RAIZ'], globals()['SAI'] = tmp, os.path.join(tmp, 'saida')
        globals()['rastro'] = lambda: None
        grupos = agrupar(ler_quadros()[0])
        assert len([k for k in grupos if k[1] == 'U1' and k[2] == '2026']) == 2, list(grupos)   # item 3: fontes separadas
        quadro()
        md = open(os.path.join(tmp, 'saida', 'NAO_INFERIORIDADE.md'), encoding='utf-8').read()
    finally:
        globals()['RAIZ'], globals()['SAI'], globals()['rastro'] = g_ant
    assert 'LOCAL_quadro.csv' in md and 'U_quadro.csv' in md
    assert 'lista de vetos muda (× 0,5: entra Norte (|viés| (unidade)); sai —)' in md, md      # item 5: a lista, não o rótulo
    assert 'úmido (n = 8): clima pequeno: segue o Brasil' in md                                # item 4 e emenda 3: aviso e regra
    assert 'Sul (n = 6): região pequena: segue o clima de cada pixel' in md and 'região segue o clima de cada pixel; clima segue o Brasil' in md
    assert 'Decisão por variável × período' in md                                              # emenda 2
    sec = md.split('## Decisão por variável × período')[1].split('\n## ')[0]   # [12/12] só a seção da emenda 2
    ds = {}
    for r in sec.splitlines():
        c = [x.strip() for x in r.strip('|').split('|')]
        if c[0] == 'evapotranspiração real':
            ds[c[1]] = c
    assert 'umidade' not in sec and 'T5b' not in sec and 'U1' not in sec, sec         # item g: U antigo × novo, T5b fora
    assert set(ds) == {'1961–1979', '1981–2000', '2001–2018'}, ds
    assert ds['1961–1979'][3] == '**executar**' and 'sem T4/T5a' in ds['1961–1979'][5], ds['1961–1979']      # item f
    assert ds['1981–2000'][3].startswith('**tratar individualmente (veto no Brasil em T4 GLEAM'), ds['1981–2000']  # item c
    assert ds['2001–2018'][3] == '**executar onde não há veto**', ds['2001–2018']                            # itens d e e
    assert 'Norte (KGE)' in ds['2001–2018'][4] and 'T5a: aviso' in ds['2001–2018'][5], ds['2001–2018']
    assert '+0.006 m³/m³' in md and '0.060 m³/m³' in md                                        # item 6: valor e diferença, com unidade
    assert '-3.000 pontos' in md and '10.000%' in md                                          # item 6: % → pontos
    for proibida in ('chuva', 'Tmax', 'Tmin'):
        assert proibida not in md, proibida
    # item 4: o estrato pequeno não veta sozinho
    g = [dict(estrato='Brasil', valor='Brasil', metrica='|viés| %', atual=10, v2=7, mud=-3, lo=-4, hi=-2, n=100, ph=0.01),
         dict(estrato='clima', valor='úmido', metrica='|viés| %', atual=10, v2=20, mud=10, lo=5, hi=15, n=8, ph=0.001)]
    assert decisao_grupo(g)[0] == 'executar' and decisao_grupo(g)[2] == []
    assert estratos_pequenos(g) == ['úmido (n = 8): clima pequeno: segue o Brasil']
    g.append(dict(estrato='região', valor='Sul', metrica='|viés| %', atual=10, v2=20, mud=10, lo=5, hi=15, n=6, ph=0.001))
    assert estratos_pequenos(g)[0] == 'Sul (n = 6): região pequena: segue o clima de cada pixel'
    assert decisao_grupo(g) == decisao_grupo(g[:2])                    # emenda 3, item d: nenhuma lista de vetos muda
    t2 = dict(teste='T2', decisao='executar', vetados=[], classes=[('|viés| %', 'melhora')])
    t4 = dict(teste='T4 GLEAM', decisao='tratar individualmente', vetados=[], classes=[('KGE', 'veto')])
    assert consolidar([t2, t4])[0].startswith('tratar individualmente') and consolidar([t2])[0] == 'executar'
    assert familia('T5b r: Et → Eb') is None and familia('U1') is None and familia('P1') is None
    assert familia('T5a') == familia('T2') == familia('T4 MOD16') == familia('T1') == 'evapotranspiração real'
    assert unidade('U1', '|viés| (unidade)') == 'm³/m³' and unidade('P1', 'MAE') == 'mm/dia' and unidade('B5', 'KGE') == ''



def sinteticos_emendas_5_6():
    """[12/12/2026] Um teste para cada item da correção: emenda 5, item 1 (lista fixa; estações como aviso; quadro de 11/12
    guardado), emenda 1, item 1 (detecção e alarme falso) e emenda 6 (Brasil pequeno; sem dado; alcance do P1 e de 2026)."""
    import tempfile
    # emenda 5, item 1.1: lista fixa
    assert decide('LOCAL_quadro.csv', 'B1') and not decide('LOCAL_quadro.csv', 'U1')
    assert decide('HIST_quadro.csv', 'T3') and not decide('HIST_quadro.csv', 'U2')
    assert decide('U_quadro.csv', 'U2') and not decide('U_quadro.csv', 'U2b')
    assert decide('T5_quadro.csv', 'T5a') and not decide('T5_quadro.csv', 'T5b r: Et → Eb')
    assert decide('T4_quadro.csv', 'T4 MGB (CAMELS-BR)') and decide('B5_quadro.csv', 'B5 S0→S1')
    assert not decide('OUTRO_quadro.csv', 'P1')
    assert base_estacao('2000–2012 · DJF') == ('2000–2012', 'DJF') and base_estacao('2026') == ('2026', None)
    assert periodo_local('B5 atual→S0') == '2001–2018' and periodo_local('B1') == '2019–2025'
    # emenda 1, item 1: detecção (maior é melhor) e alarme falso (menor é melhor), 3 pontos
    assert margem('detecção ≥ 1 mm %', 90) == 3.0 and margem('alarme falso ≥ 1 mm %', 12) == 3.0
    assert classificar('detecção ≥ 1 mm %', 90, -4, -5, -3, 50) == 'veto'
    assert classificar('detecção ≥ 1 mm %', 90, 4, 3, 5, 50) == 'melhora'
    assert classificar('alarme falso ≥ 1 mm %', 12, 4, 1, 6, 50) == 'veto'
    assert classificar('alarme falso ≥ 1 mm %', 12, -2, -3, -1, 50) == 'melhora'
    # rótulos e unidade
    assert unidade('T1', 'MAE') == 'mm/ano' and variavel('T5a') == 'evapotranspiração real × GLEAM (T5a)'
    assert variavel('T5b r: Et → Eb').startswith('transpiração')
    # emenda 6, item 1: Brasil com menos de 10 unidades
    g = [dict(estrato='Brasil', valor='Brasil', metrica='|viés| %', atual=20, v2=8, mud=-12, lo=-19, hi=-1, n=5, ph=0.01)]
    assert decisao_grupo(g)[0] == 'sem decisão (amostra pequena no Brasil, n = 5)', decisao_grupo(g)
    # de ponta a ponta, em pasta temporária
    cab = 'teste,periodo,estrato,valor,n,blocos,metrica,atual,v2,mudanca,ic_lo,ic_hi,p,p_holm,situacao\n'

    def lin(t, per, est, val, n, met, a, v, lo, hi, ph):
        return f'{t},{per},{est},{val},{n},5,{met},{a},{v},{v - a},{lo},{hi},0.01,{ph},x\n'

    def vazia(t, per, est, val, met):
        return f'{t},{per},{est},{val},0,0,{met},,,,,,,,x\n'
    tmp = tempfile.mkdtemp()
    qd = os.path.join(tmp, 'pesquisa', 'resultados_d37')
    os.makedirs(qd)
    vb = '|viés| %'
    open(os.path.join(qd, 'P2A_quadro.csv'), 'w', encoding='utf-8').write(
        cab + lin('P2A', '2026', 'Brasil', 'Brasil', 5, vb, 20, 8, -19, -1, 0.01) +
        lin('P2A', '2026 · DJF', 'Brasil', 'Brasil', 50, vb, 20, 18, -3, -1, 0.01) +
        lin('P2A', '2026 · DJF', 'região', 'Nordeste', 30, vb, 20, 26, 2, 9, 0.01) +
        vazia('P2A', '2026 · DJF', 'região', 'Norte', vb) +
        vazia('P2A', '2026 · SON', 'Brasil', 'Brasil', vb) + vazia('P2A', '2026 · SON', 'região', 'Norte', vb) +
        lin('P2A', '1961–2025', 'Brasil', 'Brasil', 200, vb, 3, 2, -1.5, -0.5, 0.01) +
        lin('P2A', '1961–2025', 'Brasil', 'Brasil', 200, 'detecção ≥ 1 mm %', 95, 94, -1.5, -0.5, 0.01) +
        lin('P2A', '1961–2025', 'região', 'Sul', 40, 'detecção ≥ 1 mm %', 95, 90, -7, -3, 0.01))
    open(os.path.join(qd, 'P1_quadro.csv'), 'w', encoding='utf-8').write(
        cab + lin('P1', '2000–2012', 'Brasil', 'Brasil', 100, vb, 10, 8, -3, -1, 0.01) +
        lin('P1', '2000–2026', 'Brasil', 'Brasil', 100, vb, 10, 8, -3, -1, 0.01) +
        lin('P1', '2013–2025 · JJA', 'região', 'Norte', 30, vb, 10, 15, 2, 8, 0.01))    # estação sem caso anual
    open(os.path.join(qd, 'P2_quadro.csv'), 'w', encoding='utf-8').write(
        cab + vazia('P2', '2026', 'Brasil', 'Brasil', vb) + vazia('P2', '2026', 'região', 'Sul', vb))   # anual sem dado
    open(os.path.join(qd, 'U_quadro.csv'), 'w', encoding='utf-8').write(
        cab + lin('U2b', '2024–2025', 'Brasil', 'Brasil', 50, '|viés| (unidade)', 0.06, 0.05, -0.015, -0.005, 0.01))
    sai = os.path.join(tmp, 'saida')
    os.makedirs(sai)
    open(os.path.join(sai, 'NAO_INFERIORIDADE.md'), 'w', encoding='utf-8').write(
        '# D38 §1: decisões pela não inferioridade, sobre os quadros do D37 (11/12/2026 03:16, Brasília)\nantigo\n')
    open(os.path.join(sai, 'nao_inferioridade.csv'), 'w', encoding='utf-8').write('antigo\n')
    g_ant = globals()['RAIZ'], globals()['SAI'], globals()['rastro']
    try:
        globals()['RAIZ'], globals()['SAI'] = tmp, sai
        globals()['rastro'] = lambda: None
        quadro()
        md = open(os.path.join(sai, 'NAO_INFERIORIDADE.md'), encoding='utf-8').read()
        open(os.path.join(sai, 'NAO_INFERIORIDADE.md'), 'w', encoding='utf-8').write(
            '# D38 §1: decisões pela não inferioridade, sobre os quadros do D37 (11/12/2026 09:00, Brasília)\nnovo\n')
        quadro()                                               # segunda rodada: a cópia de 11/12 não pode mudar
        rows = list(csv.DictReader(open(os.path.join(sai, 'nao_inferioridade.csv'), encoding='utf-8')))
    finally:
        globals()['RAIZ'], globals()['SAI'], globals()['rastro'] = g_ant
    assert open(os.path.join(sai, 'NAO_INFERIORIDADE_2026-12-11.md'), encoding='utf-8').read().endswith('antigo\n')
    assert open(os.path.join(sai, 'nao_inferioridade_2026-12-11.csv'), encoding='utf-8').read() == 'antigo\n'
    dec = {(r['teste'], r['periodo']): r for r in rows}
    assert set(dec) == {('P2A', '2026'), ('P2A', '1961–2025'), ('P1', '2000–2012'), ('P1', '2000–2026'),
                        ('P2', '2026')}, set(dec)
    assert dec[('P2', '2026')]['decisao'] == 'sem dado' and dec[('P2', '2026')]['linhas_sem_dado'] == '2'
    assert dec[('P2', '2026')]['alcance'].startswith('releitura de 2026')
    assert '## Avisos de estação do ano sem caso anual no mesmo quadro' in md
    assert '- P1_quadro.csv · P1 · 2013–2025: JJA:' in md
    assert '| P2A_quadro.csv | P2A | 2026 · DJF | executar onde não há veto | Nordeste (|viés| %) | 1 |' in md
    r = dec[('P2A', '2026')]
    assert r['decisao'] == 'sem decisão (amostra pequena no Brasil, n = 5)', r                       # emenda 6, item 1
    assert 'DJF: executar onde não há veto (vetos: Nordeste (|viés| %))' in r['avisos_estacao'], r   # emenda 5, item 1.3
    assert 'SON: sem dado (2 linhas vazias)' in r['avisos_estacao'], r                                # emenda 6, item 2
    assert r['alcance'].startswith('releitura de 2026'), r                                            # emenda 6, item 4
    r = dec[('P2A', '1961–2025')]
    assert r['decisao'] == 'executar onde não há veto' and r['vetados'] == 'Sul (detecção ≥ 1 mm %)', r   # emenda 1, item 1
    assert dec[('P1', '2000–2012')]['alcance'].startswith('só 2026 e previsão')                         # emenda 6, item 3
    assert dec[('P1', '2000–2026')]['decisao'] == 'só leitura (pela regra daria: executar)'
    assert '| U_quadro.csv | U2b | 2024–2025 | executar |' in md                                       # emenda 5, item 1.1
    assert 'Linhas sem dado (n = 0 ou números vazios), fora da conta: 5 no total.' in md
    assert unidade('T5b r: Et → Eb', 'MAE') == 'mm/mês' and unidade('T5a', 'MAE') == 'mm/ano'

def sinteticos_emenda7():
    """[12/12/2026] Emenda 7: o MGB (2001–2014) entra no período 2001–2018 do balanço, com os anos cobertos à vista e o
    aviso; os vetos dele somam na decisão conjunta; quadro sem a coluna anos_cobertos continua lido ('—')."""
    import tempfile
    g = [dict(anos='2001–2014'), dict(anos='2001–2014')]
    assert anos_cobertos(g, '2001–2018') == ('2001–2014', 'referência cobre só 2001–2014 do período')
    assert anos_cobertos([dict(anos='2001–2018')], '2001–2018') == ('2001–2018', '')
    assert anos_cobertos([dict(anos='')], '2001–2018') == ('—', '') and anos_cobertos([{}], '1981–2000') == ('—', '')
    t3 = dict(teste='T3', decisao='executar', vetados=[], classes=[('|viés| %', 'melhora')])
    mgb = dict(teste='T4 MGB (CAMELS-BR)', decisao='executar onde não há veto', vetados=['Sul (KGE)'],
               classes=[('|viés| %', 'melhora')], aviso_cob='referência cobre só 2001–2014 do período')
    d, vet, av = consolidar([t3, mgb])
    assert d == 'executar onde não há veto' and vet == ['Sul (KGE)'], (d, vet)
    assert 'T4 MGB (CAMELS-BR): referência cobre só 2001–2014 do período' in av, av
    assert consolidar([t3, dict(mgb, classes=[('KGE', 'veto')])])[0].startswith('tratar individualmente (veto no Brasil em T4 MGB')
    cab = 'teste,periodo,estrato,valor,n,blocos,metrica,atual,v2,mudanca,ic_lo,ic_hi,p,p_holm,situacao\n'
    cab4 = cab.rstrip('\n') + ',anos_cobertos\n'

    def lin(t, per, est, val, n, met, a, v, lo, hi, ph):
        return f'{t},{per},{est},{val},{n},5,{met},{a},{v},{v - a},{lo},{hi},0.01,{ph},x\n'
    tmp = tempfile.mkdtemp()
    qd = os.path.join(tmp, 'pesquisa', 'resultados_d37')
    os.makedirs(qd)
    vb = '|viés| %'
    open(os.path.join(qd, 'HIST_quadro.csv'), 'w', encoding='utf-8').write(
        cab + lin('T3', '1981–2000', 'Brasil', 'Brasil', 100, vb, 10, 7, -4, -2, 0.01) +
        lin('T3', '2001–2018', 'Brasil', 'Brasil', 100, vb, 10, 7, -4, -2, 0.01))
    open(os.path.join(qd, 'T4_quadro.csv'), 'w', encoding='utf-8').write(
        cab4 + lin('T4 GLEAM (CAMELS-BR)', '2001–2018', 'Brasil', 'Brasil', 100, vb, 6, 5, -2, -0.5, 0.01).rstrip('\n') + ',2001–2018\n' +
        lin('T4 MGB (CAMELS-BR)', '1981–2000', 'Brasil', 'Brasil', 100, vb, 6, 5, -2, -0.5, 0.01).rstrip('\n') + ',1981–2000\n' +
        lin('T4 MGB (CAMELS-BR)', '2001–2018', 'Brasil', 'Brasil', 100, vb, 6, 5, -2, -0.5, 0.01).rstrip('\n') + ',2001–2014\n' +
        lin('T4 MGB (CAMELS-BR)', '2001–2018', 'região', 'Sul', 40, 'KGE', 0.5, 0.2, -0.4, -0.2, 0.01).rstrip('\n') + ',2001–2014\n')
    open(os.path.join(qd, 'T5_quadro.csv'), 'w', encoding='utf-8').write(       # sem a coluna nova: continua lido
        cab + lin('T5a', '2001–2018', 'Brasil', 'Brasil', 100, vb, 10, 8, -3, -1, 0.01))
    sai = os.path.join(tmp, 'saida')
    os.makedirs(sai)
    g_ant = globals()['RAIZ'], globals()['SAI'], globals()['rastro']
    try:
        globals()['RAIZ'], globals()['SAI'] = tmp, sai
        globals()['rastro'] = lambda: None
        quadro()
        md = open(os.path.join(sai, 'NAO_INFERIORIDADE.md'), encoding='utf-8').read()
        rows = list(csv.DictReader(open(os.path.join(sai, 'nao_inferioridade.csv'), encoding='utf-8')))
    finally:
        globals()['RAIZ'], globals()['SAI'], globals()['rastro'] = g_ant
    dec = {(r['teste'], r['periodo']): r for r in rows}
    r = dec[('T4 MGB (CAMELS-BR)', '2001–2018')]
    assert r['anos_cobertos'] == '2001–2014' and r['aviso_cobertura'] == 'referência cobre só 2001–2014 do período', r
    assert r['decisao'] == 'executar onde não há veto' and r['vetados'] == 'Sul (KGE)', r
    assert dec[('T4 MGB (CAMELS-BR)', '1981–2000')]['aviso_cobertura'] == ''
    assert dec[('T5a', '2001–2018')]['anos_cobertos'] == '' and dec[('T3', '2001–2018')]['anos_cobertos'] == ''
    assert '| 2001–2014 (referência cobre só 2001–2014 do período) |' in md
    sec = md.split('## Decisão por variável × período')[1].split('\n## ')[0]
    lin18 = next(x for x in sec.splitlines() if '| 2001–2018 |' in x)
    assert 'T4 MGB (CAMELS-BR)' in lin18 and 'T4 GLEAM (CAMELS-BR)' in lin18 and 'T5a' in lin18 and 'T3' in lin18, lin18
    assert '**executar onde não há veto**' in lin18 and 'Sul (KGE)' in lin18, lin18
    assert 'T4 MGB (CAMELS-BR): referência cobre só 2001–2014 do período' in lin18, lin18
    assert all(not (x.startswith('| evapotranspiração real | 2001–2014')) for x in sec.splitlines()), sec
    assert variavel('T4 MGB (CAMELS-BR)') == 'evapotranspiração real × modelos (GLEAM, MOD16, MGB)'
    print('D38 sintético da emenda 7: ok (MGB no período do balanço, anos cobertos e aviso)', flush=True)


if __name__ == '__main__':
    sinteticos()
    if os.environ.get('D38_SINTETICO') == '1':
        sys.exit(0)
    modo = sys.argv[1] if len(sys.argv) > 1 else 'quadro'
    {'quadro': quadro, 'qc': qc}[modo]()
