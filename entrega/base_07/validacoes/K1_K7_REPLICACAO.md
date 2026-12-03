# K1 a K7: reconstrução para replicação (03/12/2026)

> **Isto não é o código original.** As auditorias K1 a K7 rodaram em 20/10/2026: `auditoria_K_decisoes.py` às 14:57
> e `auditoria_K1d_corrigida.py` às 15:05. O código delas se perdeu. Não está no repositório, no Drive, no Gmail,
> na lixeira nem no disco do responsável (`registro/INVENTARIO_FORA_DO_REPOSITORIO.md`). Só sobraram a descrição e
> os números, em texto. Este arquivo e o `K1_K7_reconstrucao.py` reescrevem cada K a partir desse texto. Assim, quem
> pedir a replicação pode rodar de novo e comparar.

- Script: `validacoes/K1_K7_reconstrucao.py` (um arquivo, dez partes, trava de somente leitura igual à da K26).
- Teste sintético, sem Earth Engine: `testes/teste_K1_K7_reconstrucao.py`, com 38 conferências. Entre elas estão o
  IC de 16% a 39% da K1a, as horas 02h42 e 09h18 da K4 e a conta errada da K1d original.
- Saída: `K1_K7_esperado_x_obtido.csv`, com uma linha por número do roteiro e a coluna `bate` (sim, NÃO ou não
  medido). As tolerâncias foram fixadas em 03/12/2026, antes de rodar.
- Fila do GitHub, só por disparo e só depois do "pode" do responsável: `k1k7_grade`, `k1k7_k4`, `k1k7_k2k5`,
  `k1k7_k3` e `k1k7_k7`.

## De onde vem cada descrição

| Sigla | Fonte |
|---|---|
| R-A3 | `00_ROTEIRO_FINAL.md`, Parte A, A.3 (tabela das auditorias K e K1d) |
| R-N2, R-N5, R-N6, R-N10 | `00_ROTEIRO_FINAL.md`, A.2, notas 2, 5, 6 e 10 |
| CH41 | `CHANGELOG_V41.md` (K1a: 17 de 65 datas, IC de 16% a 39%) |
| 01a / SPEC | `01a_mascara_qualidade_SIMULACAO.py` e `SPEC_V4.md` (K1d: 48 pixels C com o centro no Brasil em 2001-07-01; cerca de 1.060 com o centro fora) |
| 05a | cabeçalho do `05a_motor_sab_v1_5_SIMULACAO.py` (K7: máximo nacional de +2,6 a +3,5 °C) |
| A3 | `registro/drive_colab_2026-12-03/auditoria_A3_*.ipynb` (K1a: A + B = 70.568 constante; até cerca de 8 coincidências) |

As peças de método que existem em código vieram dos arquivos que estão no repositório:

- composição do GFS e do BR-DWGD: K9A;
- os 300 pontos com semente 23: K8 e K9A;
- as classes A/B/C/D: receita da J1, no 01a;
- matriz GFS V1 e correção aditiva da V1.3: `originais_somente_registro/O3` e `O1`;
- fator de precipitação da V1.5: 05a;
- normais 1991–2020: asset `Baselines/Normais_Operacional_1991_2020`, do 07a e do O5.

## Cada K: o que se sabe, o que foi suposto, e se dá para reproduzir

