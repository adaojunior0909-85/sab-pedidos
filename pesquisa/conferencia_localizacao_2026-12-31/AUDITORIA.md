# Auditoria antes do registro nº 568 (01/01/2027)

Feita por um subagente Opus no papel do decisor-sab, só leitura, sobre o validacoes-2 em 4a78237. Resumo do relatório; ficaram de fora códigos do Cemaden e o que ligaria estações a partes da validação.

## A proposta e o veredito
| Item proposto | Veredito | Motivo | O que foi registrado |
|---|---|---|---|
| 1) Paratinga (83238): na grade final, −12,6833 e −43,20 | ❌ | a validação cruzada já roda com o ponto atual; mudar agora refaz leitura, camadas, covariáveis e P7 (nº 480, 485, 525); contradiz o "sem mudar dados nem código" | correção só na rodada nova, com a altitude |
| 2) Santo Amaro (83843): manter, com a dúvida | ✅ | nada muda | igual |
| 3) ANA: manter nesta rodada e revisar na nova | ✅ | mesmo critério do nº 525 | igual |
| 4) Cemaden: coordenada do município do código; rever mudanças > 1 km | ⚠ | só vale na rodada nova; faltava dizer qual vale em cada data | texto completado |
| 5) GHCNh A144: ponto oficial do INMET | ⚠ | o INMET de 2025 ainda trazia o ponto antigo | "ponto atual do INMET" (−5,1411; −60,3806), mesma estação |

## Fatos conferidos
- 83238 (Paratinga) e 83230 (Salvador, Pitangueiras) têm a mesma latitude, longitude e altitude (−12,97; −38,5; 66 m); o ponto fica a 475,8 km do município. Certeza muito alta de que está errado.
- Posto 1243005 da ANA (INMET, 1925–1964): −12,6833 e −43,20, dentro de Paratinga. A 83238 tem dados de 01/01/1961 a 29/06/1964. Paratinga é muito provável, com prova mais fraca que a das correções anteriores (LAT-4 e LON-1).
- Em Paratinga o relevo é de cerca de 425 m: trocar só latitude e longitude, mantendo 66 m, pioraria a estação.
- 83843 (Santo Amaro) tem a mesma latitude e longitude da 83081 (Mirante de Santana, em Santana).
- Números do resumo recontados: conferem. ANA a mais de 10 km do município: 557 = 73 + 75 + 409. Cemaden: 13 com coordenada errada e outra certa; 1 só com ponto fora; 167 mudam mais de 1 km (84 mais de 5 km); 1.353 até 1 km.

## Ressalvas de leitura
- Os 73 "município do inventário errado ou desatualizado" se apoiam só no nome do posto.
- Dos 75 com indício, só 11 têm segunda prova (quadrado do código); os outros, só o nome. Indício não é erro provado.

## Não conferido
Datas do posto 1243005; documento do INMET; quanto a 83238 pesa na grade. Nenhum resultado cifrado da validação cruzada foi aberto.
