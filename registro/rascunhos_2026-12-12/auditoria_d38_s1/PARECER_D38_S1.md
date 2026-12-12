# Parecer: auditoria do teste de não inferioridade do D38 (§1)

12/12/2026, conversa de auditoria (só leitura). Clone do `validacoes-2` em 1097302. Nada foi gravado no repositório, na
fila, no Earth Engine ou no SAB_V1. O programa de estado (`.claude/hooks/estado_sab.py`) falhou ("não consegui ler o
validacoes-2 (git fetch falhou)"), então este parecer não afirma o estado de nenhuma tarefa da fila.

Arquivos desta auditoria, nesta pasta:
- `PARECER_D38_S1.md` (este);
- `MAPA_20_BANDAS.md` (as 20 bandas do V2 × período, qual teste decide, se rodou e a classe);
- `scripts/reclassificar.py` e `reclassificacao.json` (reclassificação independente: não importa o `d38.py`).

Siglas de citação: P38 = `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`; P37 = `pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md`;
d38 = `pesquisa/sab_v2/d38.py`; d37 = `pesquisa/sab_v2/d37_aprovacao.py`; NI = `pesquisa/resultados_d38/nao_inferioridade.csv`.

---

## 1. Resposta curta

1. **A conta está certa.** Refiz as 77 decisões do quadro de 11/12 com um programa meu, independente do `d38.py`: as 77
   decisões e todas as listas de veto saem iguais (0 diferenças). Margens, mediana por unidade, IC 95% por blocos, Holm e
   vetos por região e clima foram aplicados como estão no código.
2. **O que está errado é o que o código não aplica**, embora já esteja registrado:
   - a lista fixa de quadros e as estações do ano como aviso (emenda 5 §1, P38:340–358): o código ainda lê todos os
     `*_quadro.csv` e trata estação do ano como decisão;
   - a margem de detecção e alarme falso (POD e FAR) que o D37 fixou (emenda 1 item 1, P38:177);
   - a regra do P1 × P2 do D37 (P37:64–65): correção medida só no P1 fica para 2026 e a previsão, não para o histórico;
   - o MGB como terceira referência do T4 (D37 emenda 13, P37:552–553): o `T4_quadro.csv` não tem nenhuma linha do MGB.
3. **Com tudo isso aplicado, nenhuma decisão anual muda.** Os 29 casos anuais da emenda 5 dão o mesmo resultado de 11/12.
   O que muda é a leitura: os 25 casos de estação do ano viram aviso, somem as duplicatas antigas da umidade do solo, e o
   P1 passa a valer só para 2026 e a previsão.
4. **Duas lacunas precisam de regra nova (emenda 6, texto no item 6):** o Brasil com menos de 10 unidades (P2A em 2026)
   e grupos inteiros sem dado (P2A 2026 · SON) hoje viram "tratar individualmente" ou somem sem regra escrita.
5. **O D38 §1 só decide 4 das 20 bandas** (precipitação, escoamento total e a divisão, evapotranspiração real, umidade
   do solo 0–5 cm). As outras 16 dependem da fase 2, do D39 ou do D40, e várias não têm teste que decida (item 3 e
   `MAPA_20_BANDAS.md`).

---

## 2. Classe por variável e período (quadro de 11/12, conferido)

Mudança da mediana por unidade, SAB_V2 menos atual; "IC" é o IC 95% por blocos 2° × 2°. Fonte: NI, linha de cada teste.

### Precipitação

| Período | Teste | Métrica principal no Brasil (atual → V2; diferença) | Decisão em 11/12 | Leitura correta |
|---|---|---|---|---|
| 1961–1980 | P2 (BR-DWGD × ANA) | \|viés\| 5,232 % → 5,587 % (+0,355; IC +0,204 a +0,511) | tratar individualmente | igual. Veto no Brasil em ETS ≥ 20 mm e no erro do R95p. Fase 2 |
| 1981–2000 | P2 | 5,167 % → 5,327 % (+0,161; IC +0,054 a +0,297) | tratar individualmente | igual. Fase 2 |
| 2001–2025 | P2 | 5,418 % → 5,574 % (+0,156; IC −0,018 a +0,282) | tratar individualmente | igual. Fase 2 |
| 1961–2025 | P2 | 4,916 % → 5,169 % (+0,253; IC +0,149 a +0,410) | tratar individualmente | igual. Fase 2 |
| 1961–2025 | P2A | 3,089 % → 3,284 % (+0,195; IC −0,200 a +0,780) | tratar individualmente | igual. Com a margem de POD do D37 entram 3 vetos de detecção (Nordeste, muito úmido, semiárido). Fase 2 |
| 2000–2012 | P1 (base ERA5-Land × automáticas) | 10,730 % → 9,217 % (−1,512; IC −2,997 a −0,473) | executar com aviso | **não vale para o histórico** (P37:64–65); são anos do ajuste do X7reg (d37:948) |
| 2013–2025 | P1 | 9,371 % → 8,404 % (−0,966; IC −1,979 a +0,042) | com aviso onde não há veto (Norte, NSE) | **não vale para o histórico** (P37:64–65) |
| 2000–2026 | P1 | 9,703 % → 8,166 % (−1,537; IC −2,315 a −0,700) | onde não há veto (Sul, R95p) | período não fixado no protocolo e com anos do ajuste; só leitura |
| 2026 | P1 | 15,118 % → 14,956 % (−0,162; IC −2,700 a +0,939) | executar com aviso | não inferior. Vale para 2026 e previsão |
| 2026 | P2 | 18,457 % → 17,381 % (−1,075; IC −1,939 a −0,140) | com aviso onde não há veto (NSE: Centro-Oeste, Norte, muito úmido) | não inferior |
| 2026 | P2A | 21,788 % → 7,796 % (−13,993; IC −19,081 a −0,740) | tratar individualmente | **sem decisão**: Brasil com menos de 10 unidades (classe "pequeno"); já vai à fase 2 (P38:351) |

**2026 sem regra que junte os três testes.** P1 e P2 dizem "não inferior"; o P2A não decide. A emenda 2 diz que
P1, P2 e P2A não se juntam (comentário em d38:44). O candidato de 2026 que o P1 e o P2 testaram aplica o fator também no
Sul (`pesquisa/chuva/d24_automaticas.py:262–274`), e o protocolo diz Sul sem fator em 2026 (achado N1 da auditoria
total). Isso já pertence à releitura de 2026 da fase 2 (emenda 4, P38:265–268, e emenda 5, P38:355–356).

### Escoamento total e divisão

| Período | Teste | \|viés\| no Brasil | Decisão | Leitura |
|---|---|---|---|---|
| 1961–1979 | B2 | 42,022 % → 15,268 % (−26,755; IC −31,570 a −22,247) | executar | ✅ |
| 1980 | — | — | — | **nenhum teste cobre 1980** (B2 termina em 1979, B3 começa em 1981) |
| 1981–2000 | B3 | 35,950 % → 13,501 % (−22,450) | executar | ✅ |
| 2001–2018 | B3 | 42,344 % → 15,003 % (−27,341) | executar | ✅ |
| 2019–2025 | B1 | 43,827 % → 17,288 % (−26,539) | executar | ✅ |
| 2026 | B4 | 35,855 % → 25,806 % (−10,050; IC −18,937 a −3,715) | executar | ✅ |
| 2001–2018 (o quadro mostra "—") | B5 atual→S0 | 82,468 % → 73,437 % (−9,032) | onde não há veto (Centro-Oeste e subúmido úmido, no r) | ✅ |
| 2001–2018 | B5 S0→S1 | 73,437 % → 18,912 % (−54,525) | executar | ✅ |

Com o KGE como métrica principal, como manda P37:63 (o código usa \|viés\|, d38:113–117), nenhuma decisão muda.

### Evapotranspiração real (grupo da emenda 2: balanço T1/T2/T3 com T4 e T5a do mesmo período)

| Período | Balanço | T4 e T5a | Decisão consolidada | Leitura |
|---|---|---|---|---|
| 1961–1979 | T2: 10,696 % → 4,663 % (−6,034) | não há | executar com aviso (sem T4/T5a) | ✅ pela emenda 2 item f |
| 1980 | — | — | — | **nenhum teste cobre 1980** |
| 1981–2000 | T3: 9,921 % → 5,032 % | veto no Brasil: T4 GLEAM KGE; T5a no KGE | tratar individualmente | ✅ pela regra, mas **falta o MGB** |
| 2001–2018 | T3: 8,118 % → 4,141 % | veto no Brasil: T4 GLEAM e MOD16; T5a | tratar individualmente | ✅ pela regra, mas **falta o MGB** |
| 2019 | — | — | — | nenhum teste cobre 2019 (T3 até 2018, T1 desde 2020) |
| 2020–2025 | T1: 11,202 % → 5,505 % (−5,697) | não há | executar com aviso | ✅ |
| 2026 e previsão | — | — | — | **sem verdade** (P37:285 e 289) |

Efeito prático: o T2 entra em 1961–1979 e 2020–2025 e fica fora em 1981–2018, onde o GLEAM o veta. A série fica com
duas origens no tempo. Isso segue a regra escrita; a fase 2 (T2m e T2λ, P38:270–274) é o lugar já fixado para tratar.

### Umidade do solo 0–5 cm (margem 0,005 m³/m³)

| Período | Teste | \|viés\| no Brasil | Decisão | Leitura |
|---|---|---|---|---|
| 1961–2014 | — | — | — | **sem teste que decida o nível** |
| 2015–2023 | U2 (quadro novo, 10/12) | 0,058 → 0,052 m³/m³ (−0,006; IC −0,011 a −0,001) | com aviso onde não há veto: Norte, muito úmido, subúmido úmido, úmido | ✅ |
| 2015–2023 | U2 antigo (HIST) | 0,070 → 0,058 m³/m³ | também aparece no quadro | ❌ duplicata superada (P38:343) |
| 2024–2025 | U2b | 0,057 → 0,048 m³/m³ | aparece como decisão | ❌ só leitura: anos do ajuste (P38:342) |
| 2026 | U1 (quadro novo) | 0,057 → 0,049 m³/m³ (−0,008; IC −0,013 a −0,003) | onde não há veto: Norte, Sul, muito úmido, subúmido úmido, úmido | ✅ |
| 2026 | U1 antigo (LOCAL) | 0,063 → 0,054 m³/m³ | também aparece | ❌ duplicata superada |

Com a margem antiga de 0,01 m³/m³ nenhuma decisão muda (fecha a parte aberta do achado N7).

---

## 3. O que o D38 §1 não testa

Resumo; o detalhe por banda e período, com a fonte de cada linha, está em `MAPA_20_BANDAS.md`.

- **Decidem pela fase 2 do D38 (não rodou):** precipitação histórica (C0–C3), releitura de 2026, evapotranspiração T2m e
  T2λ, vento a 2 m, as 7 variáveis do ar em 2026, umidade do solo no Norte e no muito úmido.
- **Decide o D39 (não aprovado):** temperaturas máxima e mínima, umidade relativa, vento, radiação solar, DPV e ETo no
  histórico.
- **D40 (rascunho, nada roda):** bandas de solo, água e superfície.
- **Sem teste que decida:** as derivadas (precipitação não escoada, amplitude, déficit), só pela regra física do D1 sobre
  o V1; temperatura do solo e da superfície (2001–2026); umidade do solo 0–100 cm em todos os períodos; umidade 0–5 cm
  em 1961–2014 e 2024–2025; divisão do escoamento em 2019–2025; previsão de todas as variáveis do ar; o ano de 1980 no
  escoamento e na evapotranspiração; 2019 na evapotranspiração.
- **Sem verdade:** evapotranspiração real em 2026 e na previsão; transpiração em todos os períodos; temperaturas do solo
  e da superfície antes de 2001; divisão do escoamento antes de 2001 e em 2026.

---

## 4. Conformidade regra por regra

| Regra | Onde está | No código | Situação |
|---|---|---|---|
| Classes melhora / não inferior / veto | P38:36–45 | d38:92–110 | ✅ |
| Veto: piora acima da margem, IC inteiro do lado ruim, p de Holm < 0,05 | P38:42–44; D35 emenda 2; P37 emenda 4 | d38:104–105 | ✅ |
| Melhora pede p de Holm < 0,05 | P37 emenda 4 | d38:102–103 | ✅ |
| Margens do D37 onde o §1.2 não tem (R95p, Rx1day, p99, ETS, r das anomalias) | P38:177–178 | d38:30–34 | ✅ |
| **Margem de POD e FAR (3 pontos, fixada no D37)** | P38:177 ("valem as que o D37 fixou"); d37:43 | ausente em d38:30–34 → "sem_margem" | ❌ 3 vetos de detecção no P2A 1961–2025 somem; decisão não muda |
| Margem única 0,005 m³/m³ na umidade do solo | P38:180–181 | d38:28–31 | ✅ |
| Estrato pequeno: região segue o clima do pixel, clima segue o Brasil | P38:45; emenda 3 | d38:100–101, 189 | ✅ |
| **Brasil com menos de 10 unidades** | nenhuma regra | vira "tratar individualmente" (d38:169) | ❌ sem regra escrita (P2A 2026; P2 2026 · SON) |
| **Linhas sem dado** | nenhuma regra | descartadas sem contar (d38:132–136) | ❌ 252 linhas; o grupo P2A 2026 · SON some inteiro |
| Não inferior pede estimativa do lado bom | P38:38 | `mud <= 0` (d38:108) aceita zero | ⚠️ 21 linhas com mudança exatamente 0; só uma do Brasil (P2 2026, ETS ≥ 50 mm), fora da métrica principal; não muda nada |
| Métrica principal: escoamento pelo KGE | P37:63 | \|viés\| para todos (d38:113–117) | ⚠️ diverge do D37, mas o resultado é o mesmo |
| Evapotranspiração junta balanço, T4 e T5a do mesmo período; T5b fora | P38 emenda 2 (199–211) | d38:201–229 | ✅ |
| **MGB como terceira referência do T4** | P37:552–553 | `T4_quadro.csv`: 0 linhas do MGB (gravado 08/12 18:12 UTC, 7b762be) | ❌ |
| **Lista fixa de quadros (sem U2b, U1/U2 antigos, T5b)** | P38:340–344 | `glob` de todos (d38:131) | ❌ registrado, não feito |
| **Estação do ano vira aviso** | P38:347–350; P37 emenda 4 item 5 | estação é grupo de decisão (d38:142) | ❌ registrado, não feito: 25 dos 38 "tratar individualmente" |
| **P1 sozinho não vale para o histórico** | P37:64–65 | ausente | ❌ |
| Leitura da tabela certa do D37 | P38 emenda 5 §1 | lê os 9 quadros de `resultados_d37`, inalterados desde 09/12 12:32 UTC | ✅ números iguais aos do D37 linha a linha, exceto as 82 linhas de estação (D37 diz aviso, D38 diz veto) e as de POD/FAR |
| Unidade da evapotranspiração | anual nos testes T | `'T': 'mm/mês'` (d38:47) | ❌ só rótulo |
| Nome do T5 | — | "balanço hídrico" para T5a e T5b (d38:37–39) | ❌ só rótulo |

---

## 5. Pontos 2, 4 e 11 da revisão de 11/12 (`registro/REVISAO_CONFERENCIAS_SAB_V2_2026-12-11.md:64–122`)

- **Ponto 2** (RESUMO_SAB_V2 desatualizado; evapotranspiração "pronta com aviso" apesar do veto do T4): não muda classe
  do D38, que já dá "tratar individualmente" em 1981–2018. Muda o registro: `registro/SAB_V2_DECISOES.md:85` ainda dá o
  T2 como decidido, e a linha B1 da umidade do solo traz os números antigos (U2 0,070 → 0,058; U1 0,063 → 0,054), já
  superados pelo quadro novo (0,058 → 0,052 e 0,057 → 0,049, com mais vetos).
- **Ponto 4** (V1.9 diária): não é do D38. Não muda classe.
- **Ponto 11** (D29, texto de sorteios no LOCAL.md, ACERTO): só texto. Não muda classe.

---

## 6. Ajustes propostos

Nenhuma margem, métrica, limiar ou regra de veto muda (regra 5). Os ajustes A a C aplicam o que já está registrado.
O D é regra nova e precisa de emenda antes de rodar.

**A. Corrigir o `d38.py` (código, pelo que já está registrado):**
1. lista fixa dos quadros da emenda 5 §1 (P38:340–344), com o quadro de 11/12 guardado ao lado (P38:346);
2. estação do ano como aviso no caso anual do mesmo teste e período (P38:347–350);
3. margem de POD e FAR de 3 pontos, a do D37 (P38:177; d37:43);
4. rótulo "só 2026 e previsão" nos grupos do P1 (P37:64–65), e o período 2000–2026 do P1 como leitura;
5. contagem das linhas sem dado por grupo, e o grupo sem nenhuma linha aparece como "sem dado";
6. unidade da evapotranspiração em mm/ano e nome certo do T5a e do T5b;
7. teste sintético para cada item, e revisão do código por um revisor Opus antes do commit (skill do SAB, regra de
   código que implementa protocolo).

**B. Rodar de novo o §1 com o código corrigido** (`d38_quadro_final`): só lê os quadros do D37, é rápido e não é desvio.
Resultado esperado, pela minha reclassificação: as mesmas decisões anuais de 11/12; 29 casos anuais; 11 deles seguem
para a fase 2 (os mesmos da emenda 5, P38:351–352).

**C. Rodar o T4 com o MGB** (`d37_t4`, teste já registrado na emenda 13 do D37) e depois o §1 de novo. Pode mudar a
evapotranspiração de 1981–2018 se o MGB discordar do GLEAM. Precisa da fila; espera a conversa da V1.9 terminar (regra 8).

**D. Emenda 6 do D38 (texto para registrar antes de rodar o B):**

> **Emenda 6 (12/12/2026). Casos que o §1 não cobria.** Escrita depois de conhecido o quadro de 11/12; nenhuma margem,
> métrica, limiar ou regra de veto muda.
> 1. **Brasil com menos de 10 unidades:** o grupo fica "sem decisão (amostra pequena no Brasil)", com o n à vista. Não
>    abre tratamento individual por si. P2A 2026 segue para a releitura de 2026 da fase 2, como já está na emenda 5.
> 2. **Grupo sem dado:** aparece no quadro como "sem dado", com o número de linhas descartadas de cada grupo.
> 3. **P1:** aplica-se o D37 §4 ("correção que só foi medida sobre a base ERA5-Land (P1) e não melhora no P2 fica só
>    para 2026 e a previsão"). Os grupos do P1 de 2000–2012 e 2013–2025 levam esse rótulo; o de 2000–2026 é só leitura,
>    porque o período não foi fixado e contém os anos do ajuste do X7reg.
> 4. **Precipitação de 2026:** P1, P2 e P2A não se juntam (emenda 2); a decisão de 2026 fica para a releitura de 2026
>    da fase 2, junto com a colocação do Sul (emenda 4, item 4).
> 5. Desvio declarado: os itens 1, 3 e 4 foram escritos depois de ver o quadro de 11/12; nenhuma decisão anual muda com
>    eles (reclassificação de 12/12, `/mnt/project-files/sab_auditoria_d38_s1/`).

**E. Corrigir o registro:** `registro/SAB_V2_DECISOES.md:85` (T2 não está decidido: tratar individualmente em
1981–2018) e a linha B1 da umidade do solo (números do quadro novo e vetos de 10/12).

**Não recomendo** trocar a métrica do escoamento para KGE nem voltar a margem do solo para 0,01: as duas variantes não
mudam nada, e trocar agora seria mexer em regra depois de ver o resultado.

Ordem recomendada: D (emenda) → A (código, com revisão) → B (rodar §1) → C (T4 com MGB, quando a fila estiver livre) → E.

---

## 7. Conferência das fontes

1. ✅ Regra do §1 (classes, condições, estrato pequeno): P38:36–45, lida neste commit.
2. ✅ Margens do §1.2 e emenda 1 (margens do D37; 0,005 m³/m³): P38:53–57 e 177–181.
3. ✅ Emenda 5 §1 (lista fixa, estações como aviso, 11 casos): P38:338–358.
4. ✅ D37 §4 (métricas principais, margens, regra do P1): P37:54–65.
5. ✅ MGB no T4: P37:552–553; `grep -c MGB pesquisa/resultados_d37/T4_quadro.csv` = 0; último commit do arquivo 7b762be
   (08/12 18:12 UTC).
6. ✅ Código: `classificar` d38:92–110; `principal` d38:113–117; `ler_quadros` d38:127–146 (glob na 131, descarte na
   135–136); margens d38:28–34; unidade d38:47; rótulos d38:37–39; POD e FAR com margem só no D37 (d37:43).
7. ✅ X7reg ajustado em 2000–2012 e F2w = 0,5 × X1 + 0,5 × F2 no P1: d37:947–948.
8. ✅ Fator no Sul em 2026 no candidato do P1/P2: `pesquisa/chuva/d24_automaticas.py:262–274` (não conferi se há fator
   duplo).
9. ✅ Números de cada grupo: NI, linha a linha (77 grupos), e `pesquisa/resultados_d38/NAO_INFERIORIDADE.md` de 11/12.
10. ✅ Réplica independente: `scripts/reclassificar.py` → 0 diferenças em decisões e vetos; 252 linhas descartadas; grupo
    P2A 2026 · SON perdido; variantes POD/FAR, KGE e 0,01 m³/m³ (`reclassificacao.json`).
11. ✅ Quadros do D37 sem mudança desde 09/12 12:32 UTC e `d38.py` sem mudança desde c0d31c2 (09/12): `git log` neste clone.
12. ✅ Registro: `registro/SAB_V2_DECISOES.md:85` (T2) e linha B1 (umidade do solo, números antigos).
13. ✅ Revisão de 11/12, pontos 2, 4 e 11: `registro/REVISAO_CONFERENCIAS_SAB_V2_2026-12-11.md:64–122`.
14. ❌ Estado da fila não conferido: `estado_sab.py` falhou no `git fetch`. Não afirmo se a montagem V19R ainda roda.
15. ❌ O MGB pode mudar a evapotranspiração de 1981–2018; isso só se sabe rodando o C.
