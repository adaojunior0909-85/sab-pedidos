# Fonte única do quadro "Validação" da página de pedido e do inventário registro/VALIDACOES_SAB.md (03/12/2026).
# Uso: python3 -c "import sys; sys.path.insert(0, 'pesquisa'); import quadro_validacoes as V; print(V.md())"
G = [
 ('1961–2025, estações e postos (as estações do INMET entram na base BR-DWGD: comparação não independente)', [
  ('626 estações convencionais do INMET', 'Diária', 'Temperatura máxima do ar', 'Erro médio absoluto de 0,33 °C; viés de −0,11 °C; r 0,99.', 'pesquisa/resultados_d23/RESULTADOS.md'),
  ('', 'Diária', 'Temperatura mínima do ar', 'Erro médio absoluto de 0,38 °C; viés de 0,00 °C; r 0,98.', ''),
  ('', 'Diária', 'Precipitação', 'r 0,78; detecta 91% dos dias com ≥ 1 mm (alarme falso de 34%) e 71% dos dias com ≥ 10 mm (alarme falso de 33%).', ''),
  ('', 'Mensal', 'Precipitação', 'Viés de −3,6 mm/mês (−2,9%); erro médio absoluto de 27,0 mm/mês; r 0,93.', ''),
  ('', 'Diária', 'Umidade relativa do ar', 'Erro médio absoluto de 4,5 pontos; viés de −0,5 ponto; r 0,89.', ''),
  ('', 'Diária', 'Déficit de pressão de vapor', 'Erro médio absoluto de 0,15 kPa; viés de +0,01 kPa; r 0,93.', ''),
  ('', 'Diária', 'Radiação solar', 'Erro médio absoluto de 1,62 MJ/m²; viés de −0,08 MJ/m² (−0,5%); r 0,91.', ''),
  ('', 'Diária', 'Velocidade do vento a 2 m', 'Erro médio absoluto de 0,57 m/s; viés de +0,01 m/s (+0,9%); r 0,69.', ''),
  ('', 'Diária', 'Evapotranspiração de referência', 'Erro médio absoluto de 0,38 mm; viés de +0,03 mm (+0,8%); r 0,93.', ''),
  ('Postos fora da interpolação (validação cruzada do BR-DWGD, 1961–2020; Xavier et al., 2022)', 'Diária', 'Precipitação', 'r 0,65; raiz do erro quadrático médio de 8,2 mm.', 'registro/ESTATISTICAS.md'),
  ('1.279 pluviômetros estáveis da ANA (2010–2024)', 'Mensal', 'Precipitação', 'Viés de −0,6% (IC 95%: −1,1% a 0,0%).', 'pesquisa/resultados_decisiva/RESULTADOS_D1.md'),
  ('7.929 postos da ANA, extremos (1961–2025)', 'Diária', 'Precipitação', 'Total igual ao dos postos (0%); o máximo de 1 dia fica 25% menor e o percentil 99, 35% menor: a grade de 11 km suaviza os extremos de um ponto.', 'pesquisa/resultados_d17/RESULTADOS.md'),
 ]),
 ('1961–2025, outras bases e satélites (independentes)', [
  ('CHIRPS, ERA5-Land, GLDAS, IMERG, PERSIANN e NASA POWER, nas mesmas estações do INMET', 'Diária', 'Precipitação', 'r do SAB de 0,72 a 0,85; das outras bases, de 0,28 a 0,53.', 'pesquisa/resultados_d23/BASES.md'),
  ('CHIRPS, por década (1981–2025)', 'Mensal', 'Precipitação', 'Viés de −0,5% a −4,3%; r das anomalias de 0,87 a 0,97.', 'pesquisa/resultados_historico/RESULTADOS.md'),
  ('TerraClimate, por década (1961–2025)', 'Mensal', 'Precipitação', 'Viés de −2,5% a +2,9% (até 2020); r das anomalias de 0,81 a 0,94.', 'pesquisa/resultados_historico/RESULTADOS.md'),
  ('', 'Mensal', 'Temperaturas máxima e mínima do ar', 'r das anomalias de 0,79 a 0,96 (máxima) e de 0,60 a 0,91 (mínima).', ''),
  ('', 'Mensal', 'Evapotranspiração de referência', 'r das anomalias de 0,47 a 0,88 (mediana de 0,81).', ''),
  ('Satélite SMAP L3 (2015–2026)', 'Diária', 'Umidade volumétrica do solo 0–5 cm', 'Viés de −0,038 m³/m³; r 0,63; r das anomalias de 0,37.', 'pesquisa/resultados_d13/ETAPA_A.md'),
  ('Satélite SMAP (2016–2021)', 'Mensal', 'Umidade volumétrica do solo 0–5 cm', 'Viés de −0,02 m³/m³; r das anomalias de 0,89 (Norte: 0,42).', 'pesquisa/resultados_solo_folha/RESULTADOS.md'),
  ('Satélite MODIS, temperatura de superfície de dia e de noite (2016–2021)', 'Mensal', 'Temperatura de superfície (folha) e do solo', 'r das anomalias de 0,80 nas duas; o nível difere (−7,0 °C e +6,8 °C) porque o satélite mede em outro horário.', 'pesquisa/resultados_solo_folha/RESULTADOS.md'),
  ('Satélite MOD16 (2016–2021)', 'Mensal', 'Evapotranspiração real', 'Viés de −8%; r das anomalias de 0,47 (Norte: 0,06). Usar como índice.', 'pesquisa/resultados_solo_folha/RESULTADOS.md'),
 ]),
 ('Água: vazão dos rios e balanço das bacias (independentes)', [
  ('Vazão de 512 rios (CAMELS-BR; Chagas et al., 2020), 1981–2018', 'Mensal', 'Escoamento superficial + subsuperficial', 'KGE de 0,31 e viés de −35% na versão entregue; com a correção E3 + R2, KGE de 0,44 e viés de −17%.', 'pesquisa/resultados_escoamento/RESULTADOS.md'),
  ('Vazão de 439 rios da ANA, 2019–2025 (dados nunca usados)', 'Mensal', 'Escoamento superficial + subsuperficial', 'KGE de 0,45; |viés| mediano de 30%.', 'pesquisa/resultados_d12/V4.md'),
  ('Balanço de 441 bacias (precipitação − vazão)', 'Anual', 'Evapotranspiração real', '939 mm/ano contra 939 mm/ano do balanço (mediana); |viés| mediano por bacia de 11,2%.', 'pesquisa/resultados_d14/V4.md'),
  ('Balanço hídrico completo das bacias', 'Anual', 'Precipitação, evapotranspiração real, escoamento e água do solo', 'Resíduo mediano de 40 mm/ano (+3% da precipitação).', 'pesquisa/resultados_d22/ETAPA_A.md'),
 ]),
 ('2026: comparação independente, com a versão em uso (ERA5-Land calibrado, V1.7)', [
  ('Estações convencionais do INMET', 'Diária', 'Temperatura máxima do ar', 'Erro médio absoluto de 1,16 °C; viés de −0,23 °C; r 0,93.', 'pesquisa/resultados_d23/medidas.csv'),
  ('', 'Diária', 'Temperatura mínima do ar', 'Erro médio absoluto de 1,27 °C; viés de −0,06 °C; r 0,88.', ''),
  ('', 'Diária', 'Umidade relativa do ar', 'Erro médio absoluto de 6,8 pontos; viés de −3,4 pontos; r 0,80.', ''),
  ('', 'Diária', 'Déficit de pressão de vapor', 'Erro médio absoluto de 0,27 kPa; viés de +0,10 kPa; r 0,83.', ''),
  ('', 'Diária', 'Precipitação', 'r 0,42; detecta 80% dos dias com ≥ 1 mm (alarme falso de 43%).', ''),
  ('', 'Média do período', 'Radiação solar', '18,35 contra 18,13 MJ/m²/dia (+1,2%); r 0,78.', 'registro/VALORES_ATUAIS_E_V18.md'),
  ('', 'Média do período', 'Velocidade do vento a 2 m', '1,37 contra 1,14 m/s (+21,0%); r 0,42.', ''),
  ('', 'Média do período', 'Evapotranspiração de referência', '4,19 contra 4,01 mm/dia (+4,5%); r 0,84.', ''),
  ('452 estações automáticas do INMET', 'Mensal', 'Precipitação', '116,7 contra 124,4 mm/mês (−6,2%).', 'registro/VALORES_ATUAIS_E_V18.md'),
  ('45 pluviômetros telemétricos da ANA no Sul', 'Mensal', 'Precipitação', '161,3 contra 167,7 mm/mês (−3,8%).', ''),
  ('Satélite CHIRPS (janeiro a setembro)', 'Total do período', 'Precipitação', '1.187 contra 1.260 mm (−5,8%); correlação espacial de 0,83 (em 2024, com dados observados: 0,86).', 'pesquisa/resultados_2026/RESULTADOS.md'),
  ('Vazão de 240 rios da ANA', 'Total do período', 'Escoamento superficial + subsuperficial', '154,7 contra 247,6 mm (mediana do viés por bacia: −41,1%).', 'registro/VALORES_ATUAIS_E_V18.md'),
  ('Satélite SMAP L3', 'Média do período', 'Umidade volumétrica do solo 0–5 cm', '0,252 contra 0,289 m³/m³ (−12,7%).', ''),
 ]),
 ('Previsão', [
  ('Dia do ERA5-Land calibrado que substitui o dia previsto', 'Diária, 1 a 15 dias', 'Todas', 'Em conferência desde 22/11/2026 (D8): os números entram aqui quando houver dias suficientes.', 'registro/ESTATISTICAS.md'),
 ]),
]
# Tabela única da página (03/12/2026, pedido do responsável): uma linha por variável, todas as fontes juntas.
# Colunas: variável | 1961–2025 diário | 1961–2025 mensal | 2026 em uso (V1.7, mensal) | 2026 com a V1.8 | referência.
# Origem: D23 (resultados_d23/RESULTADOS.md e medidas.csv), D13, D14 V4, D22, D9/D11, validar_solo_folha, D15 e
# resultados_cascata/METRICAS_COMPLETAS.md (E0 = V1.7; V18S = V1.8 com transição suave) com as verdades de
# registro/VALORES_ATUAIS_E_V18.md.
U = [
 ('Precipitação', '−0,12 mm/dia (−2,9%) · r 0,78', '−3,6 mm/mês (−2,9%) · r 0,93', '116,7 × 124,4 mm/mês (−6,2%) · r 0,84', '123,6 mm/mês (−0,6%)', 'Estações do INMET; 7.929 pluviômetros da ANA (total igual, r diário 0,76)'),
 ('Temperatura máxima do ar', '−0,11 °C · r 0,99', '−0,12 °C · r 0,99', '−0,20 °C · r 0,98', 'sem mudança', 'Estações convencionais do INMET'),
 ('Temperatura mínima do ar', '0,00 °C · r 0,98', '0,00 °C · r 0,98', '−0,17 °C · r 0,92', 'sem mudança', 'Idem'),
 ('Umidade relativa do ar', '−0,5 ponto · r 0,89', '−0,5 ponto · r 0,91', '−3,1 pontos · r 0,86', 'sem mudança', 'Idem'),
 ('Déficit de pressão de vapor', '+0,01 kPa · r 0,93', '0,00 kPa · r 0,94', '+0,07 kPa · r 0,89', 'sem mudança', 'Idem'),
 ('Radiação solar', '−0,08 MJ/m² (−0,5%) · r 0,91', '−0,09 MJ/m²/dia (−0,5%) · r 0,96', '18,35 × 18,13 MJ/m²/dia (+1,2%) · r 0,92', 'sem mudança', 'Idem (pela insolação)'),
 ('Velocidade do vento a 2 m', '+0,01 m/s (+0,9%) · r 0,69', '+0,01 m/s (+0,8%) · r 0,75', '1,37 × 1,14 m/s (+21,0%) · r 0,64', '1,27 m/s (+11,3%)', 'Idem'),
 ('Evapotranspiração de referência', '+0,03 mm (+0,8%) · r 0,93', '+0,03 mm/dia (+0,7%) · r 0,96', '4,19 × 4,01 mm/dia (+4,5%) · r 0,94', '4,15 mm/dia (+3,4%)', 'Idem (FAO-56 com os dados da estação)'),
 ('Escoamento superficial + subsuperficial', '—', 'KGE 0,31 (−35%); com a correção E3 + R2, 0,44 (−17%)', '154,7 × 247,6 mm no período (−37,5%) · KGE 0,21', '208,5 mm (−15,8%) · KGE 0,43', 'Vazão de 512 rios (1981–2018) e de 240 rios da ANA (2026)'),
 ('Evapotranspiração real', '—', '939 × 939 mm/ano (0%); por bacia, |viés| de 11,2%', '—', '—', 'Balanço de 441 bacias (precipitação − vazão, 2019–2025)'),
 ('Balanço hídrico das bacias', '—', 'Sobra de 40 mm/ano (+3% da precipitação)', '—', '—', 'Precipitação, evapotranspiração real, escoamento e água do solo'),
 ('Umidade volumétrica do solo 0–5 cm', '−0,038 m³/m³ · r 0,63', '−0,02 m³/m³ · r anom. 0,89', '0,252 × 0,289 m³/m³ (−12,7%) · r 0,67', 'sem mudança', 'Satélite SMAP'),
 ('Umidade volumétrica do solo 0–100 cm', '—', 'r anom. 0,70', '—', '—', 'TerraClimate (modelo)'),
 ('Temperatura de superfície (folha) e do solo', '—', 'r anom. 0,80', 'Nível: −0,8 °C (GLDAS) e +1,6 °C (MODIS)', '—', 'Satélite MODIS (mede em outro horário)'),
 ('Amplitude térmica, precipitação efetiva, transpiração e déficit hídrico', 'Seguem as variáveis de onde são calculadas.', '', '', '', ''),
 ('Previsão de 1 a 15 dias', 'Em conferência desde 22/11/2026 (D8): os números entram aqui quando houver dias suficientes.', '', '', '', ''),
]
NOTA = ('Em 1961–2025 as estações do INMET entram na base BR-DWGD, então a comparação mostra o melhor caso; 2026 é a '
        'comparação independente. A V1.8, correção de 2026 em avaliação e ainda não gravada (métricas de 03/12/2026), leva a '
        'precipitação de 116,7 para 123,6 mm/mês contra 124,4 mm/mês das estações automáticas do INMET (viés de −6,2% para '
        '−0,6%), o vento a 2 m de 1,37 para 1,27 m/s contra 1,14 m/s (+21,0% para +11,3%), a evapotranspiração de referência '
        'de 4,19 para 4,15 mm/dia contra 4,01 mm/dia (+4,5% para +3,4%) e o escoamento de 154,7 para 208,5 mm contra 247,6 mm '
        '(−37,5% para −15,8%; KGE de 0,21 para 0,43). Viés: SAB − referência; r: correlação (1 = acompanha perfeitamente); '
        'r anom.: correlação sem o ciclo do ano; KGE: índice de Kling-Gupta para rios (1 = perfeito).')


