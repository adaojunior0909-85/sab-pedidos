# Passo 3: decisão por estrato para a V1.8 estratificada (regra do D35, emendas 1 e 2)

Gerado por `pesquisa/cascata/decidir.py` com a regra escrita no cabeçalho do script antes das fichas E3–E5. λ = 1: a correção entra inteira; λ = 0: o estrato fica sem correção. No pixel vale o menor λ entre região e clima. Nada aqui grava no SAB_V1.

## precipitação (E0 → E1; selo: média)

Brasil (512 pontos): mudança -5.4 pontos de |viés| (IC 95% -6.0 a -3.5) → **A cumprido**.

ANA (45 telemétricas): +2.0 pontos de |viés| (IC -9.1 a +11.0).

| Estrato | Valor | Pontos | Mudança (IC 95%) | Decisão | λ | Muda com a margem? |
|---|---|---|---|---|---|---|
| regiao | Norte | 58 | +0.0 (+0.0 a +0.0) | entra | 1 | não |
| regiao | Nordeste | 87 | -9.8 (-10.9 a -0.0) | entra | 1 | não |
| regiao | Centro-Oeste | 105 | -14.3 (-15.8 a -12.7) | entra | 1 | não |
| regiao | Sudeste | 147 | +0.0 (+0.0 a +0.0) | entra | 1 | não |
| regiao | Sul | 115 | +9.0 (+8.2 a +9.6) | entra (decidido pela ANA) | 1 | não |
| clima | semiárido | 43 | -9.4 (-11.3 a -6.7) | entra | 1 | não |
| clima | subúmido seco | 31 | +2.9 (-7.3 a +7.0) | entra | 1 | não |
| clima | subúmido úmido | 228 | -6.0 (-7.2 a -4.8) | entra | 1 | não |
| clima | úmido | 193 | +5.1 (-0.9 a +6.0) | entra (aviso: piora acima da margem com IC que cruza o zero) (decidido pela ANA) | 1 | não |
| clima | muito úmido | 17 | -0.9 (-2.2 a +1.5) | entra | 1 | não |

## radiação solar (E1 → E2; selo: experimental)

Brasil (49 pontos): mudança -1.2 pontos de |viés| (IC 95% -1.9 a +1.1) → **A não cumprido: a correção não entra**.

| Estrato | Valor | Pontos | Mudança (IC 95%) | Decisão | λ | Muda com a margem? |
|---|---|---|---|---|---|---|
| regiao | Norte | 9 | — | A não cumprido no Brasil: sem correção | 0 | — |
| regiao | Nordeste | 22 | — | A não cumprido no Brasil: sem correção | 0 | — |
| regiao | Centro-Oeste | 5 | — | A não cumprido no Brasil: sem correção | 0 | — |
| regiao | Sudeste | 10 | — | A não cumprido no Brasil: sem correção | 0 | — |
| regiao | Sul | 3 | — | A não cumprido no Brasil: sem correção | 0 | — |
| clima | semiárido | 12 | — | A não cumprido no Brasil: sem correção | 0 | — |
| clima | subúmido seco | 4 | — | A não cumprido no Brasil: sem correção | 0 | — |
| clima | subúmido úmido | 19 | — | A não cumprido no Brasil: sem correção | 0 | — |
| clima | úmido | 14 | — | A não cumprido no Brasil: sem correção | 0 | — |
| clima | muito úmido | 0 | — | A não cumprido no Brasil: sem correção | 0 | — |

## velocidade do vento a 2 m (E2 → E3; selo: média)

Brasil (61 pontos): mudança -9.4 pontos de |viés| (IC 95% -12.4 a -5.4) → **A cumprido**.

