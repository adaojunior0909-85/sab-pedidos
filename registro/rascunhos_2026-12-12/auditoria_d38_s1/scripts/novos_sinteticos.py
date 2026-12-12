import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()


def troca(velho, novo):
    global s
    assert s.count(velho) == 1, velho[:80]
    s = s.replace(velho, novo)


troca("        grupos = agrupar(ler_quadros())\n", "        grupos = agrupar(ler_quadros()[0])\n")
# o U1 do LOCAL agora é só leitura (emenda 5, item 1.1): os estratos pequenos do teste vão para o U_quadro, que decide
troca("""        lin('U1', '', 'região', 'Norte', 30, u, 0.06, 0.066, 0.004, 0.008, 0.01, True) +
        lin('U1', '', 'clima', 'úmido', 8, u, 0.06, 0.09, 0.02, 0.04, 0.01, True) +
        lin('U1', '', 'região', 'Sul', 6, u, 0.06, 0.09, 0.02, 0.04, 0.01, True))""",
      """        lin('U1', '', 'região', 'Norte', 30, u, 0.06, 0.066, 0.004, 0.008, 0.01, True))""")
troca("""        lin('U1', '2026', 'região', 'Norte', 30, u, 0.06, 0.064, 0.003, 0.005, 0.01))""",
      """        lin('U1', '2026', 'região', 'Norte', 30, u, 0.06, 0.064, 0.003, 0.005, 0.01) +
        lin('U1', '2026', 'clima', 'úmido', 8, u, 0.06, 0.09, 0.02, 0.04, 0.01) +
        lin('U1', '2026', 'região', 'Sul', 6, u, 0.06, 0.09, 0.02, 0.04, 0.01))""")
troca("    sinteticos_emenda1()\n    print('D38: testes sintéticos ok', flush=True)\n",
      "    sinteticos_emenda1()\n    sinteticos_emendas_5_6()\n    print('D38: testes sintéticos ok', flush=True)\n")

NOVO = r'''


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
        vazia('P2A', '2026 · SON', 'Brasil', 'Brasil', vb) + vazia('P2A', '2026 · SON', 'região', 'Norte', vb) +
        lin('P2A', '1961–2025', 'Brasil', 'Brasil', 200, vb, 3, 2, -1.5, -0.5, 0.01) +
        lin('P2A', '1961–2025', 'Brasil', 'Brasil', 200, 'detecção ≥ 1 mm %', 95, 94, -1.5, -0.5, 0.01) +
        lin('P2A', '1961–2025', 'região', 'Sul', 40, 'detecção ≥ 1 mm %', 95, 90, -7, -3, 0.01))
    open(os.path.join(qd, 'P1_quadro.csv'), 'w', encoding='utf-8').write(
        cab + lin('P1', '2000–2012', 'Brasil', 'Brasil', 100, vb, 10, 8, -3, -1, 0.01) +
        lin('P1', '2000–2026', 'Brasil', 'Brasil', 100, vb, 10, 8, -3, -1, 0.01))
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
        quadro()                                               # segunda rodada: a cópia de 11/12 não pode mudar
        rows = list(csv.DictReader(open(os.path.join(sai, 'nao_inferioridade.csv'), encoding='utf-8')))
    finally:
        globals()['RAIZ'], globals()['SAI'], globals()['rastro'] = g_ant
    assert open(os.path.join(sai, 'NAO_INFERIORIDADE_2026-12-11.md'), encoding='utf-8').read().endswith('antigo\n')
    assert open(os.path.join(sai, 'nao_inferioridade_2026-12-11.csv'), encoding='utf-8').read() == 'antigo\n'
    dec = {(r['teste'], r['periodo']): r for r in rows}
    assert set(dec) == {('P2A', '2026'), ('P2A', '1961–2025'), ('P1', '2000–2012'), ('P1', '2000–2026')}, set(dec)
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
    assert '| P2A_quadro.csv | P2A | 2026 · DJF | executar onde não há veto | Nordeste (|viés| %) |' in md
    assert 'Linhas sem dado (n = 0 ou números vazios), fora da conta: 2 no total.' in md
'''
i = s.index("\n\nif __name__ == '__main__':")
s = s[:i] + NOVO.rstrip('\n') + s[i:]
open(p, 'w', encoding='utf-8').write(s)
print('ok: sintéticos')
