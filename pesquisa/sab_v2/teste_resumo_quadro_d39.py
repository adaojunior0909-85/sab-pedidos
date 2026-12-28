"""Teste do resumo_quadro_d39.py, só com um quadro inventado. Uso: python3 -B teste_resumo_quadro_d39.py"""
import csv
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import camadas_d39 as CAM                                                             # noqa: E402
import d38                                                                            # noqa: E402
import fila_final_d39 as FF                                                           # noqa: E402
import quadro_d39 as Q                                                                # noqa: E402
import resumo_quadro_d39 as R                                                         # noqa: E402
import rodada_fase1_d39 as RO                                                         # noqa: E402

RUINS, N = [], [0]


def confere(nome, cond, extra=''):
    N[0] += 1
    if not cond:
        RUINS.append(nome)
        print('FALHOU:', nome, extra)


def erro(nome, f, trecho):
    try:
        f()
    except ValueError as e:
        confere(nome, trecho in str(e), e)
    else:
        confere(nome, False, 'não parou')


def grava(pasta, nome, colunas, linhas):
    with open(os.path.join(pasta, nome), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, colunas, lineterminator='\n')
        w.writeheader()
        w.writerows(linhas)


def inventado(pasta, situacao=Q.PASSO_5, so_kge=False):
    """8 variáveis × 2 períodos × 11 estratos: 10 contra 8 em tudo (−2), e um veto na precipitação do Sul, 10 contra 15 (+5), ou só no KGE. `situacao`: a do quadro, que depois do tratamento é a do passo 5."""
    final, cel, conta = [], [], []
    for c in Q.VARIAVEIS:
        decidem, lei = Q.das_temperaturas(c)
        for per, _a, _b in Q.PERIODOS:
            for tipo, e in CAM._estratos(RO.regras_da_rodada()):
                sul = (c, e) == ('pr', 'Sul')
                base = {'variável': Q.NOME[c], 'período': per, 'tipo_de_estrato': tipo, 'estrato': e, 'unidades': 50}
                for m in decidem + lei:
                    a, d = (10.0, 5.0 if sul and not so_kge else -2.0) if '|viés|' in m else (0.8, -0.2 if sul and so_kge and m == 'KGE' else 0.01)
                    x = {**base, 'métrica': m, 'unidade': Q._unidade(c, m), 'BR-DWGD': a, 'grade_própria': a + d, 'diferença': d, 'ic_inferior': d - 0.001, 'ic_superior': d + 0.001, 'conjunto': Q.DECIDE,
                         'papel': 'leitura' if m in lei else 'decide', 'classe': CAM.SO_LEITURA if m in lei else 'veto' if sul and m == ('KGE' if so_kge else Q.PRINCIPAL) else 'melhora'}
                    final += [x, {**x, 'conjunto': Q.GUARDADA, 'papel': 'leitura', 'grade_própria': 777.0}, {**x, 'papel': 'sensibilidade', 'grade_própria': 777.0}]
                cel.append({**base, 'situação': f'veto: {situacao}' if sul else 'entra', 'métricas_com_veto': 'a que for' if sul else '',
                            'avisos': 'sem rede guardada' if (c, e) == ('eto', 'Norte') else ''})
                conta.append({**{k: base[k] for k in ('variável', 'período', 'tipo_de_estrato', 'estrato')}, 'pixels': 100, 'ficam_no_BR-DWGD': 3, 'ficam_no_BR-DWGD_%': 3.0})
    grava(pasta, 'QUADRO_FINAL.csv', Q.COLUNAS, final)
    grava(pasta, 'QUADRO_CELULAS.csv', Q.COLUNAS_CELULA, cel)
    grava(pasta, 'QUADRO_CONTAGENS.csv', Q.COLUNAS_CONTA, conta)
    grava(pasta, 'QUADRO_TRATAMENTO.csv', Q.COLUNAS_TRATAMENTO, [{'variável': 'precipitação', 'período': '1961–1990', 'tipo_de_estrato': 'região', 'estrato': 'Sul', 'método_nacional': 'satélite',
                                                                  'método_da_célula': 'krigagem', '|viés|_por_método': 'satélite: 15.1; krigagem: 9.5', 'unidade_do_|viés|': '%', 'situação_depois': 'entra'}])
    ref = [dict(x, referência=x['BR-DWGD']) for x in final if x['conjunto'] == Q.DECIDE and x['papel'] == 'decide']
    grava(pasta, 'QUADRO_CONTRA_A_REFERENCIA.csv', Q.COLUNAS_REFERENCIA, [{k: x.get(k) for k in Q.COLUNAS_REFERENCIA} for x in ref])
    return final


