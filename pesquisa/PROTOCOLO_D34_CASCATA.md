# Protocolo D34: correções em cascata, uma variável por vez, num asset de simulação

Pedido do responsável em 01/12/2026: corrigir uma variável por vez e, depois de cada correção, rodar todos os testes de
novo, para ver se uma correção mexe nas outras variáveis. Tudo automático no GitHub. Cada etapa sai com um veredito, e
as decisões ficam com o responsável. **Regras fixadas antes de rodar.**

## O que é gravado (autorizado pelo responsável em 01/12/2026: "Crie um asset simulação")
- Só em `projects/clima-492922/assets/SAB_SIM/` (pasta nova). **O SAB_V1 não é tocado**; o código recusa qualquer destino
  fora do SAB_SIM.
- Uma coleção por etapa (`E0` … `E5`), com os dias de 2026 que estão no SAB_V1 no começo da cascata (ERA5-Land e a
  previsão GFS), na mesma grade de 0,1°. A lista de dias é congelada em `pesquisa/resultados_cascata/dias.json`.
- O histórico 1961–2025 não ganha asset (seriam ~24 mil dias por etapa): as correções que valem para ele (escoamento,
  umidade do solo, evapotranspiração real) já foram testadas nas bacias e nos pontos (D9, D11, D12, D13, D14, D22).

## Etapas (cumulativas, na ordem de influência do D27)
| Etapa | Variável | Correção (a mesma do motor V1.8 e das decisões já tomadas) |
|---|---|---|
| E0 | nenhuma | cópia do SAB_V1 de 2026 (a base de comparação, congelada) |
| E1 | precipitação | × razão C3 da região (Norte e Sudeste = 1), dia a dia pela interpolação que preserva a média do mês (D28) |
| E2 | radiação solar | Norte × 0,941; a evapotranspiração de referência é refeita (FAO-56, a conta do motor) |
| E3 | velocidade do vento a 2 m | Nordeste × 0,825; a evapotranspiração de referência é refeita |
| E4 | escoamento | superficial = k3 do mês × precipitação (E3 do D9), nunca acima da precipitação; subsuperficial = ERA5-Land × fator SMAP/ERA5 limitado a [0,5; 2] (R2 do D11) nos dias ERA5 |
| E5 | umidade volumétrica do solo (0–5 cm) | teto na porosidade (U0T do D13; Saxton e Rawls com areia e argila do OpenLandMap) |
| E6 | evapotranspiração real (T2) | só nas bacias (modelo por bacia e mês, não vai à grade); já testado no D14 V4 |

Cada etapa parte da anterior (E1 é a E0 corrigida, E2 é a E1 corrigida…). A escada contínua do semiárido (D11) e o
fator contínuo da radiação solar (D30) ainda não entram (vão numa emenda, com teste próprio).

## Testes de cada etapa (2026, os mesmos para todas as etapas)
- 626 estações convencionais do INMET: precipitação, radiação solar, velocidade do vento a 2 m e evapotranspiração de
  referência (só os dias com dado nos dois; meses com ≥ 28 dias para a precipitação e ≥ 25 para as outras).
- 687 estações automáticas do INMET: precipitação (alinhamento do D24: estação D ↔ grade D+1).
- Telemétricas da ANA no Sul (as do D32): precipitação (sai o mês de estação parada).
- Bacias com vazão da ANA de 2026 (as do D33): escoamento total mensal; e quantos meses têm escoamento > precipitação.
- 2.000 pontos com o SMAP L3 de 2026 (os do D13): umidade do solo (ubRMSE) e dias acima da porosidade.
- Degraus no tempo: maior salto de um dia para o outro na razão etapa ÷ etapa anterior, por região.

## Medidas e veredito (fixados antes)
- Por fonte, variável e lugar (Brasil e regiões): média da estação e do SAB (com unidade), |viés| da soma (%),
  correlação diária mediana por estação.
- **Variável corrigida na etapa:** *melhora* se o |viés| do Brasil cair ≥ 1 ponto, nenhuma região piorar > 3 pontos e a
  correlação do Brasil não cair > 0,01; *piora* se o |viés| do Brasil subir > 1 ponto ou alguma região piorar > 3
  pontos; senão *neutra*.
- **As outras variáveis (efeito colateral):** *sem efeito* se nenhuma medida mudar mais de 0,5 ponto (|viés|) ou 0,005
  (correlação); senão o efeito é relatado (melhora ou piora, em pontos).
- **Degrau no tempo:** salto > 5% de um dia para o outro numa região = alerta.
- O veredito é só a leitura; quem decide é o responsável.

## Saídas
`pesquisa/resultados_cascata/E<k>.md` (tabelas da etapa), `metricas_E<k>.json` e `VEREDITOS.md` (todas as etapas,
refeito a cada etapa). Na fila: `cascata_e<k>_asset` (exporta) e `cascata_e<k>_testes` (lê e mede), em sequência.