| Estrato | Valor | Pontos | Mudança (IC 95%) | Decisão | λ | Muda com a margem? |
|---|---|---|---|---|---|---|
| regiao | Norte | 17 | +0.0 (+0.0 a +0.0) | entra | 1 | não |
| regiao | Nordeste | 20 | -19.9 (-24.1 a +3.8) | entra | 1 | não |
| regiao | Centro-Oeste | 8 | +0.0 (+0.0 a +0.0) | pequeno (< 10): não decide, segue o clima (aviso) | 1 | — |
| regiao | Sudeste | 13 | +0.0 (+0.0 a +0.0) | entra | 1 | não |
| regiao | Sul | 3 | +0.0 (+0.0 a +0.0) | pequeno (< 10): não decide, segue o clima (aviso) | 1 | — |
| clima | semiárido | 13 | -20.3 (-27.0 a +3.1) | entra | 1 | não |
| clima | subúmido seco | 7 | -18.0 (-27.8 a -6.3) | pequeno (< 10): não decide, segue o Brasil (aviso) | 1 | — |
| clima | subúmido úmido | 23 | -5.5 (-9.7 a -0.6) | entra | 1 | não |
| clima | úmido | 16 | +0.0 (+0.0 a +0.0) | entra | 1 | não |
| clima | muito úmido | 2 | +0.0 (+0.0 a +0.0) | pequeno (< 10): não decide, segue o Brasil (aviso) | 1 | — |

## escoamento (E3 → E4; selo: média)

Brasil (240 pontos): mudança -21.7 pontos de |viés| (IC 95% -24.2 a -19.4) → **A cumprido**.

| Estrato | Valor | Pontos | Mudança (IC 95%) | Decisão | λ | Muda com a margem? |
|---|---|---|---|---|---|---|
| regiao | Norte | 20 | -34.9 (-42.0 a -21.5) | entra | 1 | não |
| regiao | Nordeste | 61 | -22.8 (-26.8 a -18.6) | entra | 1 | não |
| regiao | Centro-Oeste | 32 | -16.9 (-19.2 a -14.7) | entra | 1 | não |
| regiao | Sudeste | 87 | -16.2 (-22.4 a +0.6) | entra | 1 | não |
| regiao | Sul | 40 | -15.9 (-20.0 a -12.2) | entra | 1 | não |
| clima | semiárido | 10 | -7.7 (-12.2 a +5.1) | entra | 1 | não |
| clima | subúmido seco | 35 | +13.5 (-18.0 a +21.5) | entra (aviso: piora acima da margem com IC que cruza o zero) | 1 | não |
| clima | subúmido úmido | 128 | -21.2 (-23.1 a -19.3) | entra | 1 | não |
| clima | úmido | 66 | -24.5 (-30.0 a -19.1) | entra | 1 | não |
| clima | muito úmido | 1 | -24.6 (— a —) | pequeno (< 10): não decide, segue o Brasil (aviso) | 1 | — |

## umidade volumétrica do solo (0–5 cm) (E4 → E5; selo: experimental)

Brasil (1989 pontos): mudança +0.0033 m³/m³ (IC 95% +0.0026 a +0.0040) → **A não cumprido: a correção não entra**.

| Estrato | Valor | Pontos | Mudança (IC 95%) | Decisão | λ | Muda com a margem? |
|---|---|---|---|---|---|---|
| regiao | Norte | 911 | — | A não cumprido no Brasil: sem correção | 0 | — |
| regiao | Nordeste | 341 | — | A não cumprido no Brasil: sem correção | 0 | — |
| regiao | Centro-Oeste | 388 | — | A não cumprido no Brasil: sem correção | 0 | — |
| regiao | Sudeste | 225 | — | A não cumprido no Brasil: sem correção | 0 | — |
| regiao | Sul | 124 | — | A não cumprido no Brasil: sem correção | 0 | — |
| clima | semiárido | 176 | — | A não cumprido no Brasil: sem correção | 0 | — |
| clima | subúmido seco | 129 | — | A não cumprido no Brasil: sem correção | 0 | — |
| clima | subúmido úmido | 638 | — | A não cumprido no Brasil: sem correção | 0 | — |
| clima | úmido | 872 | — | A não cumprido no Brasil: sem correção | 0 | — |
| clima | muito úmido | 174 | — | A não cumprido no Brasil: sem correção | 0 | — |

