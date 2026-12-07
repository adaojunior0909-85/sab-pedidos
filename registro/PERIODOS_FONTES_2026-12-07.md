> **Nota (07/12/2026, ~18h, Brasília):** a proposta de "data de corte comum" (§ do corte comum) **não foi adotada**. O responsável escolheu o máximo de dados por variável e por fonte, com a regra do mês válido, 2026 parcial e o ano completo em janeiro de 2027 (emenda 12 do D37). Este arquivo fica como registro; as datas medidas estão em `registro/INVENTARIO_PERIODOS.md`.

# Período de cada variável e de cada fonte + proposta de "data de corte comum" (07/12/2026)

**Legenda:**
- ✅ confirmado nos arquivos do SAB (protocolos, LOGs, resultados);
- 🔎 período publicado pela fonte; o fim exato muda com o atraso de publicação e **precisa ser medido** (ver §3).

## 1. O SAB

| Parte | Início | Fim | Origem |
|---|---|---|---|
| Histórico das 7 variáveis do BR-DWGD (precipitação, temperaturas máxima e mínima, umidade relativa, radiação solar, vento a 2 m, ETo) | 01/01/1961 | 31/12/2025 ✅ | BR-DWGD v_3.2.4 |
| Variáveis do solo e da água (umidade do solo, escoamentos, ET real, transpiração, temperaturas do solo e da folha) | 01/01/1961 | até hoje, com ~5 dias de atraso 🔎 | ERA5-Land (calibrado) |
| 2026, todas as variáveis | 01/01/2026 | até hoje, com ~5 dias de atraso ✅ | ERA5-Land calibrado (motor V1.7/V1.8) |
| Previsão | hoje | +15 dias | GFS |

## 2. As fontes de conferência e calibração

| Fonte | Variáveis | Início | Fim | Atraso típico |
|---|---|---|---|---|
| Convencionais do INMET (626) | as 7 + insolação | 1961 ✅ | 29/11/2026 ✅ (baixado em 29/11) | dias |
| Automáticas do INMET (686) | as 7 | 2000 ✅ | 2026 (último ZIP) 🔎 | dias a semanas |
| Pluviômetros da ANA (16.652 a 20.847) | precipitação | 1961 ✅ | 2026 🔎 | **meses a anos** (consistência) |
| Telemétricas da ANA | precipitação, vazão | ~2010 🔎 | quase em tempo real | horas |
| Vazão (CAMELS-BR v1.1 e ANA) | escoamento | 1961 ✅ | CAMELS-BR termina antes (versão de 2020) 🔎; ANA 2026 | meses |
| SMAP L3 (0–5 cm) | umidade do solo | 31/03/2015 ✅ | hoje − ~2 dias 🔎 | dias |
| SMAP L4 (0–100 cm) | umidade do solo | 31/03/2015 ✅ | hoje − ~3 dias 🔎 | dias |
| GLDAS 2.0 | umidade e temperatura do solo | 1948 | 31/12/2014 ✅ | — (encerrado) |
| GLDAS 2.1 | umidade e temperatura do solo | 2000 ✅ | **~1 a 2 meses atrás** 🔎 (causa da falha da U em 2026) | 1–2 meses |
| GLEAM 4.3a | ET real, transpiração, umidade do solo | 1980 ✅ | 2025 ✅ | anual |
| MOD16 | ET real | 2001 ✅ | ~1–2 meses atrás 🔎 | 1–2 meses |
| MODIS LST (Terra) | temperatura da superfície | 2000 ✅ | 2026 com **meses faltando** ✅ (causa da falha da S em 2026) | ~1 semana e falhas |
| CHIRPS | precipitação | 1981 | mês anterior 🔎 | ~1 mês |
| PERSIANN-CDR | precipitação | 1983 | meses atrás 🔎 | meses |
| IMERG (final) | precipitação | 06/2000 | ~3,5 meses atrás 🔎 | 3,5 meses |
| NASA POWER | temperaturas, umidade, radiação, vento | 1981 | quase em tempo real 🔎 | dias |
| BSRN / SONDA | radiação solar | conforme a estação 🔎 | conforme a estação 🔎 | variável |
| ONI/RONI | índice El Niño | 1950 | mês anterior ✅ (rotina dia 11) | 1 mês |
| MapBiomas | uso do solo | 1985 | 2023 ✅ | anual |

