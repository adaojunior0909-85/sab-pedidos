# Passo a passo: continuar o SAB em outra conta do Claude

Nenhuma senha passa de uma conta para outra. A credencial do Earth Engine fica só no segredo `EE_CREDENCIAL` do
GitHub, e os testes rodam no GitHub. A outra conta só precisa enxergar os repositórios. Os nomes dos botões podem mudar
um pouco com o tempo; o caminho é este.

## Parte 1: ligar o GitHub à outra conta (uma vez só)
1. No computador, abra o navegador e entre em **claude.ai** com a OUTRA conta.
2. Na barra de endereço, digite **claude.ai/connect-github** e aperte Enter.
3. Clique em **Connect GitHub** (ou "Conectar GitHub").
4. Na tela do GitHub, entre com o usuário **adaojunior0909-85** e a senha do GitHub.
5. Clique em **Authorize** (Autorizar).
6. Se aparecer o pedido para instalar o **Claude GitHub App**:
   - clique em **Install** (ou **Configure**);
   - escolha a conta **adaojunior0909-85**;
   - marque **Only select repositories** e selecione **sab-pedidos** e **sab-motor**;
   - clique em **Install** (ou **Save**).
7. Se não aparecer, confira em **github.com/apps/claude** → **Configure** → **adaojunior0909-85**. Em "Repository
   access", os dois repositórios têm de estar marcados. Se não estiverem, marque e clique em **Save**.

## Parte 2 (opcional): Google Drive
Só se quiser que o Claude procure arquivos novos na pasta "SAB INMET". Os arquivos já usados baixam sem isso.
1. Em claude.ai, clique no seu nome (canto inferior esquerdo) → **Settings** (Configurações) → **Connectors** (Conectores).
2. Em **Google Drive**, clique em **Connect** e entre com a sua conta do Google.

## Parte 3: abrir a conversa de trabalho
1. Abra **claude.ai/code**.
2. Comece uma conversa nova (botão **New session** ou o campo de mensagem da página inicial).
3. No seletor de repositório, escolha **adaojunior0909-85/sab-pedidos**. Se der para escolher mais de um, inclua também
   **adaojunior0909-85/sab-motor**.
4. No seletor de ambiente (environment), deixe o **Default**.
5. Cole a mensagem abaixo e envie.

### Mensagem de começo (copie inteira)

**[nota de 21/12/2026, auditoria para a passagem de conta]** a mensagem abaixo é antiga. Use a do topo do `registro/CONTINUAR_AQUI.md` ("Mensagem para colar na conta nova"). Na Parte 4, a mensagem que adota o M2 no escoamento e a que recria os lembretes também estão superadas, e a "Se algo falhou" não vale como "pode" para corrigir nem disparar; na Parte 5, onde se lê "pacote V1.8", vale o SAB_V2: nada é gravado sem o "pode gravar".

> Leia o CLAUDE.md e o registro/CONTINUAR_AQUI.md do branch validacoes-2 (seção "PASSAGEM PARA OUTRA CONTA") e me
> mostre os resultados da cascata (pesquisa/resultados_cascata/VEREDITOS.md), do D36 (pesquisa/resultados_d36/FATOR_CLIMA.md)
> e do histórico (pesquisa/resultados_cascata/HISTORICO.md), em resumo, com valores e diferenças. Se algum ainda estiver
> rodando, diga o que falta. Só leia: nada de alterar sem o meu "pode".

6. Quando o Claude pedir permissão para rodar um comando (ler arquivos, `git`, `gh api`), clique em **Allow** (Permitir).

## Parte 4: mensagens prontas para o dia a dia
- Ver o andamento:
  > Leia o registro/PAINEL_FILA.md e os arquivos rotinas/conferencia/fila_estado_cascata*.json do validacoes-2 e me diga o que terminou, o que roda e o que falhou.
- Ver resultados:
  > Resultados
- Se algo falhou:
  > Leia o LOG da tarefa que falhou em rotinas/conferencia/logs/, explique o erro e proponha a correção. Pode corrigir, testar com o teste sintético e disparar de novo no GitHub.
- Tomar uma decisão (exemplo):
  > Decido adotar o M2 no escoamento. Registre a decisão no CONTINUAR_AQUI e no CLAUDE.md e me diga o próximo passo.
- Recriar os lembretes (opcional):
  > Crie as tarefas agendadas do registro/TAREFAS_AGENDADAS.md, só de leitura, como estão lá.

## Parte 5: cuidados
- **Uma conta por vez** mexendo no repositório (regra 8). Ao passar para a outra, não use mais esta.
- Os lembretes desta conta e da conta antiga (vigia diária às 19h43, CEMADEN em 21/12) continuam presos a elas. Se não
  quiser recebê-los, apague-os lá: claude.ai/code → menu da conversa → tarefas agendadas.
- Nunca cole senha, chave ou credencial na conversa (regra 1).
- Qualquer gravação no Earth Engine (pacote V1.8, SAB_V2) só com o seu "pode gravar".

## Se der erro
- "GitHub access denied", "No linked GitHub account" ou repositório que não aparece: refaça a Parte 1 (passos 2 a 7).
- O Claude diz que não tem o repositório: comece outra conversa e selecione o repositório na Parte 3, passo 3.
- Um teste no GitHub falhou: use a mensagem "Se algo falhou" da Parte 4.
