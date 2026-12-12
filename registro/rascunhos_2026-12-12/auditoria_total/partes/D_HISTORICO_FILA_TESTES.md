# Frente D — dados históricos 1961–2025, 2026 (pesquisa fora do sab_v2), fila e testes

Auditoria só de leitura. Clones:
- sab-pedidos: ramo validacoes-2, 4cadc24.
- sab-motor: main dc37e5e; origin/claude/tender-maxwell-6ka6dt para a V1.8.

Nada foi alterado nos clones. Os testes rodaram numa cópia em /tmp, feita com `git archive HEAD`. Nada rodou no Earth Engine.

Resumo dos achados: **crítico 0 · alto 1 · médio 8 · baixo 8**.

---

## 1. Achados, por gravidade

### ALTO

#### D-01 — Análises do D37 sem `depois_de_ok` rodam sobre extração que falhou (JÁ CONHECIDO, NÃO CORRIGIDO)
- **Onde:**
  - `rotinas/conferencia/fila.py:879-893` (pode);
  - tarefas em `fila.py:629` (d37_p2), `:638` (d37_m1_analise), `:648` (d37_u_analise), `:672` (d37_t5), `:686` (d37_t4), `:702` (d37_e13), `:705` (d37_s_extrair), `:708` (d37_s);
  - também `:367` (d29_incerteza), `:200` (por_mes), `:203` (metricas).
  - Em `REVISAO_CONFERENCIAS.md` o problema estava citado como fila.py:642 e :702; as linhas mudaram.
- **Evidência:**
  - `fila.py:888` `falta = [x for x in antes if sit[x] not in ('ok', 'falhou')]`
  - `fila.py:891-893` `falhou = [...]` / `if falhou and t.get('depois_de_ok'): return False, ...`
  - `fila.py:708-709`: d37_s tem `'depois_de': 'd37_s_extrair'` e nenhum `depois_de_ok`.
  - Contagem no TAREFAS atual: 34 tarefas têm `depois_de` sem `depois_de_ok`.
  - O caso já aconteceu, no estado `fila_estado_d37_u_celulas_d37_s_extrair_d37_s.json`:
    - d37_s_extrair: `falhou`, 07/12 04:19;
    - d37_s: `ok`, 07/12 04:20.
    - Foi refeito em 09/12, no arquivo `fila_estado_d37_s_extrair_d37_s.json`, as duas `ok`.
- **Por que é falha:** uma análise que alimenta a aprovação da V2 termina "ok" sobre dados incompletos. O resumo e o painel mostram ok.
- **Agravante:** `testes/teste_fila.py:59` consagra o comportamento: `confere(f.pode(b, {'a': {'situacao': 'falhou'}}, ...)[0], 'depois_de: anterior falhou também libera')`. Nenhum teste confere que as análises reais do TAREFAS têm `depois_de_ok`.
- **Correção sugerida:**
  - tornar `depois_de_ok` o padrão (falhou segura). Deixar uma marca explícita (`aceita_falha: True`) só nas poucas tarefas que de fato toleram falha.
  - Acrescentar ao teste_fila uma verificação sobre o TAREFAS real: toda tarefa cujo cmd contém `analise` ou cujo `resultado` é `.md` precisa ter `depois_de_ok`.

### MÉDIO

#### D-02 — `depois_de_ok` aceita dependência "ok" que ficou velha: a etapa de antes foi refeita depois dela (NOVO)
- **Onde:** `fila.py:879-893` e `fila.py:804-818` (situacao_dep). Cadeia v19r em `fila.py:544-552`.
- **Evidência:**
  - `fila.py:546-552`: v19r_ensaio `'depois_de': 'v19r_analise', 'depois_de_ok': True`; v19r_asset `'depois_de': 'v19r_ensaio', 'depois_de_ok': True`.
  - Estados atuais:
    - v19r_ensaio: `ok`, fim 09/12 15:27 (arquivo `..._v19r_baixar_..._v19r_conferir.json`);
    - v19r_analise: refeita `ok`, fim 11/12 04:46 (arquivo `..._v19r_analise_v19r_asset_...json`);
    - v19r_asset: rodou de novo, ok 11/12 17:44 e depois `rodando` desde 11/12 20:04.
  - O asset foi liberado por um ensaio que conferiu a análise antiga.
