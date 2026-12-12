# Seus downloads para o SAB_V2, na ordem de prazo (12/12/2026; revisto às ~03h35 depois da conferência do que já está arquivado)

Cada endereço abaixo foi conferido em 12/12/2026 na página da própria fonte. Onde não consegui conferir, está escrito.
Os downloads são feitos no seu aparelho. Depois de cada um, diga na conversa "subi X". Eu pego o arquivo pelo Drive,
anoto origem, data e SHA-256 em `pesquisa/rastro/` e preparo a entrada no SAB. Gravar no repositório ou numa Release
continua pedindo o seu "pode".

**Onde salvar:** Google Drive, pasta "SAB INMET", numa subpasta por fonte (por exemplo "SAB INMET/ghcnd"). Guarde o
arquivo com o nome original e não apague versões antigas.

---


## 0. O que já temos (conferido em 12/12, só leitura)

Conferi as 4 Releases do sab-pedidos (`bruto-inmet`, `bruto-gleam-v4.3a`, `pacotes-2026-12-07`, `pacotes-2026-12-11`),
as pastas do repositório, `registro/FONTES_E_DOWNLOADS.md`, `pesquisa/resultados_d39/FONTES.md` e uma busca no seu
Drive por nome. Não consegui abrir as Releases do sab-motor: o acesso a esse repositório foi bloqueado nesta sessão.
Os registros do sab-pedidos não citam dado de estação guardado no sab-motor.

| Fonte | Situação | Onde | Período e variáveis |
|---|---|---|---|
| INMET automáticas | **temos em parte** (falta novembro de 2026) | Release `bruto-inmet` (27 ZIPs anuais) e cache diário em `pacotes-2026-12-11` | 2000 a 31/10/2026; temperaturas, umidade, radiação, vento, ETo, precipitação |
| INMET convencionais (BDMEP) | **temos** | Release `bruto-inmet` e Drive "SAB INMET" | 1961 a 29/11/2026; temperaturas, umidade, insolação, vento, precipitação |
| ANA telemétricas | **temos** | `pacotes-2026-12-11` (`v19r`) | 01/01 a 30/11/2026; precipitação, 2.991 estações |
| ANA pluviômetros (Hidroweb) | **temos** | `pacotes-2026-12-07` (`d17`) | 1961–2026 (2026 parcial); precipitação, 10.408 séries, com estaduais e setor elétrico |
| ANA vazão e CAMELS-BR | **temos** | `pesquisa/dados/camels*` e `pacotes` | 1961–2025 e 2026 |
| GLEAM 4.3a | **temos** | Release `bruto-gleam-v4.3a` | 1980–2025 |
| Grade do BR-DWGD | **temos** | Earth Engine, `pesquisa/dados/brdwgd/` e cópias no Drive | 1961–2025 |
| Cemaden | **temos em parte** | dentro do `d17` da ANA | só precipitação de 133 dos 2.532 postos do Cemaden que estão na Hidroweb; o resto espera o pedido |
| Lista de estações do BR-DWGD | **não temos** | — | — |
| GHCN-Daily, ISD/GHCNh, GSOD, REDEMET | **não temos** | nada no repositório, nas Releases ou no Drive | — |
| SONDA, LABREN, BSRN | **não temos** | idem | — |
| Agritempo, torres de fluxo, Simepar | **não temos** | idem | — |

No Drive, as pastas e arquivos com "brdwgd" e os vários `estacoes.csv` são cópias do repositório (cadastros do INMET e
resultados), não a lista de estações do BR-DWGD.

---

## 1. Com prazo

### 1.1 Cemaden: resposta do pedido até 21/12/2026
- **Situação:** pedido já aberto em 29/11 (protocolo 01217.009278/2026-17). Não há o que baixar antes da resposta.
- **Onde ver a resposta:** no Informa.BR, em "Ver meus pedidos".
- **Quando chegar:**
  - se vierem arquivos: suba em "SAB INMET/cemaden";
  - se vier um login da plataforma do Cemaden: guarde você mesmo como segredos do GitHub (sab-pedidos → Settings →
    Secrets and variables → Actions) com os nomes `CEMADEN_EMAIL` e `CEMADEN_SENHA`. Não mande o login na conversa.
