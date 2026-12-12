NOVO = r'''def guardar_11_12():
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
          'Regras: `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`, §1 (fixadas antes de rodar), com as emendas 1 a 6. Só lê os '
          'quadros da lista fixa da emenda 5 (item 1.1); os números são os do D37 (bootstrap por blocos de 2°, Holm). '
          'Margens (emenda 1, 09/12/2026): |viés| 3 pontos; erro do R95p, do Rx1day e do p99 3 pontos; detecção e alarme falso '
          '≥ 1 mm 3 pontos (as do D37); KGE e NSE 0,05; r e r das anomalias 0,02; ETS 0,02; ubRMSE e |viés| da umidade do solo '
          '0,005 m³/m³; MAE e RMSE 5% do valor atual. Quadros separados por fonte (arquivo). Estações do ano não decidem: '
          'viram aviso no caso anual (emenda 5, item 1.3). Brasil com menos de 10 unidades: sem decisão (emenda 6, item 1). '
          'Sensibilidade: margens × 0,5 e × 2 e, pela emenda 12 do D37, o p de Benjamini e Hochberg no lugar do Holm (só '
          'informação); compara também a lista de estratos vetados. O quadro de 11/12 está guardado ao lado '
          '(`NAO_INFERIORIDADE_2026-12-11.md`).', '',
          '## Decisão por fonte, teste e período (casos anuais)', '',
          '| Variável | Fonte | Teste | Período | Decisão (margem do protocolo) | Vale para | Margem × 0,5 | Margem × 2 | Com BH (leitura) | Métrica principal no Brasil | Estratos com veto (tratamento individual) | Estratos pequenos sob aviso (< 10 unidades: região segue o clima de cada pixel; clima segue o Brasil) | Avisos das estações do ano | Linhas sem dado |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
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
        md.append(f'| {variavel(t)} | {fonte} | {t} | {per} | **{dec}**{marca} | {alc or "—"} | {d05} | {d2} | {dbh} | {mot} | '
                  f'{"; ".join(vet) or "—"} | {"; ".join(peq) or "—"} | {"; ".join(aves) or "—"} | {nsd} |')
        linhas_csv.append(dict(variavel=variavel(t), fonte=fonte, teste=t, periodo=per, decisao=dec, alcance=alc,
                               decisao_m05=d05, decisao_m2=d2, decisao_bh=dbh, principal=mot, vetados='; '.join(vet),
                               vetados_m05='; '.join(v05), vetados_m2='; '.join(v2), vetados_bh='; '.join(vbh),
                               pequenos='; '.join(peq), avisos_estacao='; '.join(aves), linhas_sem_dado=nsd))
        if familia(t) and not so_leitura:
            por_var.setdefault((familia(t), per), []).append(dict(teste=t, decisao=d, vetados=vet, classes=classes_brasil(g)))
    # [Emenda 6, item 2] grupo anual que decide e não tem nenhuma linha com dado
    vazios = sorted(k for k in sem_dado if decide(k[0], k[1]) and base_estacao(k[2])[1] is None and k not in anuais)
    for fonte, t, per in vazios:
        nsd = sem_dado[(fonte, t, per)]
        md.append(f'| {variavel(t)} | {fonte} | {t} | {per} | **sem dado** | {alcance(t, per) or "—"} | — | — | — | — | — | — | — | {nsd} |')
        linhas_csv.append(dict(variavel=variavel(t), fonte=fonte, teste=t, periodo=per, decisao='sem dado',
                               alcance=alcance(t, per), decisao_m05='', decisao_m2='', decisao_bh='', principal='',
                               vetados='', vetados_m05='', vetados_m2='', vetados_bh='', pequenos='', avisos_estacao='',
                               linhas_sem_dado=nsd))
    orfas = sorted(k for k in av_est if k not in anuais)
    if orfas:
        md += ['', '## Avisos de estação do ano sem caso anual no mesmo quadro', '']
        md += [f'- {f} · {t} · {per}: {"; ".join(av_est[(f, t, per)])}' for f, t, per in orfas]
    consol = [(v, per, sorted(i['teste'] for i in L2), *consolidar(L2)) for (v, per), L2 in sorted(por_var.items())]
    if consol:
        md += ['', '## Decisão por variável × período (evapotranspiração real: balanço com T4 e T5a do mesmo período, emenda 2)', '',
               '| Variável | Período | Testes | Decisão conjunta | Estratos vetados (soma dos testes) | Aviso |', '|---|---|---|---|---|---|']
        md += [f'| {v} | {per} | {", ".join(ts)} | **{c}** | {"; ".join(vet) or "—"} | {"; ".join(av) or "—"} |'
               for v, per, ts, c, vet, av in consol]
    extra_csv = []
    md += ['', '## Estações do ano (só aviso: emenda 5, item 1.3)', '',
           '| Fonte | Teste | Período | Resultado pela regra (não decide) | Estratos com veto |', '|---|---|---|---|---|']
    for (fonte, t, per), g in sorted(estac.items()):
        d, mot, vet = decisao_grupo(g)
        md.append(f'| {fonte} | {t} | {per} | {d} | {"; ".join(vet) or "—"} |')
        extra_csv.append(dict(papel='estação do ano (aviso)', fonte=fonte, teste=t, periodo=per, resultado=d,
                              principal=mot, vetados='; '.join(vet)))
    md += ['', '## Quadros fora da lista fixa (só leitura: emenda 5, item 1.1)', '',
           '| Fonte | Teste | Período | Resultado pela regra (não decide) | Estratos com veto |', '|---|---|---|---|---|']
    for (fonte, t, per), g in sorted(leitura.items()):
        d, mot, vet = decisao_grupo(g)
        md.append(f'| {fonte} | {t} | {per} | {d} | {"; ".join(vet) or "—"} |')
        extra_csv.append(dict(papel='só leitura', fonte=fonte, teste=t, periodo=per, resultado=d, principal=mot,
                              vetados='; '.join(vet)))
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
'''

import sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
i = s.index('def quadro():\n')
j = s.index('\n\n\n# ---------------------------------------------------------------- §2')
assert s.count('def quadro():\n') == 1
s = s[:i] + NOVO.rstrip('\n') + s[j:]
open(p, 'w', encoding='utf-8').write(s)
print('ok: quadro() trocado')
