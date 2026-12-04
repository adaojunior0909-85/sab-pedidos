# Testes das partes puras de pesquisa/resolucao_modis.py (sem Earth Engine e sem Drive).
# Rodar: python testes/teste_resolucao_modis.py
import os
import sys
import types

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa'))
import resolucao_modis as M  # noqa: E402

falhas = 0


def confere(cond, msg):
    global falhas
    print(('  ok   ' if cond else '  FALHA ') + msg)
    falhas += 0 if cond else 1


q = M.quadrados(-50, -20, -45, -17)
confere(len(q) == 6 and q[0] == [-50, -20, -48, -18] and q[-1] == [-46, -18, -45, -17], 'quadrados de 2° cobrem a caixa (borda menor)')
confere(abs(sum((a[2] - a[0]) * (a[3] - a[1]) for a in q) - 15) < 1e-9, 'a soma das áreas é a da caixa')
confere(M.juntar_pedacos([(10.0, 1), (20.0, 3), (None, 0)]) == (17.5, 4), 'média ponderada pelos pixels')
confere(M.juntar_pedacos([(None, 0)]) == (None, 0), 'sem pixel: sem média')
d = M.ler_csv_lote('system:index,regiao,lst_dia_C_mean,lst_dia_C_count,.geo\n0,UF sergipe,30.5,100,\n1,UF acre,,0,\n')
confere(d['UF sergipe']['mean'] == 30.5 and d['UF sergipe']['count'] == 100 and d['UF acre']['mean'] is None,
        'CSV do lote: <banda>_mean vira mean; vazio vira None')
d = M.ler_csv_lote('regiao,mean,count\nUF bahia,1.5,7\n')
confere(d['UF bahia'] == {'mean': 1.5, 'count': 7}, 'CSV do lote com mean/count')
confere(M.valor_grade({'regiao': 'Norte', 'mean': 3.0}) == 3.0 and M.valor_grade({'regiao': 'X', 'et_mod16': 4.0}) == 4.0,
        'média da grade: mean ou o único número')
confere(M.confere(100.4, 100.0, '%') and not M.confere(101.0, 100.0, '%'), 'conferência em % (0,5%)')
confere(M.confere(30.04, 30.0, 'unid') and not M.confere(30.2, 30.0, 'unid'), 'conferência em °C (0,05)')
confere(not M.confere(None, 1.0, '%'), 'sem valor não confere')
# [04/12] exportação nativa dividida por falta de memória
g = M.grupos([f'UF {i:02d}' for i in range(27)])
confere(len(g) == 7 and sum(map(len, g)) == 27 and len(g[0]) == 4, '27 estados viram 7 grupos de até 4')
confere(M.grupos(['a', 'b', 'c', 'd']) == [['a'], ['b'], ['c'], ['d']], 'grupo de 4 que falha vira estados sozinhos')
e = {'X_nativa': {'situacao': 'FAILED', 'erro': 'Execution failed; out of memory.', 'dividida': True},
     'X_nativa_p01': {'situacao': 'COMPLETED'},
     'X_nativa_p02': {'situacao': 'FAILED', 'erro': 'out of memory', 'dividida': True},
     'X_nativa_p02_p01': {'situacao': 'COMPLETED'}, 'X_nativa_p02_p02': {'situacao': 'READY'}, 'Y_nativa_p01': {}}
confere(M.pedacos_nativa(e, 'X_nativa') == ['X_nativa_p01', 'X_nativa_p02_p01', 'X_nativa_p02_p02'],
        'pedaços-folha da exportação dividida (sem os já divididos nem os de outro mês)')
confere(M.falhou_memoria({'situacao': 'FAILED', 'erro': 'Execution failed; out of memory.'})
        and not M.falhou_memoria({'situacao': 'FAILED', 'erro': 'outro erro'})
        and not M.falhou_memoria({'situacao': 'FAILED', 'erro': 'out of memory', 'dividida': True}),
        'só divide falha de memória ainda não dividida')
print(f'\n{"TUDO OK" if not falhas else f"{falhas} FALHA(S)"}')
sys.exit(1 if falhas else 0)
