# Auditoria do D38 §1 (12/12/2026): reclassificação INDEPENDENTE dos quadros do D37, sem importar o d38.py.
# Só lê arquivos do clone; escreve só em /mnt/project-files/sab_auditoria_d38_s1/. Não é teste novo: relê os mesmos quadros.
#   python3 -I reclassificar.py <clone>
import csv
import glob
import json
import os
import sys

CLONE = sys.argv[1]
SAI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Q = os.path.join(CLONE, 'pesquisa', 'resultados_d37')

# margens: D35 e1/e2/e7/e8 + D38 §1.2 + D38 emenda 1 (as do D37) — igual ao d38.py, mais POD/FAR do D37 (d37_aprovacao.py:39-46)
M_ABS = {'|viés| %': 3.0, 'KGE': 0.05, 'NSE': 0.05, 'r': 0.02, 'ubRMSE': 0.005, '|viés| (unidade)': 0.005,
         'erro do R95p %': 3.0, 'erro do Rx1day %': 3.0, 'erro do p99 %': 3.0, 'ETS ≥ 1 mm': 0.02, 'ETS ≥ 10 mm': 0.02,
         'ETS ≥ 20 mm': 0.02, 'ETS ≥ 50 mm': 0.02, 'r das anomalias': 0.02}
M_POD_FAR = {'detecção ≥ 1 mm %': 3.0, 'alarme falso ≥ 1 mm %': 3.0}
M_REL = {'MAE': 0.05, 'RMSE': 0.05}
MENOR = {'|viés| %', '|viés| (unidade)', 'MAE', 'RMSE', 'ubRMSE', 'erro do R95p %', 'erro do Rx1day %', 'erro do p99 %',
         'alarme falso ≥ 1 mm %'}
PER_LOCAL = {'B1': '2019–2025', 'B2': '1961–1979', 'T1': '2020–2025', 'U1': '2026'}
FORA_LISTA = {('U_quadro.csv', 'U2b'), ('HIST_quadro.csv', 'U2'), ('LOCAL_quadro.csv', 'U1')}  # emenda 5 §1.1 (+ T5b)


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return float('nan')


def ler():
    L, fora = [], []
    for f in sorted(glob.glob(os.path.join(Q, '*_quadro.csv'))):
        fn = os.path.basename(f)
        for x in csv.DictReader(open(f, encoding='utf-8-sig')):
            r = dict(fonte=fn, teste=x['teste'], periodo=x.get('periodo') or PER_LOCAL.get(x['teste'], '—'),
                     estrato_bruto=x['estrato'], estrato=x['estrato'].split(' · ')[0], valor=x['valor'], n=num(x.get('n')),
                     metrica=x['metrica'], atual=num(x['atual']), v2=num(x['v2']), mud=num(x['mudanca']),
                     lo=num(x['ic_lo']), hi=num(x['ic_hi']), ph=num(x.get('p_holm')), d37=x['situacao'],
                     blocos=x.get('blocos', ''))
            if r['ph'] != r['ph']:
                r['ph'] = 1.0
            ok = r['n'] > 0 and all(r[k] == r[k] for k in ('atual', 'v2', 'mud', 'lo', 'hi'))
            (L if ok else fora).append(r)
    return L, fora


def margem(m, atual, podfar, fator=1.0, solo=0.005):
    if m in ('ubRMSE', '|viés| (unidade)'):
        return solo * fator
    if m in M_ABS:
        return M_ABS[m] * fator
    if podfar and m in M_POD_FAR:
        return M_POD_FAR[m] * fator
    if m in M_REL:
        return abs(atual) * M_REL[m] * fator
    return None


def classe(r, podfar=False, fator=1.0, solo=0.005):
    m = margem(r['metrica'], r['atual'], podfar, fator, solo)
    if m is None:
        return 'sem_margem'
    mud, lo, hi = r['mud'], r['lo'], r['hi']
    if r['metrica'] not in MENOR:
        mud, lo, hi = -mud, -hi, -lo
    if r['n'] < 10:
        return 'pequeno'
    if hi < 0 and r['ph'] < 0.05:
        return 'melhora'
    if lo > 0 and mud > m and r['ph'] < 0.05:
        return 'veto'
    if mud > m:
        return 'aviso'
    if mud <= 0 and hi < m:
        return 'nao_inferior'
    return 'neutro_pior'


