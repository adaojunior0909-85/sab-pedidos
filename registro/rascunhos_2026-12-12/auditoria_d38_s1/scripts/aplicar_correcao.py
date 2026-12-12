"""Aplica a correção do item A do parecer (emenda 5 §1, emenda 1 item 1, emenda 6) a uma cópia do d38.py.
Uso: python3 -I aplicar_correcao.py <d38_original.py> <d38_corrigido.py>. Cada troca tem de casar exatamente uma vez."""
import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()


def troca(velho, novo):
    global s
    n = s.count(velho)
    assert n == 1, (n, velho[:80])
    s = s.replace(velho, novo)


# 0. cabeçalho
troca("#     D38_SINTETICO=1 python pesquisa/sab_v2/d38.py   (só os testes sintéticos)\n",
      "#     D38_SINTETICO=1 python pesquisa/sab_v2/d38.py   (só os testes sintéticos)\n"
      "# [12/12/2026] §1 refeito pela emenda 5, item 1 (lista fixa de quadros; estações do ano viram aviso; o quadro de 11/12\n"
      "# fica guardado ao lado), pela emenda 1, item 1 (margem de detecção e alarme falso do D37) e pela emenda 6 (Brasil com\n"
      "# menos de 10 unidades; grupo sem dado; alcance do P1; precipitação de 2026). classificar() não muda (o v19r.py o usa).\n")

# 1. margens de detecção e alarme falso (D37, d37_aprovacao.py QUADRO: 3 pontos), emenda 1 item 1
troca("'ETS ≥ 1 mm': 0.02, 'ETS ≥ 10 mm': 0.02, 'ETS ≥ 20 mm': 0.02, 'ETS ≥ 50 mm': 0.02, 'r das anomalias': 0.02}",
      "'ETS ≥ 1 mm': 0.02, 'ETS ≥ 10 mm': 0.02, 'ETS ≥ 20 mm': 0.02, 'ETS ≥ 50 mm': 0.02, 'r das anomalias': 0.02,\n"
      "              # [12/12/2026, emenda 1 item 1] as do D37 (d37_aprovacao.py, QUADRO 'pod' e 'far': 3 pontos)\n"
      "              'detecção ≥ 1 mm %': 3.0, 'alarme falso ≥ 1 mm %': 3.0}")
troca("                'erro do p99 %'}\n",
      "                'erro do p99 %', 'alarme falso ≥ 1 mm %'}         # detecção: maior é melhor\n")

# 2. rótulos e unidade (N11, N12)
troca("            'T5': 'evapotranspiração real × balanço hídrico', 'P': 'precipitação', 'U': 'umidade do solo 0–5 cm'}",
      "            'T5a': 'evapotranspiração real × GLEAM (T5a)', 'T5b': 'transpiração × GLEAM (T5b, só leitura)',\n"
      "            'P': 'precipitação', 'U': 'umidade do solo 0–5 cm'}")
troca("UNIDADE_VAR = {'B': 'mm/mês', 'T': 'mm/mês', 'P': 'mm/dia', 'U': 'm³/m³'}",
      "UNIDADE_VAR = {'B': 'mm/mês', 'T': 'mm/ano', 'P': 'mm/dia', 'U': 'm³/m³'}   # [12/12] T1 a T5a são anuais (ano hidrológico)")
