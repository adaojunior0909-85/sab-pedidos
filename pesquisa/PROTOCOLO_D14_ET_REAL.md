# Protocolo D14: ET real e transpiração (1961 até hoje)

Fixado em 30/11/2026, **antes** de rodar, a pedido do responsável ("abra para todos já que temos que corrigir").
Só leitura; o aprovado entra na V1.8 (2026) e no SAB_V2 (1961+), com censo por estado e o OK do responsável.

## Por quê
ET real e transpiração vêm do ERA5-Land (calibração por fator). Contra o MOD16 (2016–2021) a ET real concorda pouco
(r = 0,47; Norte 0,06); a auditoria geral não achou violação física (ET real ≤ ETo, transpiração ≤ ET real: 0%).

## Verdades de chão (independentes do ERA5-Land)
1. **Balanço hídrico das bacias** (a melhor régua de nível): ET = chuva − vazão, no ano hidrológico (out–set), nas
   bacias do CAMELS-BR (512 de avaliação; 1961–2018, vazão em mm e em m³/s convertida), onde a variação do
   armazenamento no ano é pequena; relato também em médias de 5 anos.
2. **GLEAM** (CAMELS-BR, ET por bacia, 1980–2018) e **MOD16** (2001+), para o ritmo mês a mês (anomalias).
3. **Torres de fluxo** (FLUXNET/LBA) só se acessíveis sem contornar bloqueio; senão ficam de fora e isso é dito.

## Métodos
- **T0, atual.**
- **T1, escala pelo balanço:** fator por região hidrográfica e mês do calendário = ET do balanço ÷ ET do SAB
  (treino 1981–2010), limitado a [0,5; 1,5], depois ET ≤ ETo.
- **T2, modelo treinado** (como no D12: mesmas entradas, mesmos testes V1–V5), alvo = ET do balanço anual e GLEAM mensal.
- **Transpiração:** a fração transpiração ÷ ET real do ERA5-Land é mantida (o ERA5 troca os nomes das bandas: conferido
  no motor) e aplicada à ET corrigida; relato da fração por bioma contra a literatura (ex.: florestas tropicais ~0,6–0,8).

## Regra de decisão
Substitui o T0 se, nas bacias e períodos de teste (bacias novas, região de fora, 2011–2018 e 1961–1979):
1. a mediana do |viés| do ET anual contra o balanço cair pelo menos **5 pontos percentuais**;
2. a correlação das anomalias mensais contra GLEAM e MOD16 não cair mais de 0,02 em nenhuma região;
3. física: ET real ≤ ETo; transpiração ≤ ET real; ET + vazão ≤ chuva + 10% no ano (relato quando passar).
Se mais de um passar, fica o de menor |viés|.
