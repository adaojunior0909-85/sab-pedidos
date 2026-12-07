# D39: grade própria do SAB a partir das estações (proposta registrada em 07/12/2026)

**Situação:** PROPOSTA REGISTRADA. **Nada roda** até a rodada única de decisões (depois do D37).
- Antes de qualquer disparo, este protocolo é completado com emendas datadas, com o teste sintético antes, e
  aprovado pelo responsável.
- Gravar no Earth Engine só com o "pode gravar".

## 0. Pedido e palavras do responsável (07/12/2026)
- "Eu não quero fazer igual, quero igual para melhor e não depender dos dados dele e que sirva para validação para os
  próximos anos".
- Sobre os pontos onde piorar: "Usar a regra atual de analisar os pontos de forma específica?" → sim (§5).
- Autorização para registrar: "Pode salvar".

**Contexto:**
- Como o BR-DWGD foi feito: `registro/BRDWGD_COMO_FOI_FEITO_2026-12-07.md`.
- SAB × autor, etapa por etapa: `registro/SAB_x_XAVIER_METODOS_2026-12-07.md`.
- Até o D39 decidir, a regra do B13 continua valendo: o que vem de medição e análise com os dados do Brasil
  permanece como dado principal.

## 1. Objetivo
Construir uma grade diária de 0,1° do Brasil (o "SAB-E") **diretamente das estações**, sem usar os dados do autor do
BR-DWGD. A grade precisa:
- ficar **igual ou melhor** que o BR-DWGD em cada região, variável e período;
- **refazer-se todo ano** quando saem os dados das estações, validando e substituindo o ERA5-Land calibrado do ano
  anterior sem esperar a publicação do BR-DWGD;
- guardar uma **rede de estações fora da grade**, para validar os anos seguintes.

**Variáveis:** precipitação, temperatura máxima e mínima do ar, umidade relativa do ar, radiação solar, velocidade do
vento a 2 m e, calculados na grade pela FAO-56, a evapotranspiração de referência e o déficit de pressão de vapor.

## 2. Dados brutos (só leitura; sem contornar sites bloqueados, regra 4)
| Rede | Período | Onde |
|---|---|---|
| INMET convencionais (626 estações) | 1961–2026 | Drive do responsável, "BDMEP conv.zip" |
| INMET automáticas | 2000–2026 | Drive do responsável, ZIPs anuais |
| ANA pluviômetros (já usados no D21: 8.385 postos) e telemétricas | 1961–2026 | APIs públicas da ANA |
| Órgãos estaduais (DAEE/SPÁGUAS-SP, IAT-PR, FUNCEME-CE, AESA-PB, EMPARN-RN etc.) e CEMADEN | conforme o acesso | só onde o acesso for aberto; levantamento antes |

## 3. Etapas (os detalhes e os limites numéricos vão nas emendas, antes de rodar)
1. **Controle de qualidade do histórico inteiro:**
   - faixas físicas;
   - consistência interna (Tmin ≤ Tmax; radiação solar ≤ Ra);
   - QC iterativo com vizinhas (Durre et al. 2010; o mesmo do D38 §3, agora diário e em 1961–2026);
   - precipitação incluída.
2. **Homogeneidade estatística**:
   - testes de quebra (Pettitt, SNHT, como no D10) contra a referência das vizinhas, em todas as variáveis,
     **inclusive a precipitação**;
   - metadados quando houver.
3. **Radiação solar das convencionais:** coeficientes de Angström calibrados por região e mês contra os piranômetros
   das automáticas próximas, no lugar dos genéricos 0,25/0,50.
4. **Vento:** a conversão de 10 m para 2 m é conferida com as estações; os degraus de troca de rede (2003–2008) são
   tratados no passo 2.
5. **Interpolação:**
   - **referência mínima:** IDW e ADW como o autor (5 vizinhas, potência 2), para comparar igual por igual;
   - **concorrentes:**
     - krigagem com covariáveis (altitude, ERA5-Land, satélite onde faltam estações);
     - interpolação da anomalia sobre a normal;
     - ajuste pela altitude por região e estação do ano;
     - na precipitação, ocorrência e quantidade em duas etapas.
6. **Validação:**
   - deixa uma estação de fora, e também blocos de 1°;
   - as mesmas métricas do autor (R, viés, RMSE, MAE, CRE, PC, CSI, CSIL, CSIH; dia chuvoso > 0,5 mm; p95);
   - por região, variável e período;
   - a **rede guardada** (sorteada antes, estratificada por região) nunca entra na grade.
7. **Comparação com o BR-DWGD:** nos mesmos pontos e dias, com IC por reamostragem em blocos e Holm, como no D37 e D38.

## 4. Regra de decisão (a mesma do D38 §1)
| Grade nova × BR-DWGD (por região, variável e período) | O que acontece |
|---|---|
| Melhora com significância (IC inteiro do lado bom e p de Holm < 0,05) | entra |
| Não piora além da margem do D38 (r 0,02; KGE/NSE 0,05; \|viés\| 3 pontos; MAE/RMSE 5%) | entra com aviso |
| Piora (veto) | tratamento individual (§5) |

## 5. Tratamento individual onde piorar (nesta ordem)
1. **Ver a causa:** falta de estações, serra, litoral, anos antigos ou defeito de estação que o QC não pegou.
2. **Buscar mais dados:** órgãos estaduais, CEMADEN e outras redes abertas daquela região.
3. **Trocar o método só ali:** outro interpolador, covariável ou ajuste, escolhido pela validação cruzada e pela literatura.
4. **Testar de novo**, com a mesma regra, fixada antes.
5. **Se ainda piorar:** naquele ponto fica o BR-DWGD, com aviso e o motivo registrado. O ponto fica marcado como
   **pendente**, para voltar quando houver mais dados.

O SAB fica sempre com a melhor opção em cada ponto e reduz a dependência aos poucos, sem nunca piorar o dado.

## 6. Atualização anual (depois de aprovado)
Quando os dados de um ano saem:
1. QC, homogeneidade e grade daquele ano, no GitHub;
2. validação na rede guardada;
3. comparação com o ERA5-Land calibrado gravado;
4. troca pelo SAB-E com a regra do §4.

A troca segue a mesma lógica da emenda 3 (ERA5-Land → BR-DWGD), agora sem depender do autor. A gravação é sempre
com o "pode gravar".

## 7. Riscos conhecidos (escritos antes)
- O autor usou 15.116 pluviômetros (com órgãos estaduais); nós temos cerca de 9 mil. Sem os estaduais, a
  precipitação pode sair pior em SP, PR, CE e outros estados. É o §5 que trata isso.
- O D21 mostrou que juntar postos ajuda pouco no Norte e no Centro-Oeste, onde faltam estações.
- **Processamento:** 65 anos × 8 variáveis, rodado em pedaços na fila do GitHub. O armazenamento entra junto com o B9.
- A comparação nas estações que entram na grade não é independente; a decisão usa a validação cruzada e a rede guardada.
