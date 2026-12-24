# O que falta para o SAB_V2 ficar redondo (06/12/2026, ~16h20 Brasília)

> [nota de 24/12/2026, nº 418] a lista única do que falta está no topo do `registro/CONTINUAR_AQUI.md`; esta e a §3 da `registro/PASSAGEM_2026-12-21_NOITE.md` ficam como histórico.

> [nota de 21/12/2026, auditoria para a passagem de conta] lista superada; o que falta hoje está no §3 da `registro/PASSAGEM_2026-12-21_NOITE.md`. Mudou desde então: a primeira gravação é só de 1961–2025; o M7reg e a fase 2 do D38 ficaram para uma versão seguinte; a grade é de 452 × 391 e o formato é inteiro de 16 bits; o prazo do `rastro_pacotes` é 10/01/2027.

> **Mais recente (07/12, 02h55):** `registro/SAB_V2_DECISOES.md` junta este arquivo com as decisões já tomadas e o que espera a fila.

Levantamento só de leitura, a pedido do responsável ("quais coisas faltam fazer para que o v2 fique tudo redondo?").
O SAB_V2 é o histórico corrigido (1961–2025) montado num asset novo, em paralelo ao SAB_V1 (regra 3), mais 2026 com
as correções aprovadas. Fontes: `registro/COMPARATIVO_TRATAMENTOS_2026-12-04.md` §7, `registro/RELATORIO_UNICO_2026-12-04.md`,
`registro/VISAO_GERAL_VERSOES_2026-12-04.md`, `pesquisa/PLANO_SAB_V2.md`, `registro/PLANO_GRAVACAO_V18.md` e o topo de
`registro/CONTINUAR_AQUI.md`.

> **Itens superados (marcado em 12/12/2026, só texto; nada foi apagado; autorização: "pode" do responsável em 12/12 a este texto de marcação).** Este arquivo é de 06/12; o estado vigente está em `registro/SAB_V2_DECISOES.md`. Superados: **§1** — Sul λ = 0 e Pλ (V1.9 revista, emenda 12 do D35; B6 superado em 10/12) e "tirar as 28 estações" (QC iterativo do D38 §3, B5); D10 e degrau de 2015 (B3 decidido e B2 encerrado em 07/12). **§2.1 e §2.2** (F2w e X7reg no histórico) — viram os candidatos C0 a C3 da emenda 4 do D38 e a nota 1a do B13. **§2.6** (troca de fontes) — vira a emenda 3 do D37 e a regra do ano corrente (2a). **§2.7** (máximo de dados) — vira a emenda 12 do D37 (B15) e o §2b do D39. **Item 7 final** ("rodar `rastro_pacotes` antes de 30/12") — os pacotes ficaram guardados de vez na Release `pacotes-2026-12-11` (registro de 12/12 03h16). Continuam valendo: §2.3 a §2.5 (já absorvidos na emenda 4 do D38) e os §3 a §5.

**Atualização 06/12 16h50:** o teste de aprovação (D37) mede a versão atual × o SAB_V2 com todas as métricas;
resultado em `registro/RESUMO_SAB_V2.md` (parte local pronta; precipitação na fila). Os itens 2.1 e 2.2 abaixo são o P2.

## 1. Decisões que já têm teste (só falta o responsável)
| Item | Situação | Fonte |
|---|---|---|
| Escoamento por região na grade (M7reg) | conferência nos 922 pixels rodando (falta ~1 rodada); depois asset de teste e relatório | `pesquisa/resultados_sab_v2/M7REG_SIM.md` (quando sair) |
| Sul sem fator (λ = 0) e precipitação diária pela metade no NE e CO (Pλ) | testado (Sul: \|viés\| 16,6% → 8,0%); vai na V1.9 | `E7_LOCAL.md`, `E8_LOCAL.md` |
| Tirar as 28 estações marcadas das medidas | só muda as tabelas de validação | COMPARATIVO §6 e §7 |
| Degraus de dados no histórico (D10): 5 achados | proposta de correção na leitura esperando decisão | `pesquisa/resultados_d10/` ("## Decisão") |
| Umidade do solo: o "degrau de 2015" | resultado pronto, falta ler e decidir | `pesquisa/resultados_d13/DEGRAU_2015_VIES_SECO.md` |

## 2. Lacunas de método (correção aprovada, mas não validada para todo o histórico)
1. **Fusão com pluviômetros (F2w) em 1961–2025:** o BR-DWGD já é interpolado dos pluviômetros; juntar de novo os
   mesmos postos da ANA no histórico pode contar o mesmo dado duas vezes. Validada só em 2000–2026 contra as automáticas
   do INMET. Decidir se a F2w vale só para 2026 e a previsão (ERA5-Land) ou se pede teste próprio no histórico.
