s=open('qc_d39.py').read()
def t(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
ANT="    for k in ks_p:\n        for d in sorted(val[k]):\n            reavalia_4c(k, d)\n    rev_p"
FIM="    # ---- zeros falsos, MZ-1 (o mês vira \"sem dado\")\n"
snap="""    completos0 = {}
    for k in ks_p:
        pm0 = {}
        for d in val[k]:
            pm0[_mes(d)] = pm0.get(_mes(d), 0) + 1
        completos0[k] = {t for t, n in pm0.items() if n == len(_dias_do_mes(t))}
"""
# K1: resto do mês contra as vizinhas nos mesmos dias
k1=t(s,ANT,snap+ANT)
k1=t(k1,FIM,'''    for k in sorted(completos0):
        for t in sorted(completos0[k]):
            if t in tot.get(k, {}):
                continue
            dias = [d for d in _dias_do_mes(t) if d in val[k]]
            if not dias or len(dias) == len(_dias_do_mes(t)):
                continue
            nb = viz_mes((k[0], k[1]), t, tot)
            if len(nb) < rv['mínimo']:
                continue
            v = sum(val[k][d] for d in dias)
            md = statistics.median([sum(val[chave(o, PRECIPITACAO)][d] for d in dias) for o in nb])
            if v <= 0 or md <= 0:
                continue
            if round(md, 6) < seco['mediana_das_vizinhas_mm'] and round(v - md, 6) < seco['excesso_mínimo_mm']:
                continue
            for d in dias:
                testado.add((k, d))
            if abs(math.log(v / md)) > lim_ln:
                for d in dias:
                    tira(k, d, REPROVADO, 'vizinhas', 'vizinhas')

'''+FIM)
open('qc_k1.py','w').write(k1)
# K3: 3 dias ou mais tirados no mês -> mês todo
k3=t(s,ANT,snap+ANT)
k3=t(k3,FIM,'''    for k in sorted(completos0):
        for t in sorted(completos0[k]):
            dias = [d for d in _dias_do_mes(t) if d in val[k]]
            if len(_dias_do_mes(t)) - len(dias) >= 3:
                for d in dias:
                    tira(k, d, REPROVADO, 'vizinhas', 'vizinhas')

'''+FIM)
open('qc_k3.py','w').write(k3)
# K2: mensal antes do diário (uma passada extra, a mesma do bloco)
i=s.index("    # ---- precipitação mensal, AM-1 (iterativo por mês)\n"); j=s.index(FIM)
bloco=s[i:j]
a=s.index("    ks_p = series_var(PRECIPITACAO)\n")
# o bloco usa rev_v, mensais, viz_mes: definidos depois; traz as definições
di=s.index("    def mensais(var=PRECIPITACAO):"); dj=s.index("    # ---- unidades trocadas, BU-1")
k2=s[:a]+"    rev_v = reversas(rv['raio_km'])\n"+s[di:dj]+bloco+s[a:]
open('qc_k2.py','w').write(k2)
