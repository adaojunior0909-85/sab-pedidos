# Conferência da localização das estações (31/12/2026 e 01/01/2027; registro nº 568)

Pedido do responsável na conversa do artigo: conferir, em todas as estações e não numa amostra, se cada uma está no lugar declarado.
Nada aqui muda dado, código da conta, protocolo ou a rodada em andamento. Não é o "pode gravar" do V2.

## Como foi feito
- Cada ponto foi cruzado com a malha municipal do IBGE de 2024 (`BR_Municipios_2024`, geoftp.ibge.gov.br) e comparado com o município, a UF ou o nome do cadastro.
- Fontes: arquivos da pasta "SAB INMET" do responsável (INMET, Cemaden, BSRN, inventário da ANA), lista congelada de séries, listas da NOAA (GHCN-Daily e GHCNh), SONDA e LBA.
- A primeira parte rodou numa célula de Colab (`celula_localizacao_estacoes.py`), sem login.

## Resultado
Totais por rede em `resumo_por_rede.csv`: 29.979 estações, 26.277 sem divergência e 3.702 marcadas.
"Marcada" não quer dizer errada (divisa, arredondamento, mudança pequena). "Sem divergência" não prova a coordenada.

## O que está e o que não está aqui
| Aqui | Fora do repositório público |
|---|---|
| lista completa e marcadas de INMET, GHCN-Daily, GHCNh, SONDA e LBA | listas do Cemaden (licença não conferida) e da BSRN (não pode repassar) |
| totais de todas as redes, programas, auditoria, SHA-256 | lista dos postos marcados da ANA (pelo nº 534, lista desse tipo só sai cifrada) |

Os arquivos completos ficam com o responsável; `SHA256_dos_arquivos_completos.txt` permite provar que são os mesmos.

## Arquivos
- `AUDITORIA.md`: conferência das decisões antes do registro.
- `resumo_por_rede.csv`, `estacoes_INMET_GHCN_SONDA_LBA.csv.gz`, `marcadas_INMET_GHCN_SONDA_LBA.csv` (separador `;`).
- `celula_localizacao_estacoes.py`, `montar_lista.py`, `montar_ghcnh_sonda_lba.py`.

## Limites
- 17 falsos avisos de "longe" na ANA, vindos do código do município do inventário, foram corrigidos na planilha final e continuam no CSV do Colab.
- Nenhum documento do INMET foi consultado. As datas do posto 1243005 não foram comparadas com as da 83238 (o posto não tem série no projeto).
