# QC D39 §2b.2 parcial, passo 6: números só informativos para o relatório (não decidem nada). Grava info.json.
#     python3 -I 06_info.py <pasta dados> <pasta saida>
import json
import os
import sys

import pandas as pd

DADOS, SAIDA = sys.argv[1:3]
TRAB = os.path.join(DADOS, 'trab')
P = pd.read_csv(os.path.join(SAIDA, 'PAREAMENTOS.csv'), dtype={'codigo_a': str, 'codigo_b': str})
A = pd.read_csv(os.path.join(TRAB, 'est_ANA_CONV.csv'), dtype={'codigo': str})
FB = pd.read_csv(os.path.join(TRAB, 'fora_br.csv'), dtype={'codigo': str})
I = {}
inm = set(A.codigo[A.operadora == 'INMET'])
q = P[(P.fonte_a == 'INMET_CONV') & (P.fonte_b == 'ANA_CONV')]
qi = q[q.codigo_b.isin(inm)]
I['ana_conv_operadora_inmet'] = len(inm)
I['ana_conv_inmet_com_inmet_conv_ate_1km'] = int(qi.codigo_b.nunique())
I['ana_conv_inmet_reprovadas_dup'] = int(qi[qi.decisao.str.startswith('DUPLICATA')].codigo_b.nunique())
I['ana_conv_inmet_pares_por_decisao'] = qi.decisao.value_counts().to_dict()
nd = qi[qi.decisao == 'NAO_DUPLICATA']
I['quase_dup_inmet_op_inmet_r_0985_0990'] = int(((nd.r >= 0.985) & (nd.r < 0.99)).sum())
I['quase_dup_inmet_op_inmet_r_095_099'] = int(((nd.r >= 0.95) & (nd.r < 0.99)).sum())
I['quase_dup_inmet_op_inmet_frac_095_099'] = int(((nd.frac_identicos >= 0.95) & (nd.frac_identicos < 0.99)).sum())
I['inmet_conv_x_ana_conv_lag_info_ge_099'] = int(((q['r_info_A(t+1)xB(t)'] >= 0.99) | (q['r_info_A(t)xB(t+1)'] >= 0.99)).sum())
ca = P[(P.fonte_a == 'INMET_CONV') & (P.fonte_b == 'INMET_AUT')]
I['conv_aut_r0_max'] = float(ca.r.max())
I['conv_aut_r_info_A(t+1)xB(t)_mediana'] = float(ca['r_info_A(t+1)xB(t)'].median())
I['conv_aut_r_info_A(t+1)xB(t)_ge_099'] = int((ca['r_info_A(t+1)xB(t)'] >= 0.99).sum())
aa = P[(P.fonte_a == 'INMET_AUT') & (P.fonte_b == 'ANA_CONV')]
I['aut_anaconv_r0_mediana'] = float(aa.r.median())
I['aut_anaconv_r_info_A(t)xB(t+1)_mediana'] = float(aa['r_info_A(t)xB(t+1)'].median())
I['aut_anaconv_r_info_ge_099'] = int(((aa['r_info_A(t+1)xB(t)'] >= 0.99) | (aa['r_info_A(t)xB(t+1)'] >= 0.99)).sum())
t = P[P.fonte_b == 'ANA_TELE']
I['pares_com_tele_dias_comuns_max'] = int(t.dias_comuns.max())
tt = P[(P.fonte_a == 'ANA_CONV') & (P.fonte_b == 'ANA_TELE')]
I['anaconv_tele_com_n_ge_30'] = int((tt.dias_comuns >= 30).sum())
I['anaconv_tele_n_ge_30_r_ge_099_info'] = int(((tt.dias_comuns >= 30) & (tt.r >= 0.99)).sum())
I['anaconv_tele_n_ge_30_r_lt_099_info'] = int(((tt.dias_comuns >= 30) & (tt.r < 0.99)).sum())
I['anaconv_tele_mesmo_codigo'] = int((tt.codigo_a.str.lstrip('0') == tt.codigo_b.str.lstrip('0')).sum())
I['a_decidir'] = P[P.fonte_original == 'A_DECIDIR'][['fonte_a', 'codigo_a', 'fonte_b', 'codigo_b', 'operadora_b',
                                                     'dist_km', 'dias_comuns', 'r', 'frac_identicos', 'decisao']].to_dict('records')
I['faixa_40_60km'] = FB[(FB.dist_km > 40) & (FB.dist_km <= 60)].to_dict('records')
I['inconclusivos_por_n_zero'] = int((P.dias_comuns == 0).sum())
json.dump(I, open(os.path.join(SAIDA, 'info.json'), 'w'), indent=1, ensure_ascii=False, default=str)
print(json.dumps(I, indent=1, ensure_ascii=False, default=str))