- **Por que é falha:** pode() olha só a situação da dependência, não se ela terminou depois da dependência dela. Uma etapa refeita não invalida as etapas seguintes que já estavam ok.
- **Gravidade:** médio. O asset é só SAB_SIM; para SAB_V1 vale o "pode" do responsável.
- **Correção sugerida:** em pode(), exigir `_quando(dep) >= _quando(dep_da_dep)` ao longo da cadeia. Ou, ao refazer uma tarefa, voltar para `pendente` as que dependem dela.

#### D-03 — Gancho `estado_sab.py` na main ainda fixa o ano 2026 (NOVO)
- **Onde:** `origin/main:.claude/hooks/estado_sab.py:20-27`. Último commit desse arquivo na main: de0fab21, 09/12. No validacoes-2 já existe `quando(e, agora)` (`.claude/hooks/estado_sab.py:21-29`).
- **Evidência (main):** `return datetime.strptime(f"2026/{e[k]}", "%Y/%d/%m %H:%M")`.
- **Por que é falha:**
  - O SessionStart roda a cópia do ramo aberto, que por padrão é a main.
  - A partir de janeiro de 2027, uma marca "03/01" vira 03/01/2026 e perde para "28/12". O resumo inicial, em que a regra 12 se apoia, mostra o estado velho como o mais novo.
  - O commit b450588 e o teste_virada_ano.py corrigiram só o validacoes-2.
- **Correção sugerida:** levar o `quando` novo do gancho para a main antes de 01/01/2027, e também o workflow `rotina_conferencia.yml`: na main ele não tem a entrada `so`, como confirmado com `git show origin/main:...`.

#### D-04 — `ler()` junta os arquivos de estado em ordem arbitrária e ignora JSON corrompido em silêncio (NOVO)
- **Onde:** `fila.py:770-777`.
- **Evidência:**
  - `for arq in sorted(glob.glob(...'fila_estado*.json')), key=lambda a: a == ARQ_ESTADO):` — a chave só põe o arquivo da própria cadeia por último. Entre os outros, vale a ordem do glob, não o horário.
  - `except (OSError, ValueError): pass`.
  - `situacao_dep` (`:804-818`) só corrige a ordem para arquivos cujo nome contém o id da dependência (`x not in os.path.basename(arq)`).
  - Hoje há 13 tarefas com situações diferentes entre arquivos: cascata_e0_testes, v18e_ensaio, k26_rodada2 (`rodando` velho em fila_estado.json, de 29/11), d37_s_extrair, d37_u_hist, m7reg_asset, v19r_*, entre outras.
- **Por que é falha:**
  - Uma dependência que não dá nome a nenhuma cadeia pode ser lida de um arquivo velho: ok ou falhou de outra rodada.
  - Um arquivo corrompido, por exemplo num conflito de merge, some sem aviso, e a tarefa volta a parecer "sem situação".
- **Correção sugerida:** juntar entrada por entrada pelo `_quando` mais novo, como já faz `situacao_dep`, e registrar no LOG o arquivo que não abriu.

#### D-05 — `subir()` usa `pull --rebase -X theirs` com `ok=True`: falha silenciosa, e o lado do robô ganha os conflitos (NOVO)
- **Onde:** `fila.py:866` (`git('pull', '-q', '--rebase', '-X', 'theirs', 'origin', ramo, ok=True)`). O mesmo padrão aparece em `fila.py:951` e `:980` e em `rotinas/conferencia/vigia_fila.py:154` (estes três sem reabrir a linha agora; ver parte 4).
- **Evidência:**
  - Num rebase, "theirs" são os commits locais que estão sendo reaplicados. Num conflito em `registro/` ou `REGISTRO_GERAL.md`, vence a versão do job.
  - Se os 5 pushes falham, o laço (`:865-876`) termina sem erro nem aviso.
- **Por que é falha:**
  - Uma edição manual do registro pode ser sobrescrita por um job.
  - Um resultado pode não subir, sem alerta: o estado fica ok no runner e pendente no repositório.
- **Correção sugerida:**
  - Fora de `rotinas/conferencia/fila_estado*`, não usar `-X theirs`.
  - Após o 5º push falho, sair com erro, ou abrir aviso pela issue de alertas.

