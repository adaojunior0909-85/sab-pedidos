# Downloads do SAB_V2: passo a passo conferido (12/12/2026, ~09h de Brasília)

Substitui as partes erradas da lista anterior de downloads (`LISTA_DOWNLOADS.md`, fora do repositório). Estado de cada fonte: `ESTADO_DOWNLOADS_2026-12-12.md`. Cada link abaixo foi aberto em 12/12/2026
na página da própria fonte, salvo onde está escrito "não conferi".

## O que mudou em relação à lista anterior
- **INMET e ANA não vencem mais.** O vencimento de janeiro era dos artefatos do GitHub (o mais novo, 10/01/2027). Os
  caches estão registrados como guardados de vez na Release `pacotes-2026-12-11` (`pesquisa/rastro/PACOTES_2026-12-11.md`
  e `registro/SAB_V2_DECISOES.md`, 12/12 03h16). Daqui não consegui abrir a página da Release para ver os arquivos.
- **BSRN pede conta:** a página do BSRN diz que no PANGAEA os dados só saem "depois de você entrar" (login). A lista
  anterior dizia "sem conta".
- **Agritempo não tem download:** o Termo de Uso diz que os dados brutos só podem ser usados com autorização dos
  titulares (Embrapa e Cepagri/Unicamp). Vira pedido formal, como o Simepar.
- **REDEMET:** tem uma API oficial com METAR desde 01/01/2003, mas pede cadastro e chave.
- **Torres LBA:** o link antigo (ds_id=1174) está com acesso restrito; a versão 2 (DOI 10.3334/ORNLDAAC/1842) é aberta.
- **GHCNh:** a página é um navegador de pastas que só monta a lista no navegador. Os arquivos ficam em
  `hourly/access/by-station/GHCNh_<código>_por.psv` (padrão tirado do pacote worldmet do CRAN, não da NOAA).

## Onde salvar
Google Drive, pasta **SAB INMET** (https://drive.google.com/drive/folders/1P65n8WJ1bsIc0G8wOxnGUbZM0mAXXB4q), uma
subpasta por fonte, nome original do arquivo, sem apagar versões antigas. Depois de cada uma, diga "subi X".

---

## 1. INMET automáticas 2026 (até 30/11) — celular ou notebook
1. Abra https://portal.inmet.gov.br/dadoshistoricos
2. Desça até **ANO 2026 (AUTOMÁTICA) - Até 30/11/2026** e toque. Baixa o `2026.zip` (~100 MB).
   Link direto: https://portal.inmet.gov.br/uploads/dadoshistoricos/2026.zip
3. Drive → **SAB INMET** → **Novo** → **Upload de arquivo** → escolha o `2026.zip`.
4. Renomeie para `2026 ate 30-11-2026.zip`. Não apague o `2026 ate 31-10-2026.zip`.
5. Diga "subi o INMET 2026".

## 2. GHCN-Daily (NOAA) — notebook
- Página: https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily
- Pasta: https://www.ncei.noaa.gov/pub/data/ghcn/daily/ (ghcnd-stations.txt de 05/12/2026; pasta `by_station/`,
  um arquivo por estação com todo o período e todas as variáveis).
- O que interessa: estações com código começando em **BR**; PRCP (precipitação), TMAX e TMIN.
- Pelo navegador: abra `by_station/`, use Ctrl+F "BR" e baixe cada arquivo. São muitos; o comando abaixo faz tudo.
- **Windows, PowerShell** (Iniciar → digite PowerShell → abra → cole):

```powershell
$ProgressPreference = 'SilentlyContinue'
$dest = "$HOME\Downloads\ghcnd"; New-Item -ItemType Directory -Force $dest | Out-Null
$base = "https://www.ncei.noaa.gov/pub/data/ghcn/daily/"
Invoke-WebRequest ($base + "ghcnd-stations.txt") -OutFile "$dest\ghcnd-stations.txt" -UseBasicParsing
$lista = (Invoke-WebRequest ($base + "by_station/") -UseBasicParsing).Links.href | Where-Object { $_ -like "BR*" } | Sort-Object -Unique
"$($lista.Count) arquivos do Brasil"
foreach ($f in $lista) { try { Invoke-WebRequest ($base + "by_station/" + $f) -OutFile "$dest\$f" -UseBasicParsing } catch { "falhou: $f" } }
"pronto"
```
- Depois, suba a pasta `Downloads\ghcnd` inteira em **SAB INMET/ghcnd** (Drive → Novo → Upload de pasta).

## 3. GHCNh, aeroportos de hora em hora (NOAA) — notebook
- Página: https://ncei.noaa.gov/products/global-historical-climatology-network-hourly
- Lista de estações: https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt
- Pastas (abrem no navegador do notebook): por ano
  https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html#hourly/access/by-year/ e pacotes
  https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html#hourly/archive/
- Código das estações: 11 caracteres, os 2 primeiros são o país (**BR**).
- Variáveis: temperatura do ar, ponto de orvalho, umidade relativa, vento, pressão (o arquivo traz todas).
- **Windows, PowerShell:**

```powershell
$ProgressPreference = 'SilentlyContinue'
$dest = "$HOME\Downloads\ghcnh"; New-Item -ItemType Directory -Force $dest | Out-Null
$oa = "https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/"
Invoke-WebRequest ($oa + "doc/ghcnh-station-list.txt") -OutFile "$dest\ghcnh-station-list.txt" -UseBasicParsing
$ids = Get-Content "$dest\ghcnh-station-list.txt" | ForEach-Object { if ($_ -match '^\W*(BR[A-Z0-9]{9})') { $Matches[1] } } | Sort-Object -Unique
"$($ids.Count) estações do Brasil"
foreach ($id in $ids) { try { Invoke-WebRequest ($oa + "access/by-station/GHCNh_" + $id + "_por.psv") -OutFile "$dest\GHCNh_${id}_por.psv" -UseBasicParsing } catch { "falhou: $id" } }
"pronto"
```
- Se aparecer "0 estações" ou todas "falhou", me mande as 5 primeiras linhas da lista e eu ajusto.
- Suba em **SAB INMET/ghcnh**.

