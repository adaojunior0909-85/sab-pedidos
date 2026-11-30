# Protocolo D19: o RONI estimado nos meses sem número do CPC

Fixado em 30/11/2026, **antes** de rodar. Muda colunas de todos os arquivos (Fase_ENSO, RONI_Trimestre_C), então o
aprovado exige versão nova do painel e do `sab_pedido.py` e K16.

## Por quê
Nos meses que o CPC ainda não publicou, o SAB estima o RONI pelo OISST com persistência. Nos testes TESTE-0014 e
TESTE-0015 a estimativa deu 2,5; no trimestre ASO o OISST deu 2,3 contra 2,0 do CPC: a estimativa fica alta.

## Teste retrospectivo (1982–2025)
Para cada trimestre, finge-se que o CPC ainda não publicou os 2 últimos e estima-se com cada método; compara-se com o
valor oficial publicado depois.
- **O0:** atual (OISST com persistência). **O1:** O0 − média de (OISST − CPC) nos 3 últimos trimestres publicados.
  **O2:** idem com 6. **O3:** idem com 12.

## Regra de decisão
Substitui o O0 o método com menor erro médio absoluto, se reduzir o erro em pelo menos **20%** e a fase (El Niño,
neutro, La Niña e a intensidade) não acertar menos que o O0. Relato por fase e por década.
