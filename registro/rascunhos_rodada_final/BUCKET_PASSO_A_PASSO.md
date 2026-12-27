# RASCUNHO, sem efeito agora: bucket só de passagem para o SAB_V2, clique a clique

27/12/2026. **Não faça nada disto ainda.** Vale só depois de você aprovar a fase 1, antes do ensaio (nº 416 e 503). Nada foi criado, nada foi gasto, o Earth Engine não foi usado. Não é o "pode gravar" do V2.

## O custo previsto, com os preços de hoje

| O quê | Quanto o SAB_V2 usa | De graça por mês | Acima disso | Previsto |
|---|---|---|---|---|
| Espaço (armazenamento padrão, us-central1) | cada mês do banco fica algumas horas e sai; tudo junto daria cerca de 44 GB (estimativa) | 5 GB durante o mês | cerca de US$ 0,02 por GB por mês | US$ 0 |
| Envios (operações classe A) | 1.560 (780 meses × 2 arquivos), mais 2 no ensaio | 5.000 | US$ 0,005 por 1.000 | US$ 0 |
| Leituras (operações classe B) | não medido; o Google não diz quantas o Earth Engine faz | 50.000 | US$ 0,0004 por 1.000 | US$ 0, ou centavos |
| Saída de dados até o Earth Engine | cerca de 44 GB (estimativa) | 100 GB, saindo da América do Norte | US$ 0,02 por GB dentro da América do Norte | US$ 0 |
| Apagar | 1.560 | de graça | de graça | US$ 0 |

- **Se a limpeza falhar:** os 44 GB parados custam cerca de US$ 0,78 por mês (44 menos os 5 de graça, × 0,02). Sem a faixa de graça, US$ 0,88, o valor que você já viu.
- **A "exclusão reversível" precisa ficar desligada.** Ela vem ligada, guarda por 7 dias o que foi apagado e cobra por isso. Com tudo gravado numa semana, seriam cerca de 44 GB × 7 dias, uns 10 GB no mês: perto de US$ 0,10.
- **Sem garantia:** a faixa de graça vale por conta de faturamento, e o que passar dela é cobrado no cartão. O alerta avisa; ele não corta o gasto.
- **Não encontrei nas páginas:** onde o Earth Engine lê os arquivos. Por isso a saída de dados entrou na conta como se fosse cobrada.

Antes de subir qualquer arquivo, o programa mostra a estimativa das operações e para se passar do que você viu (nº 416, item 4). Essa parte do código ainda falta.

## Passo 1: o alerta de orçamento (antes do bucket)

1. Abra o console do Google Cloud e escolha o projeto **clima-492922**.
2. No menu, abra **Billing** (Faturamento) e depois **Budgets & alerts** (Orçamentos e alertas).
3. Clique em **Create budget** (Criar orçamento) e escolha **Alerts only** (Só alertas).
4. **Name** (Nome): copie `sab-v2-alerta`. Clique em **Next**.
5. **Scope** (Escopo): **Monthly** (Mensal); em **Projects**, só o **clima-492922**; em **Services**, deixe todos. Clique em **Next**.
6. **Amount** (Valor): **Specified amount** (Valor especificado), o equivalente a US$ 1 na moeda da sua conta. Clique em **Next**.
7. **Actions** (Ações): deixe 50%, 90% e 100% em **Actual** (Real) e marque **Email alerts to billing admins and users**.
8. Clique em **Finish** (Concluir).

O primeiro aviso pode levar horas para chegar.

## Passo 2: o bucket

1. No menu, abra **Cloud Storage** e depois **Buckets**. Clique em **Create** (Criar).
2. **Get started** (Primeiros passos): copie o nome `sab-v2-passagem-492922`. Se já existir, ponha um número no fim e me diga qual ficou. **Continue**.
3. **Choose where to store your data** (Onde armazenar): **Region** (Região) e **us-central1 (Iowa)**. O padrão da página é outro (multirregião); troque. **Continue**.
4. **Choose how to store your data** (Como armazenar): **Standard**. Não marque **Hierarchical namespace** nem **Rapid Cache**. **Continue**.
5. **Choose how to control access** (Controle de acesso): deixe marcado o bloqueio de acesso público e escolha **Uniform** (Uniforme). **Continue**.
6. **Choose how to protect object data** (Proteção): **desmarque Soft delete policy** (Exclusão reversível). Não marque versões nem retenção.
7. Clique em **Create** (Criar).

Depois, mande só isto: "Bucket criado: " e o nome. Não mande senha nem chave.

## Passo 3: apagar no fim

1. Em **Cloud Storage**, **Buckets**, marque a caixa do `sab-v2-passagem-492922`.
2. Clique em **Delete** (Excluir) e confirme do jeito que a tela pedir.
3. Deixe o alerta de orçamento por mais um mês; depois, em **Budgets & alerts**, apague o `sab-v2-alerta`.

## O que continua só seu

1. Criar o bucket e o alerta.
2. Aceitar (ou não) que a grade fique ali sem cifra por algumas horas, no seu projeto e sem acesso público (nº 489 e 503).
3. Autorizar que o programa apague os arquivos de passagem. O bucket quem apaga é você.
4. O ensaio, que grava no Earth Engine, e o "pode gravar" do V2.

## O que falta do Claude

- No `gravar_v2_ee.py`: o teste do envio, a parada pela estimativa das operações e a limpeza.
- Dizer com que credencial o robô do GitHub envia ao bucket. A credencial do Earth Engine de hoje pode não servir; não conferido.

## Onde li, em 27/12/2026

- Preços e faixa de graça: https://cloud.google.com/storage/pricing e https://docs.cloud.google.com/free/docs/free-cloud-features
- Exclusão reversível (7 dias, cobrada): https://docs.cloud.google.com/storage/docs/soft-delete
- Criar o bucket: https://docs.cloud.google.com/storage/docs/creating-buckets
- Alerta: https://docs.cloud.google.com/billing/docs/how-to/budgets
- Envio ao Earth Engine: https://developers.google.com/earth-engine/guides/image_manifest

⚠ Os nomes dos botões são os das páginas em inglês; as traduções entre parênteses são minhas e podem estar um pouco diferentes na sua tela. O preço do espaço em us-central1 foi lido numa tabela que não deixa clara a linha de cada região: conferir na calculadora antes de criar. As páginas são cópias guardadas de 17/11 a 27/12/2026.