def principal(ms, teste, kge_esc):
    if kge_esc and teste.startswith('B') and 'KGE' in ms:
        return 'KGE'
    for m in ('|viés| %', '|viés| (unidade)'):
        if m in ms:
            return m
    return sorted(ms)[0]


def decidir(g, podfar=False, kge_esc=False, fator=1.0, solo=0.005):
    br = [x for x in g if x['estrato'] == 'Brasil']
    if not br:
        return 'sem Brasil', '', [], []
    pm = principal({x['metrica'] for x in br}, g[0]['teste'], kge_esc)
    p = next(x for x in br if x['metrica'] == pm)
    cp = classe(p, podfar, fator, solo)
    vbr = sorted(x['metrica'] for x in br if x['metrica'] != pm and classe(x, podfar, fator, solo) == 'veto')
    vet = sorted({f"{x['valor']} ({x['metrica']})" for x in g if x['estrato'] in ('região', 'clima')
                  and classe(x, podfar, fator, solo) == 'veto'})
    if cp == 'melhora' and not vbr:
        d = 'executar' if not vet else 'executar onde não há veto'
    elif cp == 'nao_inferior' and not vbr:
        d = 'executar com aviso (não inferior)' if not vet else 'executar com aviso onde não há veto'
    elif cp in ('melhora', 'nao_inferior') and vbr:
        d = 'tratar individualmente (o Brasil piora em outra métrica)'
    else:
        d = 'tratar individualmente'
    return d, f'{pm} = {cp}', vbr, vet


def grupos(L, sazonal_como_grupo=True):
    G = {}
    for x in L:
        per = x['periodo']
        G.setdefault((x['fonte'], x['teste'], per), []).append(x)
    return G