def main():
    confere('os nomes são os do quadro', (R.VARIAVEIS, R.PERIODOS, R.DECIDE, R.GRAUS, R.VIES, R.TRATAR, set(R.MENOR_MELHOR)) ==
            (tuple(Q.NOME[c] for c in Q.VARIAVEIS), tuple(p[0] for p in Q.PERIODOS), Q.DECIDE, Q.GRAUS, Q.PRINCIPAL, (Q.TRATAR, Q.PASSO_5), set(d38.MENOR_MELHOR) & {Q.GRAUS, *Q.METRICAS}))
    fontes = open(d38.__file__, encoding='utf-8').read()
    fontes = fontes[fontes.index('def classificar'):]
    fontes = fontes[:fontes.index('\ndef ', 5)]
    da_conta = {x.split("'")[1] for x in fontes.split('\n') if x.strip().startswith("return '")}
    confere('toda classe do d38 tem nome no resumo', da_conta | {'sem dado'} == set(R.CLASSES), da_conta)
    confere('só os cifrados do nº 489 param', all(n not in FF.CONTAGENS for n in R.CIFRADOS))
    with tempfile.TemporaryDirectory() as pasta:
        final = inventado(pasta)
        t = R.resumo(pasta)
        sec = t.split('\n## ')
        confere('oito partes', len(sec) == 9, len(sec))
        confere('Brasil: 16 linhas, com valor, valor e diferença', sec[1].count('\n| ') == 17 and
                '| precipitação | 1961–1990 | 10,00 % | 8,00 % | −2,00 pontos | −2,00 a −2,00 | melhor | entra | 3,0 % |' in sec[1], sec[1])
        confere('temperatura em °C', '| temperatura mínima do ar | 1991–2025 | 10,00 °C | 8,00 °C | −2,00 °C | −2,00 a −2,00 | melhor |' in sec[1])
        confere('o veto do Sul, nos dois períodos e só ele', sec[2].count('| Sul |') == 2 and sec[2].count('\n| ') == 3 and '+5,00 pontos' in sec[2] and '| pior | veto: BR-DWGD nos pixels' in sec[2], sec[2])
        lin = [x for x in t.split('\n') if x.startswith('|')]
        confere('a barra do nome da métrica não abre coluna', all('\\|viés\\|' in x for x in lin if 'viés' in x))
        confere('regiões e climas: 8 × 2 × 10', sec[3].count('\n| ') == 161, sec[3].count('\n| '))
        confere('sem unidade nas métricas sem unidade', '| precipitação | 1961–1990 | KGE | 0,80 | 0,81 | +0,01 | melhor |' in sec[4], sec[4][:600])
        confere('só leitura sem resultado', '| temperatura máxima do ar | 1961–1990 | \\|viés\\| % (só leitura) | 10,00 % | 8,00 % | −2,00 pontos |  |' in sec[4], sec[4][:900])
        confere('tratamento', 'satélite: 15,1; krigagem: 9,5 (%)' in sec[5] and 'Sem linha aberta do tratamento' in sec[5] and 'precipitação, 1991–2025, Sul' in sec[5], sec[5])
        confere('avisos do quadro', sec[7].count('evapotranspiração de referência, ') == 2 and 'Norte: sem rede guardada' in sec[7], sec[7])
        confere('referência: 16 linhas', sec[6].count('\n| ') == 17, sec[6])
        confere('nem outro conjunto nem a sensibilidade', '777' not in t)
        confere('sem ponto decimal', not any(ch.isdigit() and t[i + 1] == '.' and t[i + 2].isdigit() for i, ch in enumerate(t[:-2])))
        grava(pasta, 'QUADRO_FINAL.csv', Q.COLUNAS, final + final[:1])
        erro('linha repetida para', lambda: R.resumo(pasta), 'duas linhas')
        grava(pasta, 'QUADRO_FINAL.csv', Q.COLUNAS, [x for x in final if not (x['variável'] == 'radiação solar' and x['estrato'] == 'Brasil')])
        erro('sem a linha do Brasil para', lambda: R.resumo(pasta), 'radiação solar')
        grava(pasta, 'QUADRO_FINAL.csv', Q.COLUNAS, final)
        os.remove(os.path.join(pasta, 'QUADRO_TRATAMENTO.csv'))
        confere('sem o arquivo do tratamento: diz que não veio', 'do tratamento não veio' in R.resumo(pasta))
        grava(pasta, 'QUADRO_PIXELS.csv', Q.COLUNAS_PIXEL, [])
        erro('arquivo que só sai cifrado para', lambda: R.resumo(pasta), 'só saem cifrados')
    with tempfile.TemporaryDirectory() as pasta:
        inventado(pasta, Q.TRATAR, so_kge=True)
        sec = R.resumo(pasta).split('\n## ')
        confere('veto só em métrica secundária aparece', sec[2].count('| KGE | 0,80 | 0,60 | −0,20 |') == 2, sec[2])
    with tempfile.TemporaryDirectory() as pasta, tempfile.TemporaryDirectory() as aberta:      # pelo filtro de verdade do nº 489
        inventado(pasta)
        for nome in ('QUADRO_CELULAS.csv', 'QUADRO_CONTAGENS.csv'):
            linhas = R.le(pasta, nome)
            for x in linhas:
                if x['variável'] == 'precipitação' and x['estrato'] in ('Sul', 'Brasil'):
                    x['pixels_com_menos_de_365_dias' if 'CELULAS' in nome else 'ficam_no_BR-DWGD'] = 1
            grava(pasta, nome, list(linhas[0]), linhas)
        for nome in ('QUADRO_FINAL.csv', 'QUADRO_CELULAS.csv', 'QUADRO_CONTAGENS.csv', 'QUADRO_TRATAMENTO.csv'):
            FF._filtra(os.path.join(pasta, nome), os.path.join(aberta, nome), FF.CONTAGENS[nome])
        sec = R.resumo(aberta).split('\n## ')
        confere('linha filtrada: o veto continua, e a situação é dita', sec[2].count('| Sul |') == 2 and sec[2].count(R.SO_CIFRADO) == 2, sec[2])
        confere('Brasil filtrado não derruba', sec[1].count(R.SO_CIFRADO) == 4, sec[1])
    with tempfile.TemporaryDirectory() as pasta:
        final = inventado(pasta)
        grava(pasta, 'QUADRO_FINAL.csv', Q.COLUNAS, [x for x in final if x['classe'] != 'veto'])
        erro('célula tratada sem linha que a explique para', lambda: R.resumo(pasta), 'nenhuma linha')
    with tempfile.TemporaryDirectory() as pasta:                                               # o tratamento resolveu, e a linha dele foi filtrada
        final = inventado(pasta)
        grava(pasta, 'QUADRO_ANTES_DO_TRATAMENTO.csv', Q.COLUNAS, [x for x in final if x['conjunto'] == Q.DECIDE and x['papel'] == 'decide'])
        grava(pasta, 'QUADRO_FINAL.csv', Q.COLUNAS, [dict(x, classe='melhora') if x['classe'] == 'veto' else x for x in final])
        grava(pasta, 'QUADRO_CELULAS.csv', Q.COLUNAS_CELULA, [dict(x, situação='entra') for x in R.le(pasta, 'QUADRO_CELULAS.csv')])
        grava(pasta, 'QUADRO_TRATAMENTO.csv', Q.COLUNAS_TRATAMENTO, [])
        sec = R.resumo(pasta).split('\n## ')
        confere('tratamento filtrado não vira "Nenhum"', 'Em nenhum estrato' in sec[2] and 'Nenhum.' not in sec[5] and 'precipitação, 1961–1990, Sul' in sec[5], sec[5])
    um = {'métrica': '|viés| %', 'classe': 'neutro_pior', 'ic_inferior': '0.2', 'ic_superior': '0.8'}
    confere('piora certa dentro da margem', R._classe(um) == 'pior, dentro da margem' and R._classe(dict(um, ic_inferior='-0.2')) == 'neutro'
            and R._classe(dict(um, métrica='KGE')) == 'neutro' and R._classe(dict(um, métrica='KGE', ic_inferior='-0.8', ic_superior='-0.2')) == 'pior, dentro da margem')
    print(f'{N[0] - len(RUINS)} ok, {len(RUINS)} falha(s)')
    return 1 if RUINS else 0


if __name__ == '__main__':
    sys.exit(main())
