# Fontes dos dados do SAB e dos testes: como provar a origem de cada uma (06/12/2026)

Regra (pedido do responsável, 06/12: "Pode release e rastreabilidade"): todo arquivo de fora tem origem exata, data,
tamanho e SHA-256 no `manifesto_<fonte>.jsonl` desta pasta; onde a fonte pode mudar ou sumir, a cópia fica numa Release
do GitHub (não vence). O código usado em cada resultado é o commit registrado no manifesto e no histórico do git.

Passo a passo de cada download, links atuais e o que trocar se mudarem: `registro/FONTES_E_DOWNLOADS.md` (09/12).

## Fontes baixadas como arquivo (manifesto com SHA-256)
| Fonte | Versão | Origem | Cópia permanente |
|---|---|---|---|
| GLEAM (T5) | 4.3a mensal, 1980–2025 | SFTP aether.ugent.be:2225 (conta do responsável) | Release `bruto-gleam-v4.3a`: recorte do Brasil de cada arquivo, valores sem alteração; o SHA-256 do arquivo global original fica no manifesto |
| INMET automáticas (M1, D24, D6H) | ZIPs anuais 2000–2026 | Drive do responsável, pasta "SAB INMET" (cópia do portal do INMET) | Release `bruto-inmet` |
| INMET convencionais (D23) | "BDMEP conv.zip", 626 estações, 1961–2026 | Drive do responsável | Release `bruto-inmet` |
| CAMELS-BR (vazão, bacias) | Zenodo registro 3964745 | https://zenodo.org/records/3964745 (DOI permanente) | o próprio Zenodo; as tabelas usadas estão em `pesquisa/dados/camels_d12/` |
| ANA (pluviômetros e telemétricas; desde 09/12 as 5.208 telemétricas ativas do Brasil, código sem zeros à esquerda) | série baixada no dia (o webservice não tem versão) | https://telemetriaws1.ana.gov.br/ServiceANA.asmx | as séries baixadas estão nos artefatos `grandes-*` → Release `pacotes-<data>` com SHA-256 de cada arquivo |
| RONI (NOAA CPC) | arquivo do dia | https://www.cpc.ncep.noaa.gov/data/indices/RONI.ascii.txt | `pesquisa/dados/roni_cpc.csv` no repositório |
| NASA POWER | API do dia | https://power.larc.nasa.gov/api/ | resultados em `pesquisa/resultados_power/` |
| MODIS pelo AppEEARS | pedido do dia | https://appeears.earthdatacloud.nasa.gov/api | artefatos → Release `pacotes-<data>` |

## Fontes lidas no Google Earth Engine (versão fixa no nome da coleção; só leitura)
O SAB_V1 é o asset do próprio projeto (`projects/clima-492922/assets/SAB_V1`), permanente e nunca regravado no
histórico. As outras coleções têm versão no identificador (o catálogo do Earth Engine guarda as versões):

| Coleção | Uso |
|---|---|
| `ECMWF/ERA5_LAND/DAILY_AGGR`, `ECMWF/ERA5_LAND/MONTHLY_AGGR`, `ECMWF/ERA5_LAND/HOURLY` | base de 2026, D23, cascata |
| `projects/ee-alexandrexavier/assets/BR-DWGD` | histórico 1961–2025 (Xavier et al.) |
| `NASA/SMAP/SPL3SMP_E/006`, `NASA/SMAP/SPL4SMGP/008` | umidade do solo (U, D13) |
| `NASA/GLDAS/V021/NOAH/G025/T3H`, `NASA/GLDAS/V20/NOAH/G025/T3H` | umidade e temperatura do solo (U, S) |
| `MODIS/061/MOD16A2GF`, `MODIS/061/MOD11A2`, `MODIS/061/MYD11A2` | ET real (T4), temperatura da folha (S) |
| `UCSB-CHG/CHIRPS/DAILY`, `UCSB-CHG/CHIRPS/PENTAD`, `NASA/GPM_L3/IMERG_V07`, `NASA/GPM_L3/IMERG_MONTHLY_V07`, `NOAA/PERSIANN-CDR` | precipitação de outras bases (D23) |
| `IDAHO_EPSCOR/TERRACLIMATE`, `NOAA/CDR/OISST/V2_1` | comparações e RONI |
| `USGS/SRTMGL1_003`, `CGIAR/SRTM90_V4`, `MERIT/Hydro/v1_0_1` | altitude, declividade, rede de drenagem |
| `OpenLandMap/SOL/SOL_SAND-…/v02`, `OpenLandMap/SOL/SOL_CLAY-…/v02` | textura do solo |
| `FAO/GAUL/2015/level0`, `level1`, `FAO/GAUL_SIMPLIFIED_500m/2015/level1` | divisas (estados e municípios) |
Para refazer: o código de cada teste (commit no manifesto ou no `git log`) com o mesmo identificador de coleção.
