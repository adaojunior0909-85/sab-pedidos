# D39 EVAonline: critérios fixados ANTES de ver os dados (09/12/2026, ~18h45 Brasília)

Regra 5 do CLAUDE.md: escritos e gravados no GitHub antes de baixar o ZIP; o ZIP nunca foi aberto nesta conversa (o
contêiner bloqueia zenodo.org) e só será lido pela tarefa `d39_evaonline` na fila. Não mudam protocolo, margem nem regra
existente: o EVAonline entra só como conferência e métrica de comparação (palavras do responsável). Nada aqui decide.

- Autorização (responsável, 09/12/2026 18h36): "Pode criar a tarefa d39_evaonline na fila (baixa o ZIP do Zenodo no
  Actions, confere as colunas e as cidades e roda a comparação só leitura) e dispará-la depois que o v19r_asset
  terminar, anotando em registro/AUDITORIA_PROJETO.md."
- Dados: Zenodo, DOI 10.5281/zenodo.19339254 (v1.0.1), `EVAonline_validation_v1.0.1_zip.zip`, 196,5 MB, md5
  `ca0dc583304114b3e986decf615738c0`. Dados CC BY 4.0; código deles AGPL-3.0, não copiado nem executado.
- Nome: o rótulo "d39_evaonline" foi dado pelo responsável; **não é o protocolo D39** (grade própria,
  `pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md`, que segue parado). É só uma conferência externa.
- Código: `pesquisa/sab_v2/d39_evaonline.py` (teste sintético: `D39EVA_SINTETICO=1`). Saída: `INVENTARIO.md`,
  `EVAONLINE.md`, `mapeamento.csv`, `colunas.csv`, `nao_atribuidas.csv` e `medidas.csv` nesta pasta.

## Critérios (iguais ao cabeçalho do código)

```
 C1  O ZIP precisa ter o md5 acima; senão a tarefa para (código 1) sem ler nada.
 C2  Extração segura: nenhum caminho fora da pasta (../ ou absoluto), ZIPs internos abertos até 3 níveis, no máximo
     6 GB descompactados; o ZIP fica fora de grandes/ (não sobe no artefato) e é apagado no fim.
 C3  Inventário completo: todo arquivo (caminho, tamanho); de toda tabela, linhas, todas as colunas (também em
     colunas.csv) e 3 primeiras linhas.
 C4  Cidades e coordenadas: tabela (ou JSON) com nome + latitude + longitude e no máximo 60 cidades distintas.
 C5  Colunas reconhecidas só por nome (minúsculas, sem acento; padrões RE_DATA, RE_CIDADE, RE_LAT, RE_LON, RE_ETO, RE_VAR e PALAVRAS do código). Fonte de cada coluna: primeiro
     pelo nome da coluna; se o nome não disser, pelo caminho do arquivo; se apontar duas fontes, a coluna fica de fora
     (listada como "não atribuída"). Tabela longa com coluna de fonte: a fonte sai do valor dessa coluna, pela mesma
     regra. Pelo caminho, vale a parte mais próxima do arquivo (nome do arquivo, depois a pasta dele, e assim por
     diante) que apontar alguma fonte; as pastas comuns a todos os arquivos do ZIP (a raiz) não contam, e "EVAonline"
     só conta no nome do arquivo, nunca numa pasta (o pacote inteiro se chama EVAonline). Série das estações
     que o ZIP traga (inmet, station, estacao, obs, observed) vira "INMET (no ZIP)", fora da comparação (como o Xavier).
     Colunas de diferença, erro, viés, métrica, limite, incerteza, acumulado, ET real, peso ou contagem (RE_EXCLUI) não
     são séries; na umidade, no vento e na radiação, também máxima, mínima, rajada, saldo, topo da atmosfera e céu limpo.
     Toda coluna excluída ou não atribuída vai ao inventário e a nao_atribuidas.csv (séries "corrigidas" não entram).
     "evapotranspiration" sozinho não é evapotranspiração de referência (no Open-Meteo é a real). Cidade: coluna de cidade ou nome da cidade no caminho do arquivo.
 C6  Duas séries candidatas para a mesma fonte e cidade: fica a com mais dias válidos até 2020 (empate: a primeira em
     ordem alfabética de arquivo e coluna); a diferença máxima entre elas no período comum vai ao relatório.
 C7  Unidade da ETo: mm/dia; série com mediana fora de 0,5–12 é excluída e anotada. Radiação solar (entrada): mediana
     10–40 → MJ/m²/dia; 2,5–10 → kWh/m²/dia (× 3,6); 80–500 → W/m² (× 0,0864); outra → excluída. Vento: coluna com
     "10m" no nome → × 0,748 (FAO-56, eq. 47); senão 2 m.
 C8  Estação de cada cidade: a automática do INMET (pesquisa/dados/d24/estacoes.csv) mais próxima, até 30 km
     (haversine); acima disso a cidade fica de fora e é listada com a distância.
 C9  Verdade: ETo FAO-56 diária da estação, do cache do D37 M1 (grandes/d37_m1/estacoes; dia UTC 00–23 da regra do D6,
     a mesma de todo o M1; a precipitação de 12 a 12 UTC não entra aqui), depois do controle de qualidade do M1 (qc).
     SAB: ETo do pixel de 0,1° que contém a estação (cache grandes/d37_m1/sab). Período: 01/01/2000 a 31/12/2020
     (a parte do período do ZIP que tem automática).
 C10 Dia: para cada fonte, o deslocamento −1, 0 ou +1 dia com a maior correlação mediana por cidade com a estação (a
     regra do M1, emenda 2 item 7, d37_m1.melhor_desloc); o deslocamento escolhido vai ao relatório.
 C11 Amostra principal: só os dias em que a estação e TODAS as fontes comparadas (SAB, EVAonline, NASA POWER,
     Open-Meteo e, se houver, Open-Meteo pela API) têm valor. Sensibilidade: cada fonte com todos os seus pares.
     Cidade entra com ≥ 365 dias na amostra principal.
 C12 Medidas: MAE (mm/dia); PBIAS em mm/dia (média da fonte − média da estação) e em % (100 × (Σfonte/Σestação − 1));
     KGE (r, razão das médias e razão dos coeficientes de variação, como no D37); r. Por cidade e no conjunto (todos
     os pares juntos; também a mediana das cidades). Diferença de cada fonte para o SAB (fonte − SAB) em MAE, |PBIAS %|
     e KGE. IC 95% por bootstrap em blocos: bloco = cidade × mês de cada ano (ex.: Balsas, março de 2005), 2.000 sorteios, semente 20261209,
     percentis 2,5 e 97,5.
 C13 Variáveis de entrada (se o ZIP trouxer): temperatura máxima e mínima do ar (°C), umidade relativa do ar (%),
     velocidade do vento a 2 m (m/s), radiação solar (MJ/m²/dia), de cada fonte e do SAB, contra a estação, com as
     mesmas medidas (PBIAS em % só no vento e na radiação) e o mesmo deslocamento do dia da ETo da fonte.
 C14 Nada é decidido aqui: o relatório só mede. Sem Earth Engine, sem gravar nada fora de pesquisa/resultados_d39_evaonline/
     (exceto a pasta temporária e a restauração do cache do M1 em grandes/ no Actions, como as outras tarefas).
 C15 Se o ZIP não permitir a comparação (sem coordenadas, sem ETo reconhecida de nenhuma fonte, ou nenhuma cidade com
     estação), sai o inventário com o motivo e a tarefa termina sem a comparação (código 0; o motivo fica no topo do
     INVENTARIO.md e do EVAONLINE.md).
```