#### D-06 — D20 usou a banda errada do ERA5-Land para a transpiração (NOVO)
- **Onde:** `pesquisa/solo/d20_extrair.py:19-20`.
- **Evidência:**
  - `'transp': 'evaporation_from_vegetation_transpiration'`.
  - Pela convenção do próprio projeto (`registro/PADRAO_NOMES_SAB_V2.md:65-67`: "Transpiração da vegetação: vem da banda evaporation_from_bare_soil_sum ... três componentes ... estão trocados"), essa banda é a evaporação de águas abertas.
  - `pesquisa/resultados_d20/RESULTADOS.md:14`: "transp +31.33%". As outras variáveis mudam menos de 0,5%.
- **Por que é falha:** a condição 3 do D20 (médias mudam ≤ ±1%) falhou por causa de uma variável que não é a transpiração.
- **Gravidade:** médio. A decisão final ("fica J0") não muda, porque as condições 1 e 2 também falharam (`RESULTADOS.md`, tabela de condições). Mas o número +31% está registrado como se fosse da transpiração.
- **Correção sugerida:** trocar para `evaporation_from_bare_soil`, refazer só a linha da transpiração e anotar no RESULTADOS.

#### D-07 — MOD16 mensal somado pelo início do composto de 8 dias (NOVO; inferência)
- **Onde:** `pesquisa/validar_multifonte.py:133-141` (ref_mod16), chamado em `:170-180` com `ini` = dia 1 do mês e `fim` = dia 1 do mês seguinte.
- **Evidência:**
  - `c = ee.ImageCollection('MODIS/061/MOD16A2GF').filterDate(ini, fim)` e `.multiply(0.1)).sum()`.
  - filterDate pega os compostos que começam no mês. Cada um cobre 8 dias, o último do ano 5 ou 6.
- **Por que é falha (inferência, sem rodar no EE):**
  - O "mês" do MOD16 cobre de 24 a 32 dias, conforme caiam 3 ou 4 inícios no mês, e invade o mês seguinte.
  - O SAB, somado no mês civil, é comparado com um total de até ±25% de diferença de duração.
- **Correção sugerida:** ponderar cada composto pela fração de dias dentro do mês, ou converter para mm/dia (÷ dias do composto) e multiplicar pelos dias do mês.

#### D-08 — BR-DWGD: máscara só pela chuva; nas bandas de 8 bits o valor cru 0 vira negativo ou UR 0% (NOVO; não conferido no EE)
- **Onde:**
  - `sab_pedido.py:1014-1034` (`_brdwgd_do_dia`; a cópia antiga em `entrega/extras/.../sab_pedido.py:889-910` é igual);
  - os mesmos coeficientes em `rotinas/k26/K26_auditoria_final.py:1068-1069` e `:1158-1159` e em `pesquisa/extrair_dados.py:114-115`.
- **Evidência:**
  - `ok = br.select('pr').gt(-32768)` e `dec(b, e, a)` = `updateMask(ok).multiply(e).add(a)`.
  - `rh = dec('RH', 0.39370079, -0.393701).clamp(0, 100)`.
  - Nos metadados do asset (`pesquisa/resultados_brdwgd/metadados.csv`), ADD = −MULT para ET, RH e u2: o cru 1 vale 0, o que sugere o cru 0 reservado para "sem dado".
- **Por que é falha (risco):**
  - Se o asset não marcar o cru 0 como mascarado e a chuva for válida, o pixel sai com:
    - ET = −0,051;
    - u2 = −0,059;
    - Rs = −0,057;
    - UR = 0% (após o clamp), daí VPD = es.
  - Isso não foi conferido: não abri um pixel cru no EE.
- **Correção sugerida:** conferir no EE se há cru 0 nas bandas de 8 bits com pr válido. Se houver, mascarar cada banda pelo próprio valor sem dado.

#### D-09 — Testes da fila e da virada do ano não rodam em nenhum workflow (NOVO)
- **Onde:** `.github/workflows/*.yml`.
  - Só `testes/teste_sab_xlsx.py` (converter_xlsx.yml:48) e `testes/teste_sab_pedido.py` (pedido_sab.yml:47, verificar_correcao.yml:29, verificar_rs_impossivel.yml:30) rodam.
  - Rodam também os dois `verificar_*_ee.py`.
- **Evidência:** `grep` por teste_fila, teste_virada_ano, teste_sequencia_v18s, teste_m7reg_sim, teste_tipos_v18e, teste_gravar_v18, teste_um_por_vez e teste_metricas em `.github/` não acha nada.
- **Por que é falha:** mudanças na fila, por exemplo no `_quando`, no pode() ou nos estados, podem quebrar os testes sem que ninguém veja. A correção da virada do ano depende de alguém rodar o teste à mão.
- **Correção sugerida:** um job leve (sem EE) que roda os testes sem dependência pesada a cada push em `rotinas/` ou `testes/`.

