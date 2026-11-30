# Andamento das auditorias e correções do SAB

Atualizado em **30/11/2026, 15h (Brasília)**. Atualizado a cada conferência automática (a próxima é às 17h41).
Detalhes técnicos: `registro/CONTINUAR_AQUI.md`. Rodadas no GitHub: aba **Actions** → "Rotina - Conferência final (fila)".

## ✅ Concluídos

| Protocolo | O que testou | Resultado |
|---|---|---|
| D8 | Previsão GFS contra o dia ERA5 que a substitui | Roda todo dia na rotina da previsão (relato cresce com os dias) |
| D9 / D9-B | Escoamento superficial nunca acima da chuva | **Entra o E3** (escoamento = chuva × k do mês) |
| D11 | Escoamento subsuperficial | **Entra o R2** (fator limitado), com escada contínua no semiárido |
| D13, etapa A | Umidade do solo entregue hoje | **Precisa corrigir**: a previsão GFS trava no teto em ~50% dos dias; o histórico e 2026 também falham nas condições físicas |
| D15 | Temperatura do solo e da folha | **Nível de 2026 fica** (o GLDAS diz −0,8 °C e o satélite MODIS diz +1,6 °C: as referências discordam). **Previsão desses dias**: a regressão erra metade da persistência → segue para o teste com a previsão GFS real |
| D16 | Vento "previsível demais" na previsão estendida | Fica no piloto, **com aviso** (PR #17 juntado) |
| D19 | RONI estimado nos meses sem número do NOAA | **Fica o atual** |
| D20 | O mesmo "dia" (12h–12h UTC) para todas as variáveis | **Fica como hoje** (a mudança não melhora o bastante) |

## ⏳ Rodando no GitHub

| Protocolo | O que está fazendo | Depois |
|---|---|---|
| D12 | Extraindo as variáveis por bacia, 1961–2025 (897 bacias) | Treino do escoamento com a vazão dos rios; D14 (ET real) e D22 (balanço) |
| D13 | Umidade do solo de todos os dias de 2015–2023 (2.000 pixels) | Etapa B: escolhe o método de correção da umidade |
| D17 | Baixando as séries diárias de 16.652 pluviômetros da ANA (1961–2026) | Extremos de chuva (D17) e chuva juntada aos pluviômetros (D21) |

## ⌛ Esperando

| Item | Esperando o quê |
|---|---|
| D15, fase 2 | ≥ 30 dias de fotografias da previsão GFS |
| D18 (umidade do ar na previsão) | Dados do INMET de dezembro (você baixa em janeiro) |
| Pacote V1.8 e SAB_V2 | Todas as decisões acima e o seu "pode gravar" |

## 📌 Com você (quando estiver num computador)

| O quê | Como |
|---|---|
| Painel 2026.12.3 (gráficos) | Copiar de [este link](https://raw.githubusercontent.com/adaojunior0909-85/sab-pedidos/validacoes-2/entrega/base_07/06_painel_sab_2026_12_3_PRONTO.js) (Ctrl+A, Ctrl+C), colar no Code Editor, Save, Apps → lápis → Update |
| Página de pedido (logos) | Colar o Formulario.html no Apps Script, Nova versão |
| Contador de acessos | Colar o Codigo.gs 2026.12.02 no Apps Script, Nova versão |
