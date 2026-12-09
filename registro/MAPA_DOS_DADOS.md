# Mapa dos dados do SAB (onde está cada coisa) — 06/12/2026

Para abrir no celular sem medo. Nada aqui precisa ser mexido à mão.

**Fontes, links e passo a passo de cada download (09/12):** `registro/FONTES_E_DOWNLOADS.md`.

## 1. No repositório (permanente) — `adaojunior0909-85/sab-pedidos`, branch `validacoes-2`, ~960 MB
| Pasta | O que tem | Para quem |
|---|---|---|
| `registro/` | diário do projeto: `PAINEL_FILA.md` (o que roda), `RESUMO_SAB_V2.md` (resultado da aprovação), `AUDITORIA_PROJETO.md` (toda alteração e a autorização), `PASSAGEM_2026-12-06.md` (continuar em outra conta), este mapa | responsável |
| `pesquisa/PROTOCOLO_D*.md` | as regras de decisão, fixadas antes de rodar (D5 a D37 e emendas) | auditoria |
| `pesquisa/resultados_d*/` | um resultado por teste (`.md` para ler, `.csv` com os números); D37 = aprovação do SAB_V2 | responsável e auditoria |
| `pesquisa/*.py`, `pesquisa/sab_v2/`, `escoamento/`, `chuva/`, `solo/` | o código de cada teste | auditoria |
| `pesquisa/dados/` | tabelas pequenas fixas (bacias do CAMELS, vazões, RONI, inventários) | código |
| `pesquisa/rastro/` | **rastreabilidade**: `FONTES.md` (de onde vem cada dado), `manifesto_<fonte>.jsonl` (cada arquivo com origem, data, tamanho, SHA-256, commit), `PACOTES_<data>.md` (retratos dos dados grandes) | auditoria |
| `rotinas/` | a fila do GitHub (`conferencia/`), rotinas diárias, resultados das rotinas | código |
| `entrega/` | página de pedido, painel e Apps Script | responsável (colar) |

## 2. Releases do GitHub (permanentes; aba "Releases" do repositório)
| Release | O que guarda |
|---|---|
| `bruto-gleam-v4.3a` | recorte do Brasil de cada arquivo mensal do GLEAM (valores sem alteração) |
| `bruto-inmet` | os ZIPs do INMET usados (automáticas 2000–2026 e convencionais) |
| `pacotes-<data>` | retrato dos dados grandes (séries da ANA, extrações do Earth Engine, SMAP, GLEAM por bacia…), só o que é novo desde o retrato anterior; a lista com o SHA-256 de cada arquivo fica em `pesquisa/rastro/` |

## 3. Artefatos `grandes-*` (temporários, 30 dias)
Passagem entre rodadas da fila. O que importa deles vai para as Releases `pacotes-<data>`; quando vencem, nada se perde.

## 4. Quando chegar um ano novo (ex.: BR-DWGD 2026)
Só o ano novo é baixado e extraído; o que já está nas Releases e no repositório não se repete. Cada retrato novo
(`rastro_pacotes`) guarda só o que mudou.

## 5. Para uma auditoria refazer um resultado
1. Abrir o resultado (`pesquisa/resultados_d*/…md`) e o protocolo dele.
2. Ver no `pesquisa/rastro/manifesto_<fonte>.jsonl` os arquivos usados (SHA-256, origem, commit).
3. Baixar a cópia da Release (ou da fonte original e conferir o SHA-256) e rodar o código daquele commit.
4. Na publicação: arquivar a Release no Zenodo (DOI permanente e imutável).