### BAIXO

#### D-10 — `_quando` só distingue um ano (NOVO)
- **Onde:** `fila.py:788-801`. O mesmo vale para `rodando_em_outra` (`fila.py:933-935`).
- **Evidência:**
  - `for ano in (agora.year, agora.year - 1)`.
  - Uma marca "dd/mm" sem ano com mais de um ano de idade é lida como do ano anterior.
- **Por que é falha:** num estado guardado por mais de 12 meses, a ordem fica errada. É improvável hoje.
- **Correção sugerida:** gravar o ano nas marcas novas (`%d/%m/%Y %H:%M`) e ler os dois formatos.

#### D-11 — `situacao_dep` filtra arquivos pelo nome contendo o id, por substring (NOVO)
- **Onde:** `fila.py:810`, `if arq == ARQ_ESTADO or x not in os.path.basename(arq): continue`.
- **Por que é falha:**
  - `d37_s` casa com `fila_estado_d37_s_extrair_...json`. Não faz mal ali, mas mostra que o filtro é por texto.
  - Um arquivo de cadeia sem o id no nome nunca entra na comparação: ver D-04.
- **Correção sugerida:** abrir todos os arquivos e comparar pelo `_quando`.

#### D-12 — Vazão mensal da ANA sem conferir se o mês está completo nem o status (NOVO)
- **Onde:** `pesquisa/escoamento/d12_d14_v4.py:92-109`. O mesmo padrão aparece em `pesquisa/escoamento/d33_parnaiba.py`, linhas 71-85 segundo a leitura anterior, sem reabrir agora.
- **Evidência:** `md = re.search(r'<Media>([^<]+)</Media>', x)` e `q * seg / (area_km2 * 1e6) * 1000`. A conversão está certa. Não se usa `MediaStatus` nem dias com dado.
- **Correção sugerida:** exigir status consistido ou um mínimo de dias no mês.

#### D-13 — `fim_sequencia.py` com texto fixo desatualizado (NOVO)
- **Onde:** `rotinas/conferencia/fim_sequencia.py:22` (`ESPERA_PODE = ('gravar a V1.8 no SAB_V1 ("pode gravar")', ...`) e `:107` (`'Nada foi gravado no SAB_V1; ...'`).
- **Por que é falha:** a V1.8 já foi gravada (04/12), e a frase "Nada foi gravado" é afirmada sem checagem. Um relatório gerado pode dizer o contrário do que aconteceu.
- **Correção sugerida:** tirar o item já feito e gerar a frase a partir do estado real, ou remover a frase.

#### D-14 — Exceções engolidas no K26 (NOVO)
- **Onde:** `pesquisa/k26/K26_v1_10.py:314-317` (`except Exception: pass` → `return pd.DataFrame()`) e `:1474-1478` (`except Exception: return None` na data do inventário).
- **Por que é falha:** um CSV ilegível vira tabela vazia, e datas ilegíveis viram None, sem aviso. A conferência pode concluir "nada a apontar".
- **Correção sugerida:** registrar no LOG e contar as linhas perdidas no relatório.

#### D-15 — `decisiva_d1.py`: cobertura por UF depende da ordem e do limite (NOVO)
- **Onde:** `pesquisa/decisiva_d1.py:28` (`MAX_UF = 150`) e `:114` (`if n_ok >= MAX_UF:`).
- **Por que é falha:**
  - As UFs com muitos postos param em 150 na ordem do código.
  - Com a ANA fora do ar, o script segue com as UFs que já leu, em ordem alfabética.
  - Em consultados.csv (leitura anterior): AC e RO com 0 postos estáveis. O "Brasil" fica pesado para algumas UFs.
- **Correção sugerida:** sortear dentro da UF e parar com erro se alguma UF não respondeu.

#### D-16 — O gancho lista "rodando" sem filtro de idade e corta a saída em 9500 caracteres (NOVO)
- **Onde:** `.claude/hooks/estado_sab.py:64` e `:81` (grupos rodando e falhou) e `:110` (`saida("\n".join(linhas)[:9500])`).
- **Por que é falha:**
  - Um `rodando` velho, como o k26_rodada2 de 29/11 em fila_estado.json, aparece como em andamento. A fila usa VELHO_H = 6 (`fila.py:916`), mas o gancho não.
  - O corte pode esconder o fim da lista. A simulação de hoje deu cerca de 6300 caracteres, então hoje não corta.