def html_unica():
    out = ['          <div class="val-rolar"><table class="val val-unica"><colgroup><col style="width:17%"><col style="width:16%"><col style="width:17%"><col style="width:18%"><col style="width:13%"><col></colgroup>',
           '            <thead><tr><th>Variável</th><th>1961–2025, diário</th><th>1961–2025, mensal</th><th>2026, versão em uso (V1.7)</th><th>2026 com a V1.8</th><th>Referência</th></tr></thead>',
           '            <tbody>']
    for r in U:
        if r[2] == '':
            out.append(f'              <tr><th scope="row">{r[0]}</th><td colspan="5">{r[1]}</td></tr>')
        else:
            out.append('              <tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{c.replace(" · r ", " ·&nbsp;r&nbsp;").replace(" · KGE ", " ·&nbsp;KGE&nbsp;")}</td>' for c in r[1:]) + '</tr>')
    out += ['            </tbody>', '          </table></div>']
    return '\n'.join(out)


def md_unica():
    L = ['| Variável | 1961–2025, diário | 1961–2025, mensal | 2026, versão em uso (V1.7) | 2026 com a V1.8 | Referência |',
         '|---|---|---|---|---|---|']
    for r in U:
        L.append('| ' + ' | '.join(c.replace('|', '\\|') for c in r) + ' |')
    return '\n'.join(L)