## 4. SONDA (INPE) — notebook
- Página: https://sonda.ccst.inpe.br/acesso_dados.html (aba **Tabela**: 20 estações solarimétricas). Licença CC BY 4.0;
  sem cadastro.
- Em cada estação (ex.: https://sonda.ccst.inpe.br/est_brasilia.html): clique no **ano** para baixar todos os meses
  daquele ano (ZIP), ou no mês. Brasília tem só solarimétricos; meteorológicos e anemométricos aparecem como "Não
  disponíveis" ali.
- **Windows, PowerShell** (baixa só os ZIPs anuais de todas as estações):

```powershell
$ProgressPreference = 'SilentlyContinue'
$dest = "$HOME\Downloads\sonda"; New-Item -ItemType Directory -Force $dest | Out-Null
$site = [Uri]"https://sonda.ccst.inpe.br/acesso_dados.html"
$est = (Invoke-WebRequest $site -UseBasicParsing).Links.href | Where-Object { $_ -like "*est_*.html" } | Sort-Object -Unique
"$($est.Count) estações"
foreach ($e in $est) {
  $pag = [Uri]::new($site, $e)
  $zips = (Invoke-WebRequest $pag -UseBasicParsing).Links.href | Where-Object { $_ -like "*.zip" -and $_ -notmatch '_\d{4}_\d{2}_' }
  foreach ($z in $zips) { $u = [Uri]::new($pag, $z); $nome = Split-Path $u.AbsolutePath -Leaf
    try { Invoke-WebRequest $u -OutFile "$dest\$nome" -UseBasicParsing } catch { "falhou: $nome" } }
}
"pronto"
```
- Suba em **SAB INMET/sonda**.

## 5. BSRN (estações brasileiras) — notebook, com conta do PANGAEA
- Página: https://bsrn.awi.de/data/data-retrieval-via-pangaea/
- Precisa entrar numa conta do PANGAEA (gratuita). Criar a conta é com você.
- Achar as estações: https://www.pangaea.de/?q=%40BSRNcollection (uma coleção por estação) ou a busca do PANGAEA
  com o nome da estação. Baixe pelo menos Florianópolis e São Martinho da Serra
  (a SONDA lista as duas como BSRN); se a lista do PANGAEA mostrar outra estação no Brasil, baixe também.
- Escolha radiação de onda curta global, direta e difusa e onda longa (registros LR 0100), formato texto.
- Tudo em UTC. O BSRN pede que o usuário faça o próprio controle de qualidade.
- Suba em **SAB INMET/bsrn**, só no Drive: as regras do BSRN não deixam repassar os brutos, e o sab-pedidos é público.

## 6. Lista de estações do BR-DWGD — celular
- Página do autor: https://sites.google.com/site/alexandrecandidoxavierufes/brazilian-daily-weather-gridded-data
  (v_3.2.4). A página não traz a lista.
- Abra o link **"NetCDF files compressed (ZIP), here"** (pasta do Drive do autor) e procure arquivo de estações.
- Se não houver: o e-mail do autor na página é alexandre.xavier@ufes.br.

## 7. Torres de fluxo LBA — notebook, provável login gratuito da NASA
- Versão 2 (aberta): https://www.earthdata.nasa.gov/data/catalog/ornl-cloud-cd32-fluxes-brazil-1842-2
  (9 torres, 1999–2006, 36 arquivos, ~2 GB; diz "openly shared, without restriction").
- A página não mostra o botão de download direto; o download da NASA costuma pedir conta Earthdata (gratuita, sua).
- AmeriFlux (https://ameriflux.lbl.gov, sítios "BR-"): pede conta; não reconferi hoje.
- Suba em **SAB INMET/fluxo**.

## 8. REDEMET (DECEA) — por último
- API oficial: https://api-redemet.decea.mil.br/mensagens/metar/{localidades}, METAR desde 01/01/2003, com
  parâmetros `data_ini` e `data_fim` (AAAAMMDDHH), ~8.760 mensagens por pedido.
- Precisa de chave: cadastro em https://api-redemet.decea.mil.br/cadastro-api/ (é com você). A chave não vem para a
  conversa; se for usada pela fila, vai como segredo do GitHub.
- Os METAR dos aeroportos já entram no GHCNh (item 3), então só vale a pena se o GHCNh faltar algum aeroporto.

## 9. Pedidos formais (não há download)
> **12/12 09h22: Adão abandonou os pedidos ao Agritempo e ao Simepar.** O do Cemaden, já aberto, segue esperando a resposta.
- **Agritempo (Embrapa/Cepagri):** Termo de Uso https://www.agritempo.gov.br/br/termo-de-uso/ — dados brutos só
  com autorização. Canal: SAC da Embrapa, https://www.embrapa.br/fale-conosco/sac/
- **Simepar:** pedido formal (texto modelo em `registro/FONTES_E_DOWNLOADS.md`, §2-D). Não reconferi o contato hoje.
- **Cemaden:** pedido aberto em 29/11 (protocolo 01217.009278/2026-17); o órgão responde até 21/12/2026.

## Outra rota, pendente de decisão sua
A emenda 5 do D38 diz que a fila do GitHub pode baixar as redes de fora com um "pode" por fonte; as conversas de
11–12/12 recusaram essa rota. Está em `SAB_V2_DECISOES.md` (12/12 03h16) como conflito a decidir.