- **Correção sugerida:** aplicar o mesmo VELHO_H no gancho e avisar quando cortar.

#### D-17 — `rotinas/estado.py`: `e['resumo'][0]` com resumo vazio (NOVO, menor)
- **Onde:** `rotinas/estado.py`. Linha não reaberta nesta passagem; ver parte 4.
- **Por que é falha:** um resumo vazio derruba a geração do PAINEL.
- **Correção sugerida:** `(e.get('resumo') or [''])[0]`.

---

## 2. Situação dos itens já conhecidos desta frente

| Item conhecido | Fonte | Situação | Onde está agora |
|---|---|---|---|
| Análises do D37 sem depois_de_ok rodam sobre extração que falhou | REVISAO_CONFERENCIAS.md (fila.py:642, :702) | **Não corrigido** | `fila.py:629-709` e pode() `:879-893`; teste_fila.py:59 consagra o comportamento (D-01) |
| Escala inteira do BR-DWGD (fator certo por variável) | AUDITORIA_UNIDADES_SAB.md | **Correto no código**: os coeficientes batem com BAND_*_MULT/ADD dos 65 anos 1961–2025 | `sab_pedido.py:1027-1034`; `K26_auditoria_final.py:1158-1159`; `extrair_dados.py:114-115`. Fica o risco D-08 (valor sem dado) |
| Sinal da evaporação do ERA5-Land | AUDITORIA_UNIDADES_SAB.md | **Correto** onde conferi | `pesquisa/escoamento/d12_extrair.py:101` (`multiply(-1000)`) |
| GLDAS W m-2 → mm e umidade do solo kg m-2 → m3 m-3 | AUDITORIA_UNIDADES_SAB.md | **Correto** | `pesquisa/validar_metodo_2026.py:185` (`0.0864 / 2.45`), `:195`, `:199-200` |
| Vento: média escalar (BR-DWGD) × módulo do vetor médio (ERA5) — pendência 3 | PADRAO_NOMES_SAB_V2.md:83-84; AUDITORIA_E3_D39 | **Aberto** | `validar_multifonte.py:108`, `d10/d10_etapa2.py:93-94`, `decisiva_d6h.py:97-98` |
| Janela da chuva das automáticas (10–10 × 12–12) e ANA 7h = 10 UTC — pendência 6 | AUDITORIA_E3_D39 | **Aberto**. d24_automaticas usa 12–12 de forma coerente com a grade 00–24 e uma defasagem única | ver parte 4 para o que não reabri |
| Item 2 do E3 (0,10 escolhido depois, regra 5) e defasagem dos pares ANA D+1 | AUDITORIA_E3_D39 | **Não reconferido** nesta passagem; os scripts QC do D39 são iguais aos do repositório, salvo 07_relatorio.py:49 (hash do commit) | — |
| Tabela RAZAO da V1.8 | — | **Igual** entre `pesquisa/decisiva_d5.py:30-43` e `sab-motor origin/claude/tender-maxwell-6ka6dt:05b_motor_sab_v1_8_GRAVACAO.py:955-975` | — |
| Virada do ano nas marcas dd/mm (commit b450588) | — | **Corrigido no validacoes-2**: fila `_quando`, encadear e gancho. **Não corrigido na main** (D-03) | teste_virada_ano.py passa, mas não testa `rodando_em_outra` nem a cópia da main |

Testes rodados (cópia em /tmp, sem EE):
- Passaram:
  - teste_fila;
  - teste_virada_ano;
  - teste_gravar_v18;
  - teste_um_por_vez;
  - teste_metricas;
  - teste_artefatos_grandes;
  - teste_resolucao_appeears;
  - teste_resolucao_modis;
  - teste_sequencia_v18s;
  - teste_sab_xlsx;
  - teste_sab_pedido.
- Não rodaram: teste_tipos_v18e (falta scipy) e teste_m7reg_sim (falta sklearn).
- `pesquisa/cascata/testes.py` não é teste de unidade: são as conferências E0–E3 no EE, chamadas pela fila (`fila.py:252`, `:277`, `:283`, `:290`, `:297`).

---

## 3. O que não consegui abrir ou conferir

