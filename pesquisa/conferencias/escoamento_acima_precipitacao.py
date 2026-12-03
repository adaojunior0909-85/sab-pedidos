# Conferência (03/12/2026, pedido do responsável): o escoamento acima da precipitação é defasagem entre meses ou o R2 inflando?
# Só leitura: usa a tabela mensal das bacias do D12 (d12_tabela.montar(), 1961–2025, H0 = SAB hoje, H1 = E3 + R2) e a vazão da ANA.
# Resultado: pesquisa/conferencias/ESCOAMENTO_ACIMA_PRECIPITACAO.md. Roda com: python pesquisa/conferencias/escoamento_acima_precipitacao.py
# (antes, gerar /tmp/d12.pkl com d12_tabela.montar().to_pickle).
import pandas as pd, numpy as np
d = pd.read_pickle('/tmp/d12.pkl')
d = d.sort_values(['id','ano','mes']).reset_index(drop=True)
d['H0'] = d.esc_sup + d.esc_sub
d['H1'] = d.m0_total
d['q'] = d.q_obs_mm
try:
    import sys; sys.path[:0]=['/tmp/sabrepo/pesquisa','/tmp/sabrepo/pesquisa/escoamento']
    import d12_tabela as T, os
    v4 = pd.read_csv(os.path.join(T.CAM, 'vazao_ana_2019_2025.csv.gz'))
    d = d.merge(v4[['id','ano','mes','q_v4_mm']], on=['id','ano','mes'], how='left')
    d['q'] = d.q_obs_mm.fillna(d.q_v4_mm)
except Exception as e:
    print('sem v4', e)
E = 0.01
def pct(m): return 100*m.mean()
def bloco(x, nome):
    print(f'\n### {nome}: {len(x):,} bacia-meses, {x.id.nunique()} bacias, {x.ano.min()}–{x.ano.max()}')
    print(f'  mês: H0 {pct(x.H0>x.chuva+E):.2f}%  H1 {pct(x.H1>x.chuva+E):.2f}%  | só superficial > prec: H0 {pct(x.esc_sup>x.chuva+E):.2f}% H1 {pct(x.m0_sup>x.chuva+E):.2f}% | só subsuperficial > prec: H0 {pct(x.esc_sub>x.chuva+E):.2f}% H1 {pct(x.m0_sub>x.chuva+E):.2f}%' + (f' | vazão observada > prec: {pct(x.q[x.q.notna()]>x.chuva[x.q.notna()]+E):.2f}%' if x.q.notna().any() else ''))
    # janelas móveis por bacia (só meses consecutivos dentro da série da bacia)
    for w in (2,3,6,12):
        r = x.groupby('id')[['chuva','H0','H1','q']].rolling(w, min_periods=w).sum().reset_index(level=0, drop=True)
        ok = r.chuva.notna()
        r = r[ok]
        qq = r.q.notna() & x.loc[r.index].q.notna()
        print(f'  janela {w:2d} meses: H0 {pct(r.H0>r.chuva+E):.2f}%  H1 {pct(r.H1>r.chuva+E):.2f}%' )
    # ano hidrológico out–set
    y = x.assign(ah=np.where(x.mes>=10, x.ano+1, x.ano))
    g = y.groupby(['id','ah']).agg(n=('mes','size'), chuva=('chuva','sum'), H0=('H0','sum'), H1=('H1','sum'), sub1=('m0_sub','sum'), sub0=('esc_sub','sum'))
    g = g[g.n==12]
    print(f'  ano hidrológico (out–set, {len(g):,} bacia-anos): H0 {pct(g.H0>g.chuva+E):.2f}%  H1 {pct(g.H1>g.chuva+E):.2f}% ; razão escoamento/prec mediana H0 {np.median(g.H0/g.chuva):.3f} H1 {np.median(g.H1/g.chuva):.3f}; subsuperficial H1/H0 mediana {np.median(g.sub1/g.sub0.replace(0,np.nan)):.2f}')
    # série inteira da bacia
    t = x.groupby('id')[['chuva','H0','H1']].sum()
    print(f'  série inteira por bacia: H0 {pct(t.H0>t.chuva)}%  H1 {pct(t.H1>t.chuva):.2f}% ({(t.H1>t.chuva).sum()} bacias)')
    # quando acontece: estação e mês anterior chuvoso
    m = x[(x.H1>x.chuva+E)]
    print('  meses H1 > prec por estação (%):', (100*m.mes.map({12:'DJF',1:'DJF',2:'DJF',3:'MAM',4:'MAM',5:'MAM',6:'JJA',7:'JJA',8:'JJA',9:'SON',10:'SON',11:'SON'}).value_counts(normalize=True)).round(1).to_dict())
    print(f'  nesses meses: prec mediana {m.chuva.median():.1f} mm; prec do mês anterior mediana {m.chuva_m1.median():.1f} mm (todos os meses: {x.chuva.median():.1f} e {x.chuva_m1.median():.1f})' if 'chuva_m1' in x else '')
    # contribuição do R2: quantos dos meses H1>prec teriam passado sem o fator (sub do ERA5 bruto = esc_sub)?
    sem_r2 = (x.m0_sup + x.esc_sub > x.chuva + E)
    print(f'  E3 sem R2 (superficial corrigido + subsuperficial original): {pct(sem_r2):.2f}%')
    return
a = d[(d.avaliacao==1) & d.q.notna()]
bloco(a, 'Mesmo recorte do HISTORICO.md (bacias de avaliação com vazão)')
bloco(d, 'Todas as bacias e meses')
