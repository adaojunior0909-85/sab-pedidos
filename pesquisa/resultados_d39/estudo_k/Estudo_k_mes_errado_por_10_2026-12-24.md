# Letra k): mês todo errado por ×10 que o teste diário deixa incompleto

Estudo de 24/12/2026, só com dados inventados. Nada foi gravado no código.

## O problema

O teste diário tira alguns dias do mês errado. O mês fica incompleto e sai do teste mensal. Os outros dias errados ficam.

## O teste

- 24 redes inventadas por clima, 8 estações cada, 8 anos de precipitação diária, já com as escolhas a) e b).
- Em cada rede, 4 meses de uma estação com todos os dias multiplicados por 10, e 4 meses de outra estação com um só dia digitado errado.
- Foi rodado o controle de qualidade inteiro, sem a homogeneidade.

## As opções

- **K0, manter.**
- **K1 (recomendada), comparar os dias que sobraram.** O mês que estava completo e perdeu dias no teste diário é comparado com as vizinhas nos mesmos dias que sobraram, com a regra mensal de hoje (ln 2 e a B1). Se passar, saem os dias que sobraram. Nenhum número novo.
- **K2, fazer o teste mensal também antes do diário.** Pega o mês errado, mas um único dia digitado errado derruba o mês inteiro.
- **K3, tirar o mês que perdeu 3 dias ou mais no teste diário.** Um número novo, e deixa passar a maioria.

## Resultado

Dias errados (×10) que ficam na série, em 94 a 96 meses errados por clima, e o que sobra a mais por mês:

| Média do mês | Hoje (K0) | K1 | K2 | K3 |
|---|---|---|---|---|
| 250 mm | 1.240 de 1.703 (933 mm) | 0 (0 mm) | 0 (0 mm) | 714 (526 mm) |
| 120 mm | 448 de 1.111 (308 mm) | 0 (0 mm) | 0 (0 mm) | 425 (288 mm) |
| 60 mm | 153 de 689 (84 mm) | 14 (2 mm) | 9 (1 mm) | 153 (84 mm) |
| 20 mm | 96 de 307 (20 mm) | 96 (20 mm) | 92 (18 mm) | 96 (20 mm) |

Dias bons perdidos nos 96 meses com um só dia digitado errado (2.880 dias bons):

| Média do mês | Hoje (K0) | K1 | K2 | K3 |
|---|---|---|---|---|
| 250 mm | 90 | 150 | 2.640 | 90 |
| 120 mm | 390 | 540 | 2.880 | 390 |
| 60 mm | 390 | 780 | 2.880 | 390 |
| 20 mm | 480 | 540 | 2.880 | 480 |

Nas estações e nos meses sem erro, a K1 não tirou nenhum dia a mais: 4.017, 26.483, 55.723 e 23.289 de 555.168 dias, iguais aos de hoje.

## O que a K1 custa

- Mais alguns dias bons perdidos quando o mês teve um só dia errado: de 90 a 780 dias em 2.880, contra 90 a 480 hoje.
- O mês seco (20 mm) não melhora: ali quem manda é a B1.

## Limites

- Precipitação inventada, com correlação que cai com a distância. O tamanho real só sai com dado real.
- Não procurei literatura para esta regra. Ela usa os números que já existem.
- Nessas redes, nenhum mês sem erro perdeu dia no teste diário (conferido pelo revisor em 15 delas), e por isso a K1 não foi posta à prova neles; o risco aparece só na segunda tabela.
- O dia digitado errado vale sempre 350 mm ou mais. A perda da K2 é, por isso, a do pior caso, e falta o erro pequeno.
- A perda da K1 vem em meses inteiros: no clima de 60 mm, 13 meses a mais em 96.
- Os 30 mm e os 100 mm da B1 passam a valer sobre uma soma de parte do mês.
- A conta não volta ao teste diário das vizinhas depois de tirar os dias.

## Textos prontos