troca("PERIODO_LOCAL = {'B1': '2019–2025', 'B2': '1961–1979', 'T1': '2020–2025', 'U1': '2026'}\n",
      "PERIODO_LOCAL = {'B1': '2019–2025', 'B2': '1961–1979', 'T1': '2020–2025', 'U1': '2026',\n"
      "                 'B5': '2001–2018'}                  # [12/12] B5: grupos 5–9 em 2001–2018 (resultados_d37/B5.md:3)\n"
      "\n"
      "# [12/12/2026, emenda 5, item 1.1] Lista fixa dos quadros que decidem: arquivo → testes (None = todos os testes do arquivo).\n"
      "# Ficam como leitura: U2b (anos do ajuste), U1 e U2 antigos (LOCAL e HIST, superados pelo U_quadro.csv de 10/12) e T5b.\n"
      "# O T4 entra inteiro: o 'T4 MGB (CAMELS-BR)' da emenda 13 do D37 decide quando estiver no quadro.\n"
      "QUADROS_DECIDEM = {'B5_quadro.csv': None, 'HIST_quadro.csv': ('B3', 'B4', 'T2', 'T3'),\n"
      "                   'LOCAL_quadro.csv': ('B1', 'B2', 'T1'), 'P1_quadro.csv': None, 'P2_quadro.csv': None,\n"
      "                   'P2A_quadro.csv': None, 'T4_quadro.csv': None, 'T5_quadro.csv': ('T5a',),\n"
      "                   'U_quadro.csv': ('U1', 'U2')}\n"
      "\n"
      "# [12/12/2026, emenda 6, itens 3 e 4] Alcance de cada grupo da precipitação (fonte, teste, período). P1: D37 §4 (correção\n"
      "# medida só sobre a base ERA5-Land que não melhora no P2 fica só para 2026 e a previsão); 2000–2026 não é período fixado e\n"
      "# contém os anos do ajuste do X7reg (2000–2012); 2026: P1, P2 e P2A não se juntam e a decisão vai à releitura de 2026.\n"
      "ALCANCE = {('P1', '2000–2012'): 'só 2026 e previsão (D37 §4: o P2 não melhora no histórico)',\n"
      "           ('P1', '2013–2025'): 'só 2026 e previsão (D37 §4: o P2 não melhora no histórico)',\n"
      "           ('P1', '2026'): 'releitura de 2026 da fase 2 (emenda 6, item 4)',\n"
      "           ('P2', '2026'): 'releitura de 2026 da fase 2 (emenda 6, item 4)',\n"
      "           ('P2A', '2026'): 'releitura de 2026 da fase 2 (emenda 6, item 4)'}\n"
      "SO_LEITURA_PERIODO = {('P1', '2000–2026'): 'só leitura (emenda 6, item 3: período não fixado, com os anos do ajuste do X7reg)'}\n"
      "\n"
      "\n"
      "def periodo_local(teste):\n"
      "    for k in sorted(PERIODO_LOCAL, key=len, reverse=True):\n"
      "        if teste.startswith(k):\n"
      "            return PERIODO_LOCAL[k]\n"
      "    return '—'\n"
      "\n"
      "\n"
      "def decide(fonte, teste):\n"
      "    \"\"\"[Emenda 5, item 1.1] True se a linha está na lista fixa dos quadros que decidem.\"\"\"\n"
      "    if fonte not in QUADROS_DECIDEM:\n"
      "        return False\n"
      "    ts = QUADROS_DECIDEM[fonte]\n"
      "    return ts is None or teste in ts\n"
      "\n"
      "\n"
      "def base_estacao(periodo):\n"
      "    \"\"\"'2000–2012 · DJF' → ('2000–2012', 'DJF'); '2026' → ('2026', None).\"\"\"\n"
      "    if ' · ' in periodo:\n"
      "        b, e = periodo.split(' · ', 1)\n"
      "        return b, e\n"
      "    return periodo, None\n")

# 3. leitura: conta o que sai sem dado e marca o que decide
troca("""def ler_quadros():
    \"\"\"[07/12/2026] Linhas sem unidade (n = 0: estrato sem dado, como Norte no DJF do P2A) vêm com os números vazios:
    ficam de fora (antes derrubavam a leitura).\"\"\"
    linhas = []""",
      """def ler_quadros():
    \"\"\"[07/12/2026] Linhas sem unidade (n = 0: estrato sem dado, como Norte no DJF do P2A) vêm com os números vazios:
    ficam de fora (antes derrubavam a leitura).
    [12/12/2026, emenda 6, item 2] Devolve (linhas, sem_dado): sem_dado conta, por (fonte, teste, período), as linhas que
    ficaram de fora; cada linha leva 'decide' (emenda 5, item 1.1).\"\"\"
    linhas = []
    sem_dado = {}""")
troca("""            n = _num(x.get('n'))
            if not (n > 0) or any(v != v for k, v in nums.items() if k != 'ph'):
                continue""",
      """            n = _num(x.get('n'))
            if not (n > 0) or any(v != v for k, v in nums.items() if k != 'ph'):
                k = (os.path.basename(f), x['teste'], x.get('periodo') or periodo_local(x['teste']))
                sem_dado[k] = sem_dado.get(k, 0) + 1
                continue""")
troca("            per = x.get('periodo') or PERIODO_LOCAL.get(x['teste'], '—')\n",
      "            per = x.get('periodo') or periodo_local(x['teste'])\n")
troca("""            linhas.append(dict(fonte=os.path.basename(f), teste=x['teste'], periodo=per, estrato=est,
                               valor=x['valor'], n=int(n), metrica=x['metrica'], d37=x['situacao'],
                               pbh=pbh if pbh == pbh else nums['ph'], **nums))
    return linhas""",
      """            linhas.append(dict(fonte=os.path.basename(f), teste=x['teste'], periodo=per, estrato=est,
                               valor=x['valor'], n=int(n), metrica=x['metrica'], d37=x['situacao'],
                               pbh=pbh if pbh == pbh else nums['ph'], decide=decide(os.path.basename(f), x['teste']),
                               **nums))
    return linhas, sem_dado""")

# 4. Brasil com menos de 10 unidades (emenda 6, item 1)
troca("""    elif cp in ('melhora', 'nao_inferior') and veto_br:
        d = 'tratar individualmente (o Brasil piora em outra métrica)'
    else:""",
      """    elif cp in ('melhora', 'nao_inferior') and veto_br:
        d = 'tratar individualmente (o Brasil piora em outra métrica)'
    elif cp == 'pequeno':
        d = f"sem decisão (amostra pequena no Brasil, n = {p['n']})"   # [12/12/2026] emenda 6, item 1
    else:""")

open(dst, 'w', encoding='utf-8').write(s)
print('ok: trocas aplicadas em', dst)