**O problema que isso cria:** cada fonte termina numa data diferente, e hoje cada script usa "até 2026". Quando uma fonte ainda não publicou um mês (GLDAS 2.1, MODIS), o pedido **quebra** (U e S) ou compara períodos diferentes entre as variáveis.

## 3. Proposta: data de corte comum (DCC)

### 3.1 Inventário automático (só leitura, no GitHub)
Uma tarefa nova, `inventario_periodos`, mede de cada fonte:
- primeira data, última data e meses com falha;
- quantidade de unidades por mês (estações, postos, células).

Ela grava `registro/INVENTARIO_PERIODOS.md` e `rotinas/conferencia/periodos.json`, e roda **todo dia 5 do mês** e
antes de cada rodada de decisões.

### 3.2 Uma só data final para cada análise
- **DCC** = o **último mês completo** (≥ 90% dos dias, sem falha de 5 seguidos: a regra da emenda 11) **presente em
  todas as fontes daquela comparação**.
- Todos os scripts leem a DCC do `periodos.json`. O que vem depois dela é ignorado e não derruba mais nada.
- Exemplo: na umidade do solo com SMAP + GLDAS 2.1, se o GLDAS 2.1 vai até setembro de 2026, a DCC é 30/09/2026,
  para o SAB e para o SMAP.

### 3.3 Três janelas fixas para calibrar, escolher e testar
Seguem a literatura de teste em amostra separada (Klemeš 1986; Maraun e Widmann 2018; emenda 7, B2):

| Janela | Período | Uso |
|---|---|---|
| Ajuste | o período **mais longo comum** de cada família de fontes até 31/12/2020 | estima a correção (quantis, fatores) |
| Escolha | 2021–2025 | escolhe o método (nunca usado no ajuste) |
| Teste independente | 2026 até a DCC | confirma; cresce mês a mês sem mudar a correção |

As janelas de ajuste ficariam assim:

| Família | Ajuste |
|---|---|
| Automáticas do INMET | 2000–2020 |
| SMAP | 2015–2020 |
| GLEAM, convencionais e ANA | 1961/1980–2020 |
| Normal climatológica | 1991–2020 (normal da OMM, WMO-No. 1203) e 1961–2025 (normal do SAB) |

### 3.4 Correção sempre com o mesmo fim
- **Os parâmetros ficam congelados.** A correção estimada no ajuste é aplicada igual em todo o período corrigido
  (1961 até a DCC), e o fim corrigido é **o mesmo para todas as variáveis**: a menor DCC entre as variáveis que entram
  na mesma conta (por exemplo, a ETo depende das 5 meteorológicas).
- **Revisão anual (todo janeiro):** a janela de ajuste anda 1 ano, o teste refaz e a troca só acontece pela regra do
  D38 (melhora entra; não inferior entra com aviso; veto vai para tratamento individual).
- **Máximo de dados:** cada comparação usa **todo** o período comum das suas fontes. Uma fonte que termina antes
  (GLDAS 2.0 em 2014, CAMELS-BR) entra até o fim dela, como verdade extra, sem encurtar as outras.
- **Rastro:** cada resultado diz a DCC usada e o número de unidades por período.

## 4. O que resolve hoje
- A falha da U em 2026 (GLDAS 2.1 sem os últimos meses) e a da S em 2026 (MODIS sem um mês) deixam de existir: os
  meses depois da DCC ficam de fora e entram na rodada do mês seguinte.
- Todas as variáveis do quadro único passam a ter o mesmo fim e os mesmos meses, tornando a comparação justa.