**K1 (RECOMENDADO)**
```
SAB, letra k) do controle de qualidade do D39, prazo 31/12/2026. Decido e pode gravar a opção K1: o mês de precipitação que estava completo antes do teste diário contra as vizinhas (4c-1) e perdeu dias nele é comparado com as vizinhas da CV-1 com o mês completo, só nos dias que sobraram, pela mesma regra do teste mensal (ln 2, a B1 e o mínimo de 3 vizinhas, com a mediana das somas desses dias). Se passar do limite, os dias que sobraram também são reprovados, com o código "vizinhas". A conta é feita uma vez, depois do teste mensal (muda a AM-1; nenhum número novo). Se a soma dos dias que sobraram ou a mediana das vizinhas for 0 mm, o mês fica fora desta conta. Os dias comparados contam como julgados (VV-1). O mês que já estava incompleto no arquivo, ou que perdeu dias antes do teste diário, continua fora.
Um commit no validacoes-2, depois do nº 398 e até 31/12/2026: teste com dados inventados antes; nota datada no fim do PROTOCOLO_D39, sem apagar nada, com os limites do estudo; código no qc_d39.py; testes afetados adaptados, com o SHA-256 novo do teste_qc_d39.py; revisão do decisor-sab; registro no SAB_V2_DECISOES, no diário e no CONTINUAR_AQUI; conferência no GitHub, com os testes de lá. Com ❌, corrigir até duas vezes; se continuar, não gravar a K1 e me avisar. Depois, com a K1 gravada ou não, segue o hash da QV-4 (item 2 do código único), até 31/12/2026. Exceção, só para isto, à proibição de mudar os módulos da QV-4. Sem dado real, sem fila, sem Earth Engine, nada na main, sem apagar, sem gastar. Não é o meu "pode gravar" do V2.
```

**K0, não recomendado**
```
SAB, letra k) do controle de qualidade do D39: decido a opção K0, manter como está. Pode registrar, só texto, num commit no validacoes-2 (SAB_V2_DECISOES, diário e CONTINUAR_AQUI), com o limite declarado: o mês errado por ×10 que o teste diário deixa incompleto pode ficar na série. Depois, segue o hash da QV-4 (item 2 do código único). Não é o meu "pode gravar" do V2.
```

**K2, não recomendado**
```
SAB, letra k) do controle de qualidade do D39, prazo 31/12/2026. Decido e pode gravar a opção K2: o teste mensal da precipitação contra as vizinhas (AM-1 com a B1) roda também antes do teste diário (4c-1). Um commit no validacoes-2, depois do nº 398, com teste com dados inventados antes, nota datada no fim do PROTOCOLO_D39, código no qc_d39.py, testes afetados adaptados, revisão do decisor-sab, registro e conferência no GitHub. Com ❌, não gravar e me avisar. Depois, com a K2 gravada ou não, segue o hash da QV-4, até 31/12/2026. Exceção, só para isto, à proibição de mudar os módulos da QV-4. Sem dado real, sem fila, sem Earth Engine, nada na main, sem apagar. Não é o meu "pode gravar" do V2.
```

**K3, não recomendado**
```
SAB, letra k) do controle de qualidade do D39, prazo 31/12/2026. Decido e pode gravar a opção K3: o mês de precipitação que estava completo antes do teste diário (4c-1) e perdeu 3 dias ou mais, contados depois do teste mensal, tem os outros dias reprovados, com o código "vizinhas". Um commit no validacoes-2, depois do nº 398, com teste com dados inventados antes, nota datada no fim do PROTOCOLO_D39, código no qc_d39.py e no regras_producao_d39.py, testes afetados adaptados, revisão do decisor-sab, registro e conferência no GitHub. Com ❌, não gravar e me avisar. Depois, com a K3 gravada ou não, segue o hash da QV-4, até 31/12/2026. Exceção, só para isto, à proibição de mudar os módulos da QV-4. Sem dado real, sem fila, sem Earth Engine, nada na main, sem apagar. Não é o meu "pode gravar" do V2.
```

## Conferência das fontes (revisor)

- ✅ Tabelas do estudo × resultados brutos (96 redes)
- ✅ 4.017, 26.483, 55.723 e 23.289 de 555.168: hoje = K1, rede por rede
- ✅ AM-1: PROTOCOLO_D39 l.511; CV-1: l.494; 4c-1: l.500; B1: l.1627
- ✅ Faixas (300 mm vai para verificação; 1.828,8 mm reprova): PROTOCOLO_D39 l.452-456
- ✅ QV-4: PROTOCOLO_D44 l.72 (qc_d39.py na lista; prazo 31/12/2026)
- ✅ Ordem e 30/12: código único, item 2 e "Condições"; CONTINUAR_AQUI l.69 e l.73
- ✅ Código da K1: rascunho qc_k1.py l.804-809 e l.1013-1034
- ✅ Dia digitado de 350 mm ou mais: sim.py