- **Valor sem dado das bandas de 8 bits do BR-DWGD no EE** (D-08). Exige ler um pixel cru; a regra é não rodar nada no EE.
- **Convenção de acúmulo horário do ERA5-Land na janela J1 do D20.** O `filterDate` t−12h a t+12h pode estar defasado de 1 h.
- **Janela de leitura da ANA telemétrica** (ANA_TELE, `01_ler_fontes` do QC D39).
- **teste_tipos_v18e e teste_m7reg_sim.** Faltam scipy e sklearn, e a regra é não instalar pacotes.
- **Scripts que precisam do EE:** fumaca_sab_pedido.py, verificar_uma_variavel_ee.py, verificar_rs_impossivel_ee.py e as E0–E3 da cascata.
- **Revisão em profundidade ainda não feita:**
  - escoamento d9, d11 e hist (só conferi as conversões: ×1000 do ERA5 em `d9_extrair.py:49-51`, `d11_extrair.py:53-54`, `escoamento_camels.py:54-55`, todas corretas);
  - solo d15 e conferir_porosidade_gldas;
  - decisiva_d6c e d7;
  - d17_postos e d17_pixels.
- **Linhas citadas da leitura anterior e não reabertas nesta passagem:** fila.py:951 e :980, vigia_fila.py:154, d33_parnaiba.py:71-85 e a linha exata de estado.py (D-17).

---

## 4. Conferência das fontes

| Citação | Conferida agora |
|---|---|
| fila.py:770-777 (ler) | ✅ |
| fila.py:788-801 (_quando) | ✅ |
| fila.py:804-818 (situacao_dep), :810 | ✅ |
| fila.py:855-876 (subir), :866 | ✅ |
| fila.py:879-893 (pode), :888, :891-893 | ✅ |
| fila.py:916 (VELHO_H), :933-935 | ✅ |
| fila.py:25-26 (MAX_TENTATIVAS, MAX_PARCIAIS), :1099-1110 (rodar) | ✅ |
| fila.py:200, :203, :367, :544-552, :629, :638, :648, :672, :686, :702, :705, :708 | ✅ |
| fila.py:252, :277, :283, :290, :297 (cascata/testes.py) | ✅ |
| fila.py:951, :980; vigia_fila.py:154 | ❌ não reaberto |
| Estados v19r e d37_s nos fila_estado_*.json | ✅ |
| teste_fila.py:59 | ✅ |
| .claude/hooks/estado_sab.py:21, :29, :64, :81, :110 | ✅ |
| origin/main:.claude/hooks/estado_sab.py:20-27; commit de0fab21 | ✅ |
| origin/main:.github/workflows/rotina_conferencia.yml sem `so` | ✅ |
| .github/workflows (quais testes rodam) | ✅ |
| pesquisa/solo/d20_extrair.py:19-20 | ✅ |
| pesquisa/resultados_d20/RESULTADOS.md:14 e tabela de condições | ✅ |
| registro/PADRAO_NOMES_SAB_V2.md:65-67, :83-84 | ✅ |
| pesquisa/validar_multifonte.py:108, :133-141, :170-180 | ✅ |
| pesquisa/d10/d10_etapa2.py:93-94; pesquisa/decisiva_d6h.py:97-98 | ✅ |
| sab_pedido.py:1014-1034; cópia antiga :889-910 | ✅ |
| pesquisa/resultados_brdwgd/metadados.csv (MULT/ADD, 65 anos) | ✅ |
| rotinas/k26/K26_auditoria_final.py:1068-1069, :1158-1159; pesquisa/extrair_dados.py:114-115 | ✅ |
| pesquisa/validar_metodo_2026.py:185, :195, :199-200 | ✅ |
| pesquisa/escoamento/d12_extrair.py:101; d9_extrair.py:49-51; d11_extrair.py:53-54; escoamento_camels.py:54-55 | ✅ |
| pesquisa/escoamento/d12_d14_v4.py:92-109 | ✅ |
| pesquisa/escoamento/d33_parnaiba.py:71-85 | ❌ não reaberto |
| rotinas/conferencia/fim_sequencia.py:22, :107 | ✅ |
| pesquisa/k26/K26_v1_10.py:314-317, :1474-1478 | ✅ |
| pesquisa/decisiva_d1.py:28, :114 | ✅ |
| pesquisa/decisiva_d5.py:30-43 × sab-motor 05b_motor_sab_v1_8_GRAVACAO.py:955-975 | ✅ (leitura anterior, diff por regex: iguais) |
| rotinas/estado.py (resumo[0]) | ❌ linha não reaberta |
