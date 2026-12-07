# D38 (07/12/2026): decisões pela regra de não inferioridade, registro dos degraus das referências e controle de
# qualidade (QC) das estações. Protocolo: pesquisa/PROTOCOLO_D38_TRATAMENTOS.md (regras fixadas ANTES de rodar).
# Pedido do responsável em 07/12/2026 ~03h20: "Execute a melhor decisão possível, sempre fazendo testes, simulações e
# etc e pedir a minha aprovação para gravar ... rodando no GitHub". SÓ LÊ arquivos do repositório; não usa o Earth
# Engine; não grava nada fora de pesquisa/resultados_d38/.
#     python pesquisa/sab_v2/d38.py quadro     (§1 e §2: não inferioridade nos quadros do D37 + degraus das referências)
#     python pesquisa/sab_v2/d38.py qc         (§3: QC iterativo das estações, V1.7 → V1.8 com e sem as reprovadas)
#     D38_SINTETICO=1 python pesquisa/sab_v2/d38.py   (só os testes sintéticos)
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
MARGEM_ABS = {'|viés| %': 3.0, 'KGE': 0.05, 'NSE': 0.05, 'r': 0.02, 'ubRMSE': 0.005, '|viés| (unidade)': 0.01}
MARGEM_REL = {'MAE': 0.05, 'RMSE': 0.05}            # fração do valor atual
MENOR_MELHOR = {'|viés| %', '|viés| (unidade)', 'MAE', 'RMSE', 'ubRMSE'}
VARIAVEL = {'B': 'escoamento total', 'T1': 'evapotranspiração real', 'T2': 'evapotranspiração real',
            'T3': 'evapotranspiração real', 'T4': 'evapotranspiração real × modelos (GLEAM, MOD16)',
            'U': 'umidade do solo 0–5 cm'}
