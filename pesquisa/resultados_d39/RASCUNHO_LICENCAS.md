# RASCUNHO: licença de cada fonte de estações (25/12/2026; só leitura na internet; nada decidido)

Item 8 do bloco de 25/12/2026. Serve para a pergunta do nº 388: pode guardar partes com dados de estação em artefato de um repositório público? **Nada aqui é parecer jurídico.** Onde está "não achei", não quer dizer que não exista. O NASA POWER é produto de modelo e o BR-DWGD é feito de estações já listadas; a licença dos dois não foi levantada aqui.

| Fonte | O que achei | O que falta | Página |
|---|---|---|---|
| Regra geral federal (INMET, ANA, CEMADEN) | Decreto 8.777/2016, art. 4º (redação do Decreto 9.903/2019): dados do Poder Executivo federal disponibilizados são de livre utilização; § 2º: quando há direitos de terceiros, o governo indica o detentor e as condições; art. 2º, III: creditar a autoria ou a fonte | confirmar que cada base está coberta como dado aberto | https://planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8777.htm |
| INMET (convencionais e automáticas) | o portal diz que os dados são de acesso gratuito; **não achei** licença nem termo de redistribuição nas páginas lidas | termo do INMET para redistribuir a série | https://portal.inmet.gov.br/sobre ; https://portal.inmet.gov.br/servicos/bdmep-dados-historicos |
| ANA, dados abertos | a página diz que os dados abertos são disponibilizados livremente, sem restrição de licenças; o rodapé do site traz CC BY-ND 3.0 (sem derivações) para o "conteúdo do site" | qual das duas vale para as séries do HidroWeb | https://www.gov.br/ana/pt-br/acesso-a-informacao/dados-abertos/dados-abertos/ |
| Redes estaduais e do setor elétrico hospedadas no HidroWeb (SPÁGUAS, SUDENE, IAT, FUNCEME e outras) | são de terceiros; **não conferi** os termos de nenhuma | termos de cada operadora | — |
| NOAA GHCN-Daily | o catálogo data.gov marca CC0 (domínio público), mas também traz "otherRestrictions" sem explicar; há restrição antiga da OMM (Resolução 40) para dados de fora dos EUA em outros conjuntos (https://iridl.ldeo.columbia.edu/SOURCES/.NOAA/.NCDC/.GDCN/.agreement.html) | se a restrição alcança as estações brasileiras do GHCN-Daily (o documento do NCEI não foi lido: o site recusa robôs) | https://catalog.data.gov/dataset/global-historical-climatology-network-daily-ghcn-daily-version-3 |
| NOAA GHCNh | o registro do NCEI pede citação (Menne et al., 2023, doi 10.25921/jp3d-3v19) e nega garantia; **não lista licença** | se há restrição para estações brasileiras | https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C01688/html |
| SONDA (INPE) | CC BY 4.0: pode usar e redistribuir, citando o INPE e a Rede SONDA | nada | https://sonda.ccst.inpe.br/acesso_dados.html |
| BSRN (FLO, SMS, PTR) | os dados **não podem ser repassados sem aprovação** do WRMC; venda proibida; citar o conjunto de cada estação | a aprovação, se um dia for preciso publicar séries | https://bsrn.awi.de/data/conditions-of-data-release |
| Torres LBA (ORNL DAAC) | a página do conjunto lido traz a citação (doi 10.3334/ORNLDAAC/1842) e **não traz licença** | a política de uso do ORNL DAAC e a dos outros conjuntos da pasta `fluxo` | https://daac.ornl.gov/LBA/guides/CD32_Fluxes_Brazil.html |
| CHIRPS (produto) | domínio público | se vale também para as listas de estações (`stationsUsed`); a autorização de download está em `pesquisa/resultados_d39/FONTES.md` §10 | https://developers.google.com/earth-engine/datasets/catalog/UCSB-CHG_CHIRPS_DAILY |
| CEMADEN | **não achei** termo de uso nem licença; os dados foram pedidos por ele (fora da primeira rodada) | termo que veio com a entrega | — |
| CAMELS-BR (vazão) | CC-BY-4.0 (já registrado) | nada | `pesquisa/dados/camels/LEIA.md` |

**Situação (sem decidir):** onde o uso é livre com crédito (SONDA, e a regra federal para os dados do Executivo que estejam abertos), o crédito é o mínimo. Para colocar **séries de estação** em artefato ou Release público, não há licença de redistribuição conferida para INMET, ANA HidroWeb nem redes de terceiros, e a BSRN pede aprovação para repassar. A nota do nº 414 (as séries não saem da máquina) segue valendo.

**Atenção:** o repositório é público e já há Releases com séries do INMET, da ANA e do GHCN-Daily (`pesquisa/resultados_d39/FONTES.md` §5 e §9: `bruto-inmet`, `pacotes-2026-12-07`, `pacotes-2026-12-11`, `pacotes-2026-12-22`). Este rascunho não muda nada nelas.