def html():
    out = []
    for tit, rows in G:
        out.append(f'              <tr class="val-grupo"><th colspan="4">{tit}</th></tr>')
        i = 0
        while i < len(rows):
            j = i + 1
            while j < len(rows) and rows[j][0] == '':
                j += 1
            for k in range(i, j):
                ref, esc, var, res, _ = rows[k]
                c = f'<td rowspan="{j - i}">{rows[i][0]}</td>' if k == i and j - i > 1 else (f'<td>{ref}</td>' if k == i else '')
                out.append(f'              <tr>{c}<td>{esc}</td><td>{var}</td><td>{res}</td></tr>')
            i = j
    return '\n'.join(out)

def md():
    L = ['# Validações do SAB: inventário (03/12/2026)', '',
         'Levantamento de todas as validações com resultado no GitHub (`sab-pedidos`, branch `validacoes-2`). O `sab-motor` só tem o motor',
         '(05a/05b, `rodar_motor.py`, README): nenhum resultado de validação. Este arquivo e o quadro "Validação" da página de pedido',
         '(2026.12.03l) saem da mesma lista: `pesquisa/quadro_validacoes.py` (funções `html_unica()`, `html()` e `md()`).', '',
         '## Tabela única (a da página)', '', md_unica(), '', NOTA, '', '## Inventário (cada número com o arquivo de origem)', '',
         '| Grupo | Referência | Escala | Variável | Resultado | Arquivo de origem |', '|---|---|---|---|---|---|']
    for tit, rows in G:
        ref = arq = ''
        for r in rows:
            ref = r[0] or ref; arq = r[4] or arq
            L.append(f'| {tit.split(" (")[0].split(":")[0]} | {ref} | {r[1]} | {r[2]} | {r[3]} | `{arq}` |')
    L += ['',
          '**Fora do quadro (estão nos arquivos):** resultados por região e por década (`pesquisa/resultados_d23/medidas.csv`), ',
          'previsão estendida de 16 a 90 dias (`pesquisa/resultados_rodada2/`, pesquisa, fora do produto), testes de decisão D9–D36 ',
          '(`registro/RESUMO_RESULTADOS.md`), cascata da V1.8 (`pesquisa/resultados_cascata/`), sensibilidade à resolução ',
          '(`pesquisa/resultados_resolucao/RESULTADOS.md`) e checagens da capa (`pesquisa/resultados_capa/`).', '',
          '**Tabela completa por variável, diário × mensal e 2026 à parte:** `registro/ESTATISTICAS.md` (atualizado em 03/12/2026, 18h50).']
    return '\n'.join(L) + '\n'
