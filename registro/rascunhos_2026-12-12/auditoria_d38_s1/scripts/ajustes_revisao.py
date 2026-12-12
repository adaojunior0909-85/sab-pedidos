"""Ajustes pedidos pela revisão decisor-sab de 12/12: contagem de linhas sem dado por grupo nas tabelas de estações e de
leitura; unidade do T5b (mensal); testes do grupo anual sem dado, do aviso de estação sem caso anual e da cópia de 11/12."""
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()


def troca(velho, novo):
    global s
    assert s.count(velho) == 1, (s.count(velho), velho[:90])
    s = s.replace(velho, novo)


troca("""    if metrica in ('MAE', 'RMSE', 'ubRMSE', '|viés| (unidade)'):
        return UNIDADE_VAR.get(teste[:1], '')""",
      """    if metrica in ('MAE', 'RMSE', 'ubRMSE', '|viés| (unidade)'):
        if teste.startswith('T5b'):
            return 'mm/mês'                          # [12/12] o T5b é mensal (resultados_d37/T5.md:179 e 187)
        return UNIDADE_VAR.get(teste[:1], '')""")
for tit in ('Estações do ano (só aviso: emenda 5, item 1.3)', 'Quadros fora da lista fixa (só leitura: emenda 5, item 1.1)'):
    troca(f"""    md += ['', '## {tit}', '',
           '| Fonte | Teste | Período | Resultado pela regra (não decide) | Estratos com veto |', '|---|---|---|---|---|']""",
          f"""    md += ['', '## {tit}', '',
           '| Fonte | Teste | Período | Resultado pela regra (não decide) | Estratos com veto | Linhas sem dado |',
           '|---|---|---|---|---|---|']""")
troca("""        md.append(f'| {fonte} | {t} | {per} | {d} | {"; ".join(vet) or "—"} |')
        extra_csv.append(dict(papel='estação do ano (aviso)', fonte=fonte, teste=t, periodo=per, resultado=d,
                              principal=mot, vetados='; '.join(vet)))""",
      """        nsd = sem_dado.get((fonte, t, per), 0)
        md.append(f'| {fonte} | {t} | {per} | {d} | {"; ".join(vet) or "—"} | {nsd} |')
        extra_csv.append(dict(papel='estação do ano (aviso)', fonte=fonte, teste=t, periodo=per, resultado=d,
                              principal=mot, vetados='; '.join(vet), linhas_sem_dado=nsd))""")
troca("""        md.append(f'| {fonte} | {t} | {per} | {d} | {"; ".join(vet) or "—"} |')
        extra_csv.append(dict(papel='só leitura', fonte=fonte, teste=t, periodo=per, resultado=d, principal=mot,
                              vetados='; '.join(vet)))""",
      """        nsd = sem_dado.get((fonte, t, per), 0)
        md.append(f'| {fonte} | {t} | {per} | {d} | {"; ".join(vet) or "—"} | {nsd} |')
        extra_csv.append(dict(papel='só leitura', fonte=fonte, teste=t, periodo=per, resultado=d, principal=mot,
                              vetados='; '.join(vet), linhas_sem_dado=nsd))""")
# testes sintéticos: estação com linha vazia; grupo anual sem dado; aviso de estação sem caso anual; cópia que não sobrescreve
troca("""        lin('P2A', '2026 · DJF', 'região', 'Nordeste', 30, vb, 20, 26, 2, 9, 0.01) +""",
      """        lin('P2A', '2026 · DJF', 'região', 'Nordeste', 30, vb, 20, 26, 2, 9, 0.01) +
        vazia('P2A', '2026 · DJF', 'região', 'Norte', vb) +""")
troca("""    open(os.path.join(qd, 'P1_quadro.csv'), 'w', encoding='utf-8').write(
        cab + lin('P1', '2000–2012', 'Brasil', 'Brasil', 100, vb, 10, 8, -3, -1, 0.01) +
        lin('P1', '2000–2026', 'Brasil', 'Brasil', 100, vb, 10, 8, -3, -1, 0.01))""",
      """    open(os.path.join(qd, 'P1_quadro.csv'), 'w', encoding='utf-8').write(
        cab + lin('P1', '2000–2012', 'Brasil', 'Brasil', 100, vb, 10, 8, -3, -1, 0.01) +
        lin('P1', '2000–2026', 'Brasil', 'Brasil', 100, vb, 10, 8, -3, -1, 0.01) +
        lin('P1', '2013–2025 · JJA', 'região', 'Norte', 30, vb, 10, 15, 2, 8, 0.01))    # estação sem caso anual
    open(os.path.join(qd, 'P2_quadro.csv'), 'w', encoding='utf-8').write(
        cab + vazia('P2', '2026', 'Brasil', 'Brasil', vb) + vazia('P2', '2026', 'região', 'Sul', vb))   # anual sem dado""")
troca("""        quadro()                                               # segunda rodada: a cópia de 11/12 não pode mudar
        rows""",
      """        open(os.path.join(sai, 'NAO_INFERIORIDADE.md'), 'w', encoding='utf-8').write(
            '# D38 §1: decisões pela não inferioridade, sobre os quadros do D37 (11/12/2026 09:00, Brasília)\\nnovo\\n')
        quadro()                                               # segunda rodada: a cópia de 11/12 não pode mudar
        rows""")
troca("""    assert set(dec) == {('P2A', '2026'), ('P2A', '1961–2025'), ('P1', '2000–2012'), ('P1', '2000–2026')}, set(dec)""",
      """    assert set(dec) == {('P2A', '2026'), ('P2A', '1961–2025'), ('P1', '2000–2012'), ('P1', '2000–2026'),
                        ('P2', '2026')}, set(dec)
    assert dec[('P2', '2026')]['decisao'] == 'sem dado' and dec[('P2', '2026')]['linhas_sem_dado'] == '2'
    assert dec[('P2', '2026')]['alcance'].startswith('releitura de 2026')
    assert '## Avisos de estação do ano sem caso anual no mesmo quadro' in md
    assert '- P1_quadro.csv · P1 · 2013–2025: JJA:' in md
    assert '| P2A_quadro.csv | P2A | 2026 · DJF | executar onde não há veto | Nordeste (|viés| %) | 1 |' in md""")
troca("""    assert '| P2A_quadro.csv | P2A | 2026 · DJF | executar onde não há veto | Nordeste (|viés| %) |' in md
    assert 'Linhas sem dado (n = 0 ou números vazios), fora da conta: 2 no total.' in md""",
      """    assert 'Linhas sem dado (n = 0 ou números vazios), fora da conta: 5 no total.' in md
    assert unidade('T5b r: Et → Eb', 'MAE') == 'mm/mês' and unidade('T5a', 'MAE') == 'mm/ano'""")
open(p, 'w', encoding='utf-8').write(s)
print('ok: ajustes da revisão')
