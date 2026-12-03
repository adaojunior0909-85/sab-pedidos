# Escoamento acima da precipitação: defasagem entre meses ou R2 inflando? (03/12/2026, ~4h20 de Brasília)

Pergunta do responsável (03/12, 4h17): "esse aumento não é decorrente dos degraus entre meses? Se chove no último dia de
um mês, pela física essa água subsuperficial irá afetar o mês seguinte". Conferência **só de leitura**, sem Earth Engine
(a E5 estava rodando). Script: `pesquisa/conferencias/escoamento_acima_precipitacao.py`.

**Dados:** tabela mensal das bacias do D12 (`d12_tabela.montar()`), 1961–2025. H0 = escoamento do SAB hoje (superficial +
subsuperficial do ERA5-Land); H1 = E3 + R2, o mesmo modelo da etapa E4 da cascata. Vazão observada da ANA (CAMELS-BR +
2019–2025). Dois recortes: o mesmo do `HISTORICO.md` (512 bacias de avaliação com vazão, 320.459 bacia-meses) e todas as
897 bacias (699.660 bacia-meses).

**Fora desta conferência (sem dado salvo):**
- 2026 da cascata: a tabela bacia-mês com a precipitação (`grandes/cascata/v2/E4/<versão>/bacias.csv`) fica no artefato
  do GitHub. O repositório só guarda o total por bacia, sem a precipitação, e esta conferência não usou o Earth Engine.
- Previsão (dias GFS): o escoamento da previsão não é medido em nenhum teste e não há série salva.

## Decisão

A hipótese do responsável se confirma. O escoamento acima da precipitação é **defasagem entre meses**: água guardada que
sai na estiagem. **Não é água criada.** Com 6 meses ou mais somados, o E3 + R2 praticamente nunca passa da precipitação
(0,01% no ano hidrológico), menos que o SAB de hoje (0,18%). O R2 aumenta os meses isolados acima da precipitação porque
aumenta o escoamento de base da estiagem, e a vazão observada faz isso com ainda mais frequência.

## Números (recorte do HISTORICO.md; entre parênteses, todas as bacias)

| Janela | SAB hoje (H0) | E3 + R2 (H1) |
|---|---|---|
| 1 mês | 4,55% (4,15%) | 7,78% (7,22%) |
| 2 meses | 2,47% (2,24%) | 4,14% (3,89%) |
| 3 meses | 1,50% (1,38%) | 2,38% (2,28%) |
| 6 meses | 0,37% (0,41%) | 0,20% (0,24%) |
| 12 meses (móvel) | 0,16% (0,21%) | 0,01% (0,04%) |
| Ano hidrológico (out–set) | 0,18% (0,22%) | 0,01% (0,04%) |
| Série inteira de cada bacia | 0 bacias | 0 bacias |

- **Onde aparece:** 76,6% dos meses de H1 acima da precipitação caem em junho–agosto. Nesses meses a precipitação
  mediana é 1,1 mm, contra 103,3 mm em todos os meses. A do mês anterior é 21,1 mm. É a recessão da estiagem.
- **Superficial × subsuperficial:**
  - A trava do E3 funciona: o superficial nunca passa da precipitação (H1 0,00%; H0 0,79%).
  - O que passa é o subsuperficial: 6,98% em H1 e 3,25% em H0.
  - Sem o R2 (E3 com o subsuperficial original), o valor seria 3,55%. Ou seja, o R2 explica a subida de 3,55% para 7,78%.
- **Comparação com a vazão observada:**
  - A vazão da ANA passa da precipitação do SAB no mesmo mês em **16,65%** dos bacia-meses e em **45,1%** dos meses de
    junho–agosto. Nesses meses de estiagem, H1 fica em 23,8% e H0 em 12,6%.
  - No ano hidrológico, a vazão observada passa da precipitação em só 0,17% dos bacia-anos.
  - O escoamento anual mediano dividido pela precipitação é 0,346 na vazão observada, 0,285 no E3 + R2 e 0,210 no SAB
    de hoje. O R2 aproxima o SAB da vazão real.
- **Conclusão para o dicionário:** o teste "escoamento do mês acima da precipitação do mês" não mede um erro físico do
  subsuperficial. O certo é usar o balanço em 6 a 12 meses ou no ano hidrológico. No mês, só o superficial deve ficar
  abaixo da precipitação, e isso o E3 garante.
