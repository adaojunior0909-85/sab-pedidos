# D26: degraus nas divisas entre regiões criados pelas correções por região (V1.8)

Fixado em 01/12/2026, a pedido e com a autorização do responsável, **antes de calcular qualquer número**.

## Por quê
A V1.8 corrige por região do IBGE:
- precipitação × razão C3 (mês × região; Norte e Sudeste = 1);
- radiação solar × 0,941 só no Norte;
- velocidade do vento a 2 m × 0,825 só no Nordeste.

Dois pixels vizinhos, um de cada lado da divisa, recebem fatores diferentes. Isso cria um degrau por construção: em
julho, por exemplo, Centro-Oeste 1,50 × Sudeste 1,00 dá um salto de 50%. O D10 olha degraus no tempo; este protocolo
olha degraus no espaço.

## Dados e contas (só leitura)
- Médias mensais de 2026 (janeiro a novembro, dias ERA5, sem a previsão) do SAB na grade de 0,1°: precipitação,
  radiação solar e velocidade do vento a 2 m. "Antes" = o gravado hoje; "depois" = antes × fator da V1.8 (tabelas do PR
  #4 do sab-motor, copiadas no script).
- Diferença entre vizinhos = |ln(valor do pixel) − ln(valor do vizinho)| (leste e sul), em pares dentro da mesma
  região (variação natural) e em pares que cruzam a divisa.
- **Transição suave (candidata):** o fator de cada pixel vira a média dos fatores num raio de 1° (disco), só sobre
  terra. Longe da divisa (> 1°), o fator não muda.

## Regras (fixadas aqui)
1. **Degrau artificial** numa variável e mês: a mediana da diferença nos pares que cruzam a divisa, **depois** da
   correção, passa do p90 da diferença natural (pares dentro das regiões, antes da correção), **e** a correção aumentou
   essa mediana em ≥ 25% sobre o "antes".
2. **A transição suave é adotada (na V1.8 e no SAB_V2)** se, em todas as variáveis e meses com degrau:
   - (a) tirar o degrau pela regra 1;
   - (b) a média do fator em cada região mudar no máximo 1% (para não desfazer a calibração contra as estações do D6).
3. Se a transição não passar, o relato diz onde fica o degrau e de que tamanho, para decidir com o responsável.

## Saída
`pesquisa/resultados_d26/BORDAS.md` (tabela por variável, mês e divisa), escrita sozinha pela fila (`so=d26_bordas`).