def main():
    L, fora = ler()
    out = {}
    pub = {(x['fonte'], x['teste'], x['periodo']): x for x in csv.DictReader(open(os.path.join(
        CLONE, 'pesquisa', 'resultados_d38', 'nao_inferioridade.csv'), encoding='utf-8'))}
    G = grupos(L)
    # 1) réplica
    rep = {k: decidir(g) for k, g in G.items()}
    difs = [(k, pub[k]['decisao'], rep[k][0]) for k in rep if k in pub and pub[k]['decisao'] != rep[k][0]]
    vdif = [(k,) for k in rep if k in pub and set(filter(None, pub[k]['vetados'].split('; '))) != set(rep[k][3])]
    out['replica'] = dict(grupos=len(G), publicados=len(pub), decisoes_diferentes=difs, listas_de_veto_diferentes=len(vdif),
                          so_no_publicado=[k for k in pub if k not in rep], so_na_replica=[k for k in rep if k not in pub])
    # 2) linhas descartadas e grupos que somem
    todos = {}
    for x in fora + L:
        todos.setdefault((x['fonte'], x['teste'], x['periodo']), []).append(x)
    out['descartadas'] = dict(linhas=len(fora), grupos_que_somem=[k for k in todos if k not in G],
                              brasil_descartado=sorted({(x['fonte'], x['teste'], x['periodo'], x['metrica']) for x in fora
                                                        if x['estrato'] == 'Brasil'}))
    # 3) variantes, cada uma sozinha
    var = {}
    for nome, kw in (('POD/FAR com margem do D37', dict(podfar=True)), ('KGE como principal do escoamento (D37 §4)', dict(kge_esc=True)),
                     ('umidade do solo com 0,01 m³/m³ (margem antes da emenda 1)', dict(solo=0.01))):
        ch = []
        for k, g in G.items():
            a, b = rep[k], decidir(g, **kw)
            if a[0] != b[0] or set(a[3]) != set(b[3]) or a[2] != b[2]:
                ch.append(dict(grupo=' | '.join(k), antes=a[0], depois=b[0], vbr_antes=a[2], vbr_depois=b[2],
                               entra=sorted(set(b[3]) - set(a[3])), sai=sorted(set(a[3]) - set(b[3])), principal_depois=b[1]))
        var[nome] = ch
    out['variantes'] = var
    # 4) casos de borda da classe
    zero = [(x['fonte'], x['teste'], x['periodo'], x['estrato'], x['valor'], x['metrica']) for x in L
            if x['mud'] == 0 and classe(x) == 'nao_inferior']
    largo = [(k, rep[k][1]) for k, g in G.items() if 'neutro_pior' in rep[k][1] and
             next(x for x in g if x['estrato'] == 'Brasil' and x['metrica'] == rep[k][1].split(' = ')[0])['mud'] <= 0]
    peq_br = [(k, rep[k][1]) for k in G if 'pequeno' in rep[k][1]]
    sazon_d37 = sum(1 for x in L if x['d37'].startswith('aviso (estação'))
    sazon_veto_d38 = sum(1 for x in L if x['d37'].startswith('aviso (estação') and classe(x) == 'veto')
    out['bordas'] = dict(nao_inferior_com_mudanca_zero=zero, brasil_estimativa_boa_mas_IC_largo=largo, brasil_pequeno=peq_br,
                         linhas_sazonais_aviso_no_D37=sazon_d37, das_quais_veto_no_D38=sazon_veto_d38)
    # 5) bootstrap por unidade (sem blocos) e quadros com 'sem coordenada'
    out['sem_blocos'] = sorted({(x['fonte'], x['teste'], x['periodo']) for x in L if x['estrato'] == 'Brasil' and
                                str(x['blocos']).strip() in ('sem coordenada', '0', '')})
    # 6) quadro como a emenda 5 manda (lista fixa; estações do ano viram aviso; POD/FAR com margem)
    e5 = []
    for k, g in sorted(G.items()):
        f, t, per = k
        if (f, t) in FORA_LISTA or t.startswith('T5b'):
            continue
        if ' · ' in per:
            continue
        d = decidir(g, podfar=True)
        base = per
        av = []
        for k2, g2 in G.items():
            if k2[0] == f and k2[1] == t and k2[2].startswith(base + ' · '):
                d2 = decidir(g2, podfar=True)
                if d2[2] or d2[3] or not d2[0].startswith('executar'):
                    av.append(f"{k2[2].split(' · ')[1]}: {d2[0]}" + (f" (vetos {', '.join(d2[3][:6])}{'…' if len(d2[3]) > 6 else ''})" if d2[3] else ''))
        e5.append(dict(fonte=f, teste=t, periodo=per, decisao=d[0], principal=d[1], veto_brasil=d[2], vetados=d[3],
                       avisos_estacao=av, antes=rep[k][0]))
    out['quadro_emenda5'] = e5
    json.dump(out, open(os.path.join(SAI, 'reclassificacao.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(out['replica'], ensure_ascii=False))
    print('descartadas:', out['descartadas']['linhas'], 'grupos que somem:', out['descartadas']['grupos_que_somem'])
    for n, ch in var.items():
        print('VARIANTE', n, len(ch))
        for c in ch:
            print('   ', c['grupo'], '|', c['antes'], '→', c['depois'], '| entra', c['entra'], '| sai', c['sai'], '| vbr', c['vbr_antes'], '→', c['vbr_depois'])
    print('bordas:', json.dumps(out['bordas'], ensure_ascii=False)[:1500])
    print('sem blocos:', out['sem_blocos'])
    print('QUADRO EMENDA 5:')
    for e in e5:
        print('  ', e['fonte'], '|', e['teste'], '|', e['periodo'], '|', e['antes'], '→', e['decisao'], '|', e['principal'], '| vbr', e['veto_brasil'], '| sazonais:', len(e['avisos_estacao']))


main()