PERIODO_LOCAL = {'B1': '2019–2025', 'B2': '1961–1979', 'T1': '2020–2025', 'U1': '2026'}
N_MIN = 10                                          # D35 emenda 1, item D (estrato pequeno)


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
    ficam de fora (antes derrubavam a leitura)."""
    linhas = []
    for f in sorted(glob.glob(os.path.join(RAIZ, 'pesquisa', 'resultados_d37', '*_quadro.csv'))):
        for x in csv.DictReader(open(f, encoding='utf-8-sig')):
            nums = {k: _num(x.get(c)) for k, c in (('atual', 'atual'), ('v2', 'v2'), ('mud', 'mudanca'), ('lo', 'ic_lo'),
                                                   ('hi', 'ic_hi'), ('ph', 'p_holm'))}
            n = _num(x.get('n'))
            if not (n > 0) or any(v != v for k, v in nums.items() if k != 'ph'):
                continue
            if nums['ph'] != nums['ph']:
                nums['ph'] = 1.0
            per = x.get('periodo') or PERIODO_LOCAL.get(x['teste'], '—')
            pbh = _num(x.get('p_bh'))
            est = x['estrato'].split(' · ')[0]       # 'Brasil · DJF' no período '2000–2012 · DJF' (estação do ano)
            linhas.append(dict(fonte=os.path.basename(f), teste=x['teste'], periodo=per, estrato=est,
                               valor=x['valor'], n=int(n), metrica=x['metrica'], d37=x['situacao'],
                               pbh=pbh if pbh == pbh else nums['ph'], **nums))
    return linhas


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
    else:
        d = 'tratar individualmente'
    motivo = f"{pm}: {p['atual']:.3f} → {p['v2']:.3f} ({p['mud']:+.3f}; IC {p['lo']:+.3f} a {p['hi']:+.3f}; p Holm {p['ph']:.3f}) = {cp}"
    if veto_br:
        motivo += f"; Brasil com veto em {', '.join(veto_br)}"
    return d, motivo, vetados


def quadro():
    os.makedirs(SAI, exist_ok=True)
    L = ler_quadros()
    grupos = {}
    for x in L:
        grupos.setdefault((x['teste'], x['periodo']), []).append(x)
    agora = datetime.now(BRT)
    md = [f'# D38 §1: decisões pela não inferioridade, sobre os quadros do D37 ({agora:%d/%m/%Y %H:%M}, Brasília)', '',
          'Regras: `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`, §1 (fixadas antes de rodar). Só lê os quadros '
          '`pesquisa/resultados_d37/*_quadro.csv`; os números são os do D37 (bootstrap por blocos de 2°, Holm). '
          'Margens: |viés| 3 pontos; KGE e NSE 0,05; r 0,02; ubRMSE 0,005 m³/m³; |viés| da umidade 0,01 m³/m³; MAE e '
          'RMSE 5% do valor atual. Sensibilidade: margens × 0,5 e × 2 e, pela emenda 12 do D37, o p de Benjamini e '
          'Hochberg no lugar do Holm (só informação; a decisão é a da margem do protocolo com Holm).', '',
          '## Decisão por teste e período', '',
          '| Variável | Teste | Período | Decisão (margem do protocolo) | Margem × 0,5 | Margem × 2 | Com BH (leitura) | Métrica principal no Brasil | Estratos com veto (tratamento individual) |',
          '|---|---|---|---|---|---|---|---|---|']
    linhas_csv = []
    for (t, per), g in grupos.items():
        d, mot, vet = decisao_grupo(g)
        d05 = decisao_grupo(g, 0.5)[0]
        d2 = decisao_grupo(g, 2.0)[0]
        dbh = decisao_grupo(g, 1.0, 'pbh')[0]
        marca = '' if d == d05 == d2 else ' ⚠️ depende da margem'
        if dbh != d:
            marca += ' ⚠️ muda com BH'
        md.append(f'| {variavel(t)} | {t} | {per} | **{d}**{marca} | {d05} | {d2} | {dbh} | {mot} | {"; ".join(vet) or "—"} |')
        linhas_csv.append(dict(variavel=variavel(t), teste=t, periodo=per, decisao=d, decisao_m05=d05, decisao_m2=d2,
                               decisao_bh=dbh, principal=mot, vetados='; '.join(vet)))
    md += ['', '## Todas as linhas (classe pela regra do D38 ao lado da situação do D37)', '',
           '| Teste | Período | Estrato | Valor | n | Métrica | Atual | SAB_V2 | Mudança (IC 95%) | p Holm | D37 | D38 |',
           '|---|---|---|---|---|---|---|---|---|---|---|---|']
    for x in L:
        c = classificar(x['metrica'], x['atual'], x['mud'], x['lo'], x['hi'], x['n'], 1.0, x['ph'])
        md.append(f"| {x['teste']} | {x['periodo']} | {x['estrato']} | {x['valor']} | {x['n']} | {x['metrica']} | "
                  f"{x['atual']:.3f} | {x['v2']:.3f} | {x['mud']:+.3f} ({x['lo']:+.3f} a {x['hi']:+.3f}) | {x['ph']:.3f} | {x['d37']} | {c} |")
    md += ['', 'Classes: **melhora** (IC inteiro do lado bom e p de Holm < 0,05); **nao_inferior** (estimativa do lado bom e limite do IC '
           'abaixo da margem; o IC é o de 95% do D37, sem ajuste de Holm); **neutro_pior** (estimativa do lado ruim sem passar a margem, ou IC largo); **aviso** '
           '(piora estimada acima da margem, IC cruza o zero); **veto** (piora acima da margem com IC inteiro do lado '
           'ruim e p de Holm < 0,05); **pequeno** (< 10 unidades: segue a classe de clima, D35 emenda 1 item D).']
    open(os.path.join(SAI, 'NAO_INFERIORIDADE.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    with open(os.path.join(SAI, 'nao_inferioridade.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(linhas_csv[0]))
        w.writeheader()
        w.writerows(linhas_csv)
    rastro()
    print(f'✅ D38 §1: {len(grupos)} testes × período; resultado em pesquisa/resultados_d38/NAO_INFERIORIDADE.md', flush=True)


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
    print('D38: testes sintéticos ok', flush=True)


if __name__ == '__main__':
    sinteticos()
    if os.environ.get('D38_SINTETICO') == '1':
        sys.exit(0)
    modo = sys.argv[1] if len(sys.argv) > 1 else 'quadro'
    {'quadro': quadro, 'qc': qc}[modo]()
