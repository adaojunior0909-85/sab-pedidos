# Rascunho 6: correção da capa para depois de maio de 2027

Rascunho de 12/12/2026. A coordenação pediu que eu preparasse esta correção depois de ele dizer, em 12/12 às 06h15: "Você consegue fazer de forma automática?". **Nada foi gravado no repositório.** O commit precisa do "pode gravar" dele e do repositório livre (regra 8).

## 1. O problema

- **Arquivo:** `pesquisa/capa_anomalia.py:234`, no `validacoes-2`. A rotina diária `rotina_capa.yml` roda o código desse ramo às 17h37.
- **O que faz hoje:** só busca dias do SAB de `2026-01-01` até `2027-06-01`.
- **O que quebra:**
  - A partir de **18/05/2027**, a previsão da capa (de hoje a hoje + 14 dias, porque o fim do filtro não entra) começa a ser cortada.
  - Quando o ERA5 de 01/06/2027 for gravado (por volta de 06/06/2027), o mapa dos "últimos 30 dias" fica parado em 31/05/2027.

## 2. A correção

- Uma função nova, `janela_atual(hoje)`, devolve de `2026-01-01` até hoje + 20 dias. Não há mais data fixa de fim.
  - A folga de 20 dias cobre a previsão com margem: o motor grava até hoje + 15 em UTC, o que dá no máximo hoje + 16 no horário de Brasília.
  - O começo continua em 2026-01-01, como antes, porque a capa procura o último dia ERA5 entre os dias novos.
- A linha 234 passa a usar essa função. O `hoje` foi só movido uma linha para cima.
- **Nada mais muda:** nem os números, nem as janelas de 30 dias, nem a normal 1961–2025, nem os mapas.
- **Arquivo pronto:** `6a_capa_anomalia_validacoes2.diff`. Conferido: aplica limpo no `validacoes-2` de hoje (`1097302`).

## 3. Teste (regra 5)

O teste sintético do próprio arquivo (`teste()`) ganhou três conferências da janela:

| Hoje | Fim esperado da busca |
|---|---|
| 12/12/2026 | 01/01/2027 |
| 20/05/2027 | 09/06/2027 (a previsão vai até 04/06) |
| 31/12/2028 | 20/01/2029 |

Resultados, rodados numa cópia do repositório com `SAB_TESTE=1` (sem Earth Engine):
- **Arquivo corrigido:** passa.
- **Arquivo original:** passa (as conferências antigas continuam iguais).
- **Cópia com um erro de propósito** (folga de 10 dias no lugar de 20): falha. Isso mostra que o teste pega o erro.

Não rodei a capa contra o Earth Engine, porque daqui não há credencial. A primeira rodada diária depois do commit é a conferência real: a página deve mostrar os mesmos dias de antes.

## 4. O que ficou de fora, de propósito

- **O aviso da página** (`:262`): "Os dias de 2026 vêm do ERA5-Land calibrado e ainda não têm as correções V1.8". Só os dias ERA5 até o congelamento de 23/11 podem estar na V1.8 ou V1.9; os dias depois de 23/11 continuam V1.7 (motor, linha 11). Como a janela dos últimos 30 dias é quase toda desses dias, o aviso continua certo hoje. Em 2027 ele envelhece (escolha 2c: 2027 fica na V1.7b, com aviso). Mudar o texto é decisão de apresentação, com "pode" próprio.
- **29 de fevereiro:** a comparação com anos de El Niño (`:297`) usa `date(y, mês, dia)` no início e no fim da janela. Em 2028, qualquer janela que comece ou termine em 29/02 derruba a rodada inteira da capa, porque a maioria dos anos de 1961 a 2025 não tem 29/02. Fica para uma correção própria antes de fevereiro de 2028. Não mexi.

## 5. Texto pronto

```
Pode gravar a correção da capa para depois de maio de 2027 (capa_anomalia.py no validacoes-2)
```
