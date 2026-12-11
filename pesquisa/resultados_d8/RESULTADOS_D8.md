# D8: correção da previsão GFS (resultado)

Protocolo aprovado e congelado: `pesquisa/PROTOCOLO_D8_PREVISAO_GFS.md`. R1 = o dia ERA5 que substitui o dia previsto, relido no banco. Duas dobras por dia-alvo; mínimo de 10 dias-alvo por dobra (abaixo disso, G0).

- Emissões: 8; dias-alvo conferidos: 8 (2026-11-25 a 2026-12-02); pares ponto × dia: 25.416
- **C4 (veto das estações):** sem dados da ANA/INMET no período ainda (D18): não se aplica nesta rodada.
- **Balde (6 variáveis):** réplica ainda não implementada; pela seção 3, ficam só no relato.

**Relato prévio:** nenhuma célula tem ainda 10 dias-alvo por dobra; nada é decidido. A decisão vem quando L1, L2a5 e L6a10 tiverem dias suficientes em todas as regiões (seção 9).

## Por variável × faixa × região

| Variável | Faixa | Região | Dias-alvo | Suficiente | Escolhido | MAE G0 | MAE escolhido | Viés G0 |
|---|---|---|---|---|---|---|---|---|
| Chuva | L1 | Centro-Oeste | 8 | não | G0 | nan | nan | +nan |
| Chuva | L1 | Nordeste | 8 | não | G0 | nan | nan | +nan |
| Chuva | L1 | Norte | 8 | não | G0 | nan | nan | +nan |
| Chuva | L1 | Sudeste | 8 | não | G0 | nan | nan | +nan |
| Chuva | L1 | Sul | 8 | não | G0 | nan | nan | +nan |
| Chuva | L2a5 | Centro-Oeste | 7 | não | G0 | nan | nan | +nan |
| Chuva | L2a5 | Nordeste | 7 | não | G0 | nan | nan | +nan |
| Chuva | L2a5 | Norte | 7 | não | G0 | nan | nan | +nan |
| Chuva | L2a5 | Sudeste | 7 | não | G0 | nan | nan | +nan |
| Chuva | L2a5 | Sul | 7 | não | G0 | nan | nan | +nan |
| Chuva | L6a10 | Centro-Oeste | 3 | não | G0 | nan | nan | +nan |
| Chuva | L6a10 | Nordeste | 3 | não | G0 | nan | nan | +nan |
| Chuva | L6a10 | Norte | 3 | não | G0 | nan | nan | +nan |
| Chuva | L6a10 | Sudeste | 3 | não | G0 | nan | nan | +nan |
| Chuva | L6a10 | Sul | 3 | não | G0 | nan | nan | +nan |
| Radiação | L1 | Centro-Oeste | 8 | não | G0 | nan | nan | +nan |
| Radiação | L1 | Nordeste | 8 | não | G0 | nan | nan | +nan |
| Radiação | L1 | Norte | 8 | não | G0 | nan | nan | +nan |
| Radiação | L1 | Sudeste | 8 | não | G0 | nan | nan | +nan |
| Radiação | L1 | Sul | 8 | não | G0 | nan | nan | +nan |
| Radiação | L2a5 | Centro-Oeste | 7 | não | G0 | nan | nan | +nan |
| Radiação | L2a5 | Nordeste | 7 | não | G0 | nan | nan | +nan |
| Radiação | L2a5 | Norte | 7 | não | G0 | nan | nan | +nan |
| Radiação | L2a5 | Sudeste | 7 | não | G0 | nan | nan | +nan |
| Radiação | L2a5 | Sul | 7 | não | G0 | nan | nan | +nan |
| Radiação | L6a10 | Centro-Oeste | 3 | não | G0 | nan | nan | +nan |
| Radiação | L6a10 | Nordeste | 3 | não | G0 | nan | nan | +nan |
| Radiação | L6a10 | Norte | 3 | não | G0 | nan | nan | +nan |
| Radiação | L6a10 | Sudeste | 3 | não | G0 | nan | nan | +nan |
| Radiação | L6a10 | Sul | 3 | não | G0 | nan | nan | +nan |
| Tmax | L1 | Centro-Oeste | 8 | não | G0 | nan | nan | +nan |
| Tmax | L1 | Nordeste | 8 | não | G0 | nan | nan | +nan |
| Tmax | L1 | Norte | 8 | não | G0 | nan | nan | +nan |
| Tmax | L1 | Sudeste | 8 | não | G0 | nan | nan | +nan |
| Tmax | L1 | Sul | 8 | não | G0 | nan | nan | +nan |
| Tmax | L2a5 | Centro-Oeste | 7 | não | G0 | nan | nan | +nan |
| Tmax | L2a5 | Nordeste | 7 | não | G0 | nan | nan | +nan |
| Tmax | L2a5 | Norte | 7 | não | G0 | nan | nan | +nan |
| Tmax | L2a5 | Sudeste | 7 | não | G0 | nan | nan | +nan |
| Tmax | L2a5 | Sul | 7 | não | G0 | nan | nan | +nan |
| Tmax | L6a10 | Centro-Oeste | 3 | não | G0 | nan | nan | +nan |
| Tmax | L6a10 | Nordeste | 3 | não | G0 | nan | nan | +nan |
| Tmax | L6a10 | Norte | 3 | não | G0 | nan | nan | +nan |
| Tmax | L6a10 | Sudeste | 3 | não | G0 | nan | nan | +nan |
| Tmax | L6a10 | Sul | 3 | não | G0 | nan | nan | +nan |
| Tmin | L1 | Centro-Oeste | 8 | não | G0 | nan | nan | +nan |
| Tmin | L1 | Nordeste | 8 | não | G0 | nan | nan | +nan |
| Tmin | L1 | Norte | 8 | não | G0 | nan | nan | +nan |
| Tmin | L1 | Sudeste | 8 | não | G0 | nan | nan | +nan |
| Tmin | L1 | Sul | 8 | não | G0 | nan | nan | +nan |
| Tmin | L2a5 | Centro-Oeste | 7 | não | G0 | nan | nan | +nan |
| Tmin | L2a5 | Nordeste | 7 | não | G0 | nan | nan | +nan |
| Tmin | L2a5 | Norte | 7 | não | G0 | nan | nan | +nan |
| Tmin | L2a5 | Sudeste | 7 | não | G0 | nan | nan | +nan |
| Tmin | L2a5 | Sul | 7 | não | G0 | nan | nan | +nan |
| Tmin | L6a10 | Centro-Oeste | 3 | não | G0 | nan | nan | +nan |
| Tmin | L6a10 | Nordeste | 3 | não | G0 | nan | nan | +nan |
| Tmin | L6a10 | Norte | 3 | não | G0 | nan | nan | +nan |
| Tmin | L6a10 | Sudeste | 3 | não | G0 | nan | nan | +nan |
| Tmin | L6a10 | Sul | 3 | não | G0 | nan | nan | +nan |
| UR | L1 | Centro-Oeste | 8 | não | G0 | nan | nan | +nan |
| UR | L1 | Nordeste | 8 | não | G0 | nan | nan | +nan |
| UR | L1 | Norte | 8 | não | G0 | nan | nan | +nan |
| UR | L1 | Sudeste | 8 | não | G0 | nan | nan | +nan |
| UR | L1 | Sul | 8 | não | G0 | nan | nan | +nan |
| UR | L2a5 | Centro-Oeste | 7 | não | G0 | nan | nan | +nan |
| UR | L2a5 | Nordeste | 7 | não | G0 | nan | nan | +nan |
| UR | L2a5 | Norte | 7 | não | G0 | nan | nan | +nan |
| UR | L2a5 | Sudeste | 7 | não | G0 | nan | nan | +nan |
| UR | L2a5 | Sul | 7 | não | G0 | nan | nan | +nan |
| UR | L6a10 | Centro-Oeste | 3 | não | G0 | nan | nan | +nan |
| UR | L6a10 | Nordeste | 3 | não | G0 | nan | nan | +nan |
| UR | L6a10 | Norte | 3 | não | G0 | nan | nan | +nan |
| UR | L6a10 | Sudeste | 3 | não | G0 | nan | nan | +nan |
| UR | L6a10 | Sul | 3 | não | G0 | nan | nan | +nan |
| Vento | L1 | Centro-Oeste | 8 | não | G0 | nan | nan | +nan |
| Vento | L1 | Nordeste | 8 | não | G0 | nan | nan | +nan |
| Vento | L1 | Norte | 8 | não | G0 | nan | nan | +nan |
| Vento | L1 | Sudeste | 8 | não | G0 | nan | nan | +nan |
| Vento | L1 | Sul | 8 | não | G0 | nan | nan | +nan |
| Vento | L2a5 | Centro-Oeste | 7 | não | G0 | nan | nan | +nan |
| Vento | L2a5 | Nordeste | 7 | não | G0 | nan | nan | +nan |
| Vento | L2a5 | Norte | 7 | não | G0 | nan | nan | +nan |
| Vento | L2a5 | Sudeste | 7 | não | G0 | nan | nan | +nan |
| Vento | L2a5 | Sul | 7 | não | G0 | nan | nan | +nan |
| Vento | L6a10 | Centro-Oeste | 3 | não | G0 | nan | nan | +nan |
| Vento | L6a10 | Nordeste | 3 | não | G0 | nan | nan | +nan |
| Vento | L6a10 | Norte | 3 | não | G0 | nan | nan | +nan |
| Vento | L6a10 | Sudeste | 3 | não | G0 | nan | nan | +nan |
| Vento | L6a10 | Sul | 3 | não | G0 | nan | nan | +nan |

## Emenda: salto na emenda ERA5 → L1 (relato)

- Centro-Oeste: Tmax L1 − R1 médio -0.49 °C; Tmin -0.26 °C; chuva +0.33 mm
- Nordeste: Tmax L1 − R1 médio -0.14 °C; Tmin +0.20 °C; chuva +0.12 mm
- Norte: Tmax L1 − R1 médio -0.37 °C; Tmin -0.34 °C; chuva -1.09 mm
- Sudeste: Tmax L1 − R1 médio -0.57 °C; Tmin -0.30 °C; chuva +1.03 mm
- Sul: Tmax L1 − R1 médio -1.51 °C; Tmin -0.48 °C; chuva +2.93 mm
