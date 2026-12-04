# Plano da gravação da V1.8 no SAB_V1 e do que vem depois (03/12/2026, ~20h; só plano, nada gravado)

Nada aqui roda sem o **"pode gravar"** explícito do responsável. Escrito a pedido dele ("adianta tudo isso, deixa tudo
automatizado no github", 03/12 19h50) e da pergunta "para regravar não precisa deletar os dados? irá fazer isso?".

## 1. Regravar apaga dados?
- O histórico 1961–2025 do SAB_V1 **não é tocado**.
- Os dias de 2026 (hoje 328 imagens provisórias V1.7, mais a previsão) são **substituídos**: no Earth Engine isso é
  sobrescrever cada imagem (apagar e escrever no mesmo id). Por isso, **antes**, cópia de segurança de todas as imagens
  de 2026 numa coleção nova (ex.: `projects/clima-492922/assets/SAB_BACKUP_2026_V17`, `ee.data.copyAsset`), conferida
  imagem a imagem (contagem e propriedades). Só depois a substituição.
- Para voltar atrás: copiar de volta da cópia de segurança.
- O motor diário (repositório sab-motor) continua gravando os dias novos com a V1.7 até ser atualizado para a V1.8;
  a atualização do motor faz parte do mesmo "pode gravar".
- O SAB_V2 vai para um asset novo; nada do SAB_V1 é apagado por ele.

## Decisão de 04/12 (~00h56): aviso do Sul
A V1.8 entra com **aviso para a precipitação do Sul**: contra os pluviômetros independentes da ANA, o viés mensal passa de −3,8% para +5,7% (|viés| mediano por estação 17,1% → 15,5%; KGE 0,50 igual). O aviso vai no dicionário (`Precipitacao_mm`) e na página. Resposta do responsável: "pode seguir".

## 2. Passo a passo da gravação (a escrever e testar antes do "pode gravar")
1. Script `gravar_v18.py` (ainda não existe): modo ensaio (só lista o que faria), cópia de segurança, conferência da
   cópia, substituição dia a dia a partir do `SAB_SIM/V18S` (propriedade `Versao_Algoritmo` = V1.8), conferência final.
2. Motor sab-motor na V1.8 (PR próprio no sab-motor).
3. PR #30 (precipitação no lugar de chuva: `sab_pedido.py` 2026.12.04 e painel 2026.12.4) juntado junto, e o painel
   `_PRONTO` colado no Code Editor.

## 3. Depois da gravação (já encadeado em 04/12: quando a tarefa `gravar_v18` ficar ok, a fila dispara `conferencia_v18_gravada,k16`)
- Conferência contra ANA e INMET da versão gravada (as mesmas métricas do `METRICAS_COMPLETAS.md`, agora no SAB_V1).
- K16 no GitHub (`so=k16`) com o painel 2026.12.4 e o e-mail 2026.12.04.
- Página de pedido: trocar o grupo "2026" do quadro de validação pelos números da versão gravada.

## 4. Testes do SAB_V2 (decisões 5, 6, 7, 8 e 9; cada um com "pode" próprio, só no SAB_SIM ou em asset de teste)
Os scripts que rodam no período inteiro ainda não existem; os estudos de origem estão na fila como "ok":
- M2, escoamento treinado (D12; `d12_treino`, `d12_opcoes`).
- F2, fusão com pluviômetros da ANA (D21; `d21`).
- Extremos por quantis, X2c por região (D17; `d17_analise`).
- U0T, teto na porosidade (D13 etapa B; `d13_etapaB`), depois de conferir a porosidade nos pontos do SMAP e o GLDAS
  por década.
- E3 + R2 no histórico só nos climas úmidos.

## 5. Avisos
Toda tarefa da fila comenta na issue #25 ao terminar ou falhar (mencionando o responsável). O vigia das cadeias
(`rotinas/conferencia/vigia_fila.py`, a cada 3 h pela `rotina_encadear.yml`) avisa cadeia parada ou rodada travada e
chama de novo a cadeia parada (até 3 vezes em 24 h).