2. **Extremos (X7reg) antes de 2000:** ajustados em 2000–2012 e medidos em 2013–2026. Falta conferir 1961–1999 contra os
   pluviômetros da ANA (dados do D17, 1961–2026).
3. **Evapotranspiração real (T2) na grade:** decidida por bacia e ano (\|viés\| 11,2% → 5,5%), mas não existe a versão
   pixel a pixel (como o M7reg fez para o escoamento).
4. **Umidade do solo (U0b) antes de 2015:** calibrada com o SMAP (2015 em diante); em 1961–2014 seria extrapolação.
   Conferir contra o GLDAS por década (o item do degrau de 2015 acima ajuda).
5. **Variáveis sem tratamento no histórico:** temperaturas máxima e mínima do ar, umidade relativa do ar e déficit de
   pressão de vapor dependem do D10; velocidade do vento a 2 m (nenhum tratamento passou, W7); radiação solar (λ = 0);
   transpiração (desde 06/12 o T5 compara com o GLEAM 4.3a: `pesquisa/resultados_d37/T5.md`, quando sair); temperaturas do solo e da folha (o AppEEARS mostrou o SAB colado no MODIS: mediana +0,10 °C).
   Amplitude térmica, déficit hídrico e precipitação efetiva saem das corrigidas.

6. **Troca das fontes não está escrita como regra (achado de 06/12 17h40).** GFS → ERA5-Land é automática no motor;
   ERA5-Land → BR-DWGD existe no motor mas está desligada (`05b_motor_sab_v1_7_GRAVACAO.py`: `DATA_LIMITE_PROTECAO =
   '2025-12-31'`, `CONVERTER_EM_DEFINITIVO = False`). As correções da V2 (F2w, X7reg) foram ajustadas no ERA5-Land: ao
   trocar para o BR-DWGD, refazer o teste nele e conferir o degrau entre as fontes. Proposta: emenda 3 do D37 (espera o "pode").
7. **Conferência ainda não usa o máximo de dados** (quadro em `registro/PASSAGEM_2026-12-06.md`, seção 5): ANA 16.652 de
   20.847 postos; SMAP 2.000 pontos (antes de 2024, só o dia 15); automáticas só com precipitação; CEMADEN, redes
   estaduais e torres de fluxo fora. Proposta de ampliar espera o "pode".

## 3. Construção (ainda não existe)
1. **Script que monta o SAB_V2 na grade**, 1961–2026, com todas as correções aprovadas e o mesmo dicionário de bandas.
2. **Armazenamento:** cada dia com 16 bandas na grade de 394 × 394 pixels dá ~10 MB sem compressão; ~24 mil dias dão
   algo da ordem de 240 GB sem compressão (estimativa). Antes de gravar: decidir o formato (só as bandas que mudam, ou
   um arquivo por ano) e conferir a cota do Earth Engine do projeto `clima-492922`.
3. **Ensaio em poucos anos** (um por década) no SAB_SIM, com a regra de um pedido por vez, e o tempo estimado de tudo.

## 4. Conferência do SAB_V2 montado
1. Auditorias de integridade como as do SAB_V1 (K17, K19, K26: dias, máscara, limites físicos).
2. Degraus no tempo e nas divisas no histórico (D26 e D28 aplicados ao V2) e na passagem 2025 → 2026.
3. Quadro do D35 V1 × V2 por variável, região, clima e década, sempre com o valor e a diferença.

## 5. Entrega
1. Rotina de pedidos e painel lendo o V2 (escolher se o usuário pode pedir V1 ou V2).
2. Selo de confiança por variável e período no dicionário (D35, emenda 1, item F).
3. Nova versão no Zenodo (DOI) e documentação.
4. **"Pode gravar"** do responsável para o asset do SAB_V2.

## Ordem sugerida
1 (decisões) → 2.1 e 2.2 (decidir e testar F2w e X7reg no histórico) → 2.3 e 2.4 (T2 na grade, U0b antes de 2015) →
D10 → 3 (script, formato, ensaio) → 4 (conferência) → "pode gravar" → 5 (entrega).

7. **Rastreabilidade dos dados (06/12, 21h50, "Pode release e rastreabilidade"):** manifestos com SHA-256 em
   `pesquisa/rastro/`, cópias brutas nas Releases `bruto-gleam-v4.3a` e `bruto-inmet` e retratos dos artefatos em
   `pacotes-AAAA-MM-DD` (os artefatos vencem em 30 dias: rodar `rastro_pacotes` de novo antes de 30/12). Índice:
   `registro/MAPA_DOS_DADOS.md`.