- **Texto para esclarecimento, recurso ou pedido novo:** `PEDIDO_CEMADEN.md`, nesta pasta.

### 1.2 Cache das automáticas do INMET e telemetria da ANA: já temos
- Os prazos de ~06/01 e ~08/01 eram de vencimento de artefatos do GitHub. Os dois já estão guardados de vez na
  Release `pacotes-2026-12-11`. Nada a baixar.

---

## 2. Sem prazo, na ordem que eu sugiro

### 2.1 INMET automáticas, ano 2026 até novembro
- **Página:** https://portal.inmet.gov.br/dadoshistoricos. Em 11/12 o arquivo de 2026 já aparecia como
  "ANO 2026 (AUTOMÁTICA) - Até 30/11/2026".
- **O que baixar:** só o ZIP de 2026 (~100 MB).
- **Nome no Drive:** `2026 ate 30-11-2026.zip`, em "SAB INMET".
- **Para que serve:** já temos 2000 a 31/10/2026; falta só novembro. Entra numa rodada nova, nunca na V1.9.
- **Passo a passo:** `registro/FONTES_E_DOWNLOADS.md`, seção 2-A.

### 2.2 Aeroportos: GHCNh no lugar do ISD-Lite
- **Mudança importante:** um aviso da NESDIS (NOAA) diz que o ISD foi substituído, não recebe atualização depois de
  24/08/2025, e que o download direto no site da NCEI sairia em 31/07/2026, ficando só no portal de dados abertos da
  NOAA. A página do ISD na NCEI (cópia de 10/12) ainda fala em estações ativas, então as duas fontes da NOAA não batem.
  A NOAA recomenda o GHCNh (dados de hora em hora). A emenda 5 do D38 cita "ISD/GSOD": trocar pelo GHCNh pede uma
  linha nova na emenda, que é decisão sua.
- **Página do GHCNh:** https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html#hourly/
- **O que baixar:** as estações do Brasil, todos os anos disponíveis até 2026: temperatura do ar, ponto de orvalho ou
  umidade relativa, vento e pressão, com a lista das estações (código, latitude, longitude, altitude).
- **Se quiser também o ISD-Lite até 2025:** ele continua no portal de dados abertos da NOAA,
  https://noaa-isd-pds.s3.amazonaws.com/index.html#isd-lite/ (pasta por ano).
- **Salvar em:** "SAB INMET/ghcnh".
- **Não conferi:** a lista de arquivos e o formato do GHCNh. A página é um navegador de pastas da NCEI que só monta a
  lista no navegador; daqui ela abriu vazia. Abra no seu aparelho e me diga o que aparece, se tiver dúvida.

### 2.3 GHCN-Daily (NOAA)
- **Página:** https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily
- **Arquivos:** https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/ e a lista de estações
  https://www.ncei.noaa.gov/pub/data/ghcn/daily/ghcnd-stations.txt
- **O que baixar:** a lista de estações e os arquivos das estações do Brasil (códigos que começam com "BR"), 1961 a
  2026: precipitação, temperatura máxima e mínima do ar.
- **Salvar em:** "SAB INMET/ghcnd".
- **Atenção:** a própria NCEI avisa que os dados não são homogeneizados, e muitas estações brasileiras do GHCN-Daily
  vêm do INMET. Elas contam como "conferência já vista" quando repetirem o INMET (emenda 5).

### 2.4 SONDA (INPE)
- **Página:** https://sonda.ccst.inpe.br/acesso_dados.html. Gratuito, licença CC BY 4.0 (cite a fonte). A página não
  pede cadastro.