| K | O que mediu (fonte) | O que a reconstrução supõe (`[SUPOSIÇÃO]` no código) | Fidelidade esperada |
|---|---|---|---|
| **K1d** | Pixels A/B/C com o centro no Brasil em 2001-07-01 (A 70.524, B 241, C 48). Efeito de tirar B e C das normais 1991–2020 por estado e mês, com média ponderada pela área. A original errou a conta (R-N5, R-A3, 01a) | "% da média anual" da precipitação, da evapotranspiração real e da precipitação máxima de 1 dia lido como a diferença do valor anual do estado. A conta errada (soma ponderada dividida pela contagem simples) também é refeita, para conferir os 239% e os 9,2% | **Alta** nas contagens e na área. Média nos percentuais |
| **K1a** | Classes em 65 datas de julho de 1961 a 2025. Estrutura constante. Em 17 de 65 datas, até 7,5 pixels B ficam iguais ao BR-DWGD (R-N5, CH41) | Dia 1º de julho de cada ano. B de referência = 2001-01-15 | **Alta** se as datas forem 1º de julho |
| **K1c** | Pixels B: precipitação do SAB menos a do BR-DWGD, de −24 a +21 mm (p5 a p95). Pixels C: ETo de até 14,6 mm (R-N5) | As datas **não estão descritas em lugar nenhum**. Usa as 65 datas da K1a mais os 5 dias do 01a, e os percentis de todos os pixel-dias juntos | **Baixa.** O número pode não bater. A conclusão (B não tem relação com o BR-DWGD; C sobre a água aberta) deve se repetir |
| **K6** | Escoamento anual maior que a precipitação: 1,16% dos pixels em 1981 e de 0,05% a 0,3% nos outros anos; ERA5-Land 0%. Escoamento/precipitação de 26% a 32% no SAB e de 33% a 43% no ERA5 (R-N2). Valor gravado, sem a correção de leitura | "Escoamento" lido como superficial + subsuperficial. As outras duas leituras também são medidas e ficam no CSV | **Alta** |
| **K4** | Rodadas 00Z dos últimos 12 dias: 100% completas, atraso mediano de 5,7 h (02h42) e máximo de 12,3 h (09h18) (R-A3) | Rodadas de 08 a 19/10/2026 (e de 09 a 20/10, à parte). O atraso é a hora de ingestão da última imagem (`system:version`) menos a hora da rodada | **Depende do acervo.** Bate se o Earth Engine não reingeriu essas imagens |
| **K2** | Erro do GFS por versão, prazo 1, Brasil, controlando o mês, com erro-padrão HAC. χ²(2) = 169,8, p = 1,4 × 10⁻³⁷. Versões antigas: precipitação de 25% a 30% maior, UR +2,9 pontos, radiação +1,1 MJ, temperatura mínima +0,39 °C (R-A3) | Versões v14, v15 e v16 (χ² com 2 graus de liberdade); o v13 é medido à parte. Média diária nos 300 pontos da K8. Defasagem de Newey–West. "% maior" = coeficiente / média do v16 | **Média.** A conclusão deve se repetir; o χ² depende da amostra |
| **K5** | Regras de correção da precipitação na seca contra o BR-DWGD: 79.376 pares, bootstrap por dia. Volume 0,64 → 0,78; ETS +0,019 (IC +0,013 a +0,025); erro absoluto +0,06 mm (R-A3) | Seca = junho a setembro; prazo 1; GFS v16; médias da matriz V1. O "antes" (0,64) é o GFS sem correção | **Média.** O número de pares (79.376) não sai de nenhuma escolha óbvia |
| **K3a** | Erro por prazo dentro de cada faixa, Friedman com 95 dias pareados. Faixa 2 a 5: precipitação χ²(3) = 60,8 e radiação χ²(3) = 41,7. L1 ≠ L2 (Wilcoxon p < 10⁻⁷). A média da faixa erra menos que 1 dia representativo (R-A3) | 95 dias igualmente espaçados no GFS v16. Média nos 300 pontos. "Média da faixa × 1 dia" medido com correção da média treinada nos dias pares e testada nos ímpares | **Média** |
| **K3b** | Precipitação do GFS de 12 a 12 UTC contra 00 a 24 UTC, na mesma rodada. Spearman 0,711 contra 0,675; ETS (≥ 1 mm) 0,415 contra 0,370; 93.896 pares, bootstrap por dia (R-N10) | Prazo 2 (o prazo 1 não tem as 12 h da véspera na mesma rodada); todos os dias de 2025; 300 pontos | **Média** |
| **K7** | Temperatura máxima do GFS corrigida pela matriz V1 contra o BR-DWGD, set–nov/2025, prazos 8 e 13. Viés médio zero (p = 0,92 e 0,80); máximo nacional +2,9 e +2,6 °C (t, gl = 30, p < 10⁻⁹); área acima de 40 °C 6 vezes a observada (R-N6) | 31 dias = 1 a cada 3 de 01/09 a 30/11/2025 (passo da K8; dá exatamente gl = 30). Correção aditiva e amplitude mínima de 1 °C da V1.3 | **Média a alta** |

## Como ler o resultado

- Se a coluna `bate` diz **sim**, o número do roteiro foi reproduzido dentro da tolerância fixada antes.
- Se diz **NÃO**, a reconstrução mediu outra coisa ou com outra amostra. Isso **não** prova que a K original errou.
  Nesse caso, a pergunta é se a **conclusão** se mantém: por exemplo, se a K2 ainda separa as versões e se a K7 ainda
  mostra o máximo nacional acima do observado.
- Onde um número não bater, nada é ajustado depois de ver o resultado para fazê-lo bater. Se for preciso mudar uma
  escolha, isso vira uma emenda datada neste arquivo e uma nova versão do script, como manda a regra 5.

## Situação

- 03/12/2026: escrito e testado sem Earth Engine. **Ainda não rodado** no Earth Engine; espera o "pode" do responsável.
