# Janela de acúmulo da precipitação de cada dia (só informação; não sai nos arquivos entregues)

Desde a rotina de pedidos 2026.12.06 e o painel 2026.12.6 (decisão do responsável em 06/12/2026), a coluna
`Janela_Chuva_UTC` não sai mais nos CSV diários. A informação fica documentada aqui:

| Período | Fonte do dia | Janela de acúmulo (UTC) | Em Brasília |
|---|---|---|---|
| 1961–2025 (`Tipo_Dado` = Historico_Observado) | BR-DWGD | 12 UTC do dia anterior a 12 UTC do dia (12-12 UTC, D-1 a D) | 9 h a 9 h |
| 2026 (`Tipo_Dado` = Provisorio_ERA5) | ERA5-Land calibrado | 00 a 24 UTC do dia (dia civil em UTC) | 21 h do dia anterior a 21 h do dia |
| Previsão (`Tipo_Dado` = Previsao_GFS) | GFS calibrado | 00 a 24 UTC do dia | 21 h do dia anterior a 21 h do dia |

Os valores não são ajustados entre as janelas. Na passagem de 2025 para 2026 a janela muda de 12-12 UTC para 00-24 UTC.
Testes do efeito da janela: D20 (`pesquisa/resultados_d20/`), decisão "a janela do dia fica como hoje".
