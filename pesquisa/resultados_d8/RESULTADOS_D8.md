# D8: correção da previsão GFS (resultado)

Protocolo aprovado e congelado: `pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md`. R1 = o dia ERA5 que substitui o dia previsto, relido no banco. Duas dobras por dia-alvo; mínimo de 10 dias-alvo por dobra (abaixo disso, G0).

- Emissões: 1; dias-alvo conferidos: 1 (2026-11-25 a 2026-11-25); pares ponto × dia: 706
- **C4 (veto das estações):** sem dados da ANA/INMET no período ainda (D18): não se aplica nesta rodada.
- **Balde (6 variáveis):** réplica ainda não implementada; pela seção 3, ficam só no relato.

**Relato prévio:** nenhuma célula tem ainda 10 dias-alvo por dobra; nada é decidido. A decisão vem quando L1, L2a5 e L6a10 tiverem dias suficientes em todas as regiões (seção 9).

## Por variável × faixa × região

| Variável | Faixa | Região | Dias-alvo | Suficiente | Escolhido | MAE G0 | MAE escolhido | Viés G0 |
|---|---|---|---|---|---|---|---|---|
| Chuva | L1 | Centro-Oeste | 1 | não | G0 | nan | nan | +nan |
| Chuva | L1 | Nordeste | 1 | não | G0 | nan | nan | +nan |
| Chuva | L1 | Norte | 1 | não | G0 | nan | nan | +nan |
| Chuva | L1 | Sudeste | 1 | não | G0 | nan | nan | +nan |
| Chuva | L1 | Sul | 1 | não | G0 | nan | nan | +nan |
| Radiação | L1 | Centro-Oeste | 1 | não | G0 | nan | nan | +nan |
| Radiação | L1 | Nordeste | 1 | não | G0 | nan | nan | +nan |
| Radiação | L1 | Norte | 1 | não | G0 | nan | nan | +nan |
| Radiação | L1 | Sudeste | 1 | não | G0 | nan | nan | +nan |
| Radiação | L1 | Sul | 1 | não | G0 | nan | nan | +nan |
| Tmax | L1 | Centro-Oeste | 1 | não | G0 | nan | nan | +nan |
| Tmax | L1 | Nordeste | 1 | não | G0 | nan | nan | +nan |
| Tmax | L1 | Norte | 1 | não | G0 | nan | nan | +nan |
| Tmax | L1 | Sudeste | 1 | não | G0 | nan | nan | +nan |
| Tmax | L1 | Sul | 1 | não | G0 | nan | nan | +nan |
| Tmin | L1 | Centro-Oeste | 1 | não | G0 | nan | nan | +nan |
| Tmin | L1 | Nordeste | 1 | não | G0 | nan | nan | +nan |
| Tmin | L1 | Norte | 1 | não | G0 | nan | nan | +nan |
| Tmin | L1 | Sudeste | 1 | não | G0 | nan | nan | +nan |
| Tmin | L1 | Sul | 1 | não | G0 | nan | nan | +nan |
| UR | L1 | Centro-Oeste | 1 | não | G0 | nan | nan | +nan |
| UR | L1 | Nordeste | 1 | não | G0 | nan | nan | +nan |
| UR | L1 | Norte | 1 | não | G0 | nan | nan | +nan |
| UR | L1 | Sudeste | 1 | não | G0 | nan | nan | +nan |
| UR | L1 | Sul | 1 | não | G0 | nan | nan | +nan |
| Vento | L1 | Centro-Oeste | 1 | não | G0 | nan | nan | +nan |
| Vento | L1 | Nordeste | 1 | não | G0 | nan | nan | +nan |
| Vento | L1 | Norte | 1 | não | G0 | nan | nan | +nan |
| Vento | L1 | Sudeste | 1 | não | G0 | nan | nan | +nan |
| Vento | L1 | Sul | 1 | não | G0 | nan | nan | +nan |

## Emenda: salto na emenda ERA5 → L1 (relato)

- Centro-Oeste: Tmax L1 − R1 médio +0.03 °C; Tmin -0.46 °C; chuva -3.12 mm
- Nordeste: Tmax L1 − R1 médio -0.42 °C; Tmin +0.57 °C; chuva -0.00 mm
- Norte: Tmax L1 − R1 médio -0.65 °C; Tmin -0.16 °C; chuva -1.11 mm
- Sudeste: Tmax L1 − R1 médio +0.00 °C; Tmin -0.37 °C; chuva -2.88 mm
- Sul: Tmax L1 − R1 médio -0.87 °C; Tmin +0.10 °C; chuva +10.78 mm