- **O que baixar:** todas as 21 estações da lista (https://sonda.ccst.inpe.br/estacoes.html), todos os anos: dados
  solarimétricos (radiação solar global, direta e difusa) e, onde houver, meteorológicos e anemométricos.
- **Salvar em:** "SAB INMET/sonda".
- **LABREN:** é o laboratório do INPE que mantém a SONDA. Não achei uma página de dados separada do LABREN; os dados
  são os da SONDA.
- **Não conferi:** o formato dos arquivos (a página remete a "Sobre a base de dados").

### 2.5 Embrapa Agritempo
- **Não conferi o endereço oficial:** a busca de 12/12 só achou publicações da Embrapa sobre o sistema, não a página
  de dados. Abra o Agritempo pelo site da Embrapa e me diga se ele exporta séries por estação.
- **O que baixar, se exportar:** estações com temperatura do ar, umidade relativa do ar, radiação solar, vento e
  precipitação, todos os anos, com a lista das estações. Só as que não são do INMET servem como rede nova.
- **Salvar em:** "SAB INMET/agritempo".

### 2.6 Lista de estações do BR-DWGD
- **Página do autor:** https://sites.google.com/site/alexandrecandidoxavierufes/brazilian-daily-weather-gridded-data
  (versão v_3.2.4, 1961 a 2025).
- **Situação:** a página não oferece a lista de estações. Ela indica o e-mail do autor para pedidos específicos.
- **Primeiro olhe a pasta do autor no Drive** (o link "NetCDF compactado (ZIP)" da página dele). O registro do SAB diz
  que o autor também publica os dados de estação usados; daqui essa pasta deu erro 403, então só você consegue abrir.
  Se a lista estiver lá, baixe só ela.
- **O que pedir ao autor:** a lista dos pluviômetros e estações usados na v_3.2.4, com código, fonte (ANA, INMET ou
  agência estadual), latitude, longitude e período, e para quais variáveis cada fonte entrou.
- **Para que serve:** saber quais estações já estão no BR-DWGD, para contar o ganho do D39 e marcar as conferências
  já vistas.
- **Salvar em:** "SAB INMET/brdwgd".

### 2.7 BSRN
- **Página:** https://bsrn.awi.de/data/data-retrieval-via-pangaea/ (pelo PANGAEA, sem conta). Pelo FTP precisa de
  conta de leitura, pedida à pessoa indicada em https://bsrn.awi.de/data/data-retrieval-via-ftp/.
- **O que baixar:** as estações brasileiras (pelo menos Florianópolis e São Martinho da Serra, que a SONDA lista como
  BSRN), todos os meses: radiação solar global, direta e difusa, e radiação de onda longa.
- **Salvar em:** "SAB INMET/bsrn". **Só no Drive:** as regras do BSRN proíbem repassar os dados brutos a terceiros
  sem autorização, e o sab-pedidos é público. Então os brutos do BSRN não vão para Release nem para o repositório.
- **Citação:** cada conjunto do PANGAEA traz a citação; a referência geral é Driemel et al. (2018).

### 2.8 Torres de fluxo
- **LBA (NASA ORNL DAAC):** https://daac.ornl.gov/cgi-bin/dsviewer.pl?ds_id=1174 (rede de 9 torres no Brasil,
  1999–2006: calor latente, calor sensível, saldo de radiação, precipitação, temperatura do ar e umidade do solo).
  O download costuma pedir login gratuito no Earthdata; a página não deixa claro.
- **AmeriFlux:** https://ameriflux.lbl.gov (busque os sítios com código "BR-"; precisa de conta gratuita; sítios
  CC-BY-4.0 ou com a política antiga, que pede contato com os responsáveis).
- **Salvar em:** "SAB INMET/fluxo".

### 2.9 Simepar (Paraná)
- **Não há download aberto.** É pedido formal, como o do Cemaden (texto modelo em `registro/FONTES_E_DOWNLOADS.md`,
  seção 2-D). Não conferi a página de contato do Simepar em 12/12.

### 2.10 REDEMET (DECEA)
- **Não conferi o endereço oficial** em 12/12 (a busca não achou a página de dados). Os METAR dos aeroportos
  brasileiros também entram no GHCNh (2.2), então a REDEMET fica por último.

---

## O que acontece depois de cada download
1. Você diz "subi X".
2. Eu confiro o arquivo pelo Drive, anoto origem, data e SHA-256 em `pesquisa/rastro/` e atualizo
   `pesquisa/resultados_d39/FONTES.md` (§2 vira §1, "redes já baixadas").
3. A cópia permanente numa Release `bruto-<fonte>` e o uso no D39 e na fase 2 do D38 pedem o seu "pode", cada um.
