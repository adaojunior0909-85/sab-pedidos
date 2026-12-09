# Passagem de 09/12/2026, ~09h30 (Brasília): auditoria do D38 e emenda 1

Conversa `session_01SALJFfYZ1BEs7xgxxdGtoj`. Continua a `_MANHA` (configuração de modelos). Estado da V1.9, do D37 e da fila:
`PASSAGEM_2026-12-09.md`.

## O que foi feito
- Auditoria do D38 pelo `decisor-sab` (Opus), só leitura. 602 das 605 linhas batem com a regra do §1 (3 = arredondamento).
- Emenda 1 gravada no fim de `pesquisa/PROTOCOLO_D38_TRATAMENTOS.md`.

## Principais achados (valor e diferença)
- Escoamento total: |viés| 36–44% → 13–26% (−10 a −27 pontos), melhora. Evapotranspiração real × balanço: 8,1–11,2% → 4,1–5,5%
  (−4 a −6 pontos), melhora.
- Evapotranspiração real × GLEAM (T4, 1981–2000): KGE 0,451 → −0,549 (−1,00), **veto no Brasil**; T2/T3 saem "executar" pelo código.
- Umidade do solo 0–5 cm: U2 0,070 → 0,058 m³/m³ (−17%), melhora; U1 0,063 → 0,054 m³/m³ (−13%), não inferior. O quadro novo
  inverte as classes e traz vetos (úmido, subúmido úmido, Sul).
- Precipitação, Sul, automáticas: |viés| 7,6% → 15,3% (+7,7 pontos); ANA 15,2% → 13,6%: as redes discordam.
- Inconsistências: horário do protocolo (03h24, não 03h40); números do P1 no registro; 122 vetos do D37 ignorados por falta de margem
  no D38; margens de umidade do solo diferentes (0,01 × 0,005 m³/m³); regras 6/6b (unidades, "chuva", "ETo").

## Decisões do responsável
| Quando | Palavras | O que virou |
|---|---|---|
| 09/12 ~09h | "faça a auditoria do D38" | auditoria |
| 09/12 ~09h30 | "sim" (a gravar a passagem e a emenda ao D38) | emenda 1 + esta passagem |
`SAB_V2_DECISOES.md` não mudou: a emenda é de método, sem decisão científica.

## O que está rodando
- Nada nesta conversa. Fila: `registro/PAINEL_FILA.md`.

## O que falta
- **Responsável fixar a margem única da umidade do solo** (emenda 1, item 2) antes do `d38_quadro_final`.
- Corrigir no registro os números do P1 e o veto do Norte; reavaliar o B1 com o quadro novo (precisa de "pode").
- Implementar a emenda no código `pesquisa/sab_v2/d38.py` e rodar teste sintético (precisa de "pode").
- D37: `d37_u_hist` falhou (07/12), falta `m7reg`; M1, S e D1 não têm `*_quadro.csv`.

## Erros a evitar
- O D38 decidia T2/T3 e T4 por testes separados: leia sempre variável × período.
- Não juntar quadros de fontes diferentes de umidade do solo.
- O gancho só vale em sessão nova; em sessão antiga chame o `decisor-sab` à mão.
