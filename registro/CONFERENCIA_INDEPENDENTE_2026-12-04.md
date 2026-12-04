# Conferência independente das decisões de 04/12/2026 (madrugada)

Feita por um thread separado do projeto, sem a memória da conversa, só lendo o GitHub (`validacoes-2`) e o Actions.
Checagens às 01h32, 02h10 e 02h15 de Brasília. Última conferida: commit `bfe03d6` (02h08). Nada foi corrigido por
esta conferência: as faltas foram avisadas ao thread de auditoria, que corrigiu no `bfe03d6`.

## Resultado: os 8 itens estão no GitHub

| # | Decisão | Situação | Onde (commit) |
|---|---|---|---|
| 1 | V1.8 entra com aviso para a precipitação do Sul (ANA: viés mensal −3,8% → +5,7%) | ✅ | `registro/CONTINUAR_AQUI.md` (seção 04/12 ~00h56), `registro/PLANO_GRAVACAO_V18.md` (§ "Decisão de 04/12"), `registro/TRATAMENTOS_POR_PONTO.md` §1 |
| 2 | SAB_V1 público no Earth Engine; página e Zenodo feitos | ✅ | `registro/CONTINUAR_AQUI.md` ("Pendências do responsável" (1) e (2) riscadas; Zenodo 18h59 de 03/12) |
| 3 | M2 e F2 no SAB_V2 pelo D35, com recuo onde piora (M2: Parnaíba, muito úmido; F2: detecção no Nordeste); tratamentos fixados antes e conferidos em dados de fora; "D35 adotado depois de ver; pelas réguas antigas ficariam M0 e F0" | ✅ | `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` emendas 4 e 5 (`475a1c3`), `registro/DECISOES_PENDENTES_2026-12-03.md`, `PLANO_GRAVACAO_V18.md` §4 (`bfe03d6`). M2r (recuo no Parnaíba) já passou: `pesquisa/resultados_sab_v2/TRATAMENTO_M2.md` (`9bfed59`) |
| 4 | U0T fora; primeiro o degrau de 2015 e o viés seco contra o GLDAS, por ponto | ✅ | `pesquisa/resultados_d13/DEGRAU_2015_VIES_SECO.md` e `degrau_vies_por_ponto.csv` (`9bfed59`): 2015 não é degrau especial, o lado é o GLDAS; `TRATAMENTOS_POR_PONTO.md` §8 |
| 5 | Extremos esperam o teste QM/LOCI com medida e margem fixadas antes | ✅ | `PROTOCOLO_D35_EVIDENCIAS.md` emenda 5, item X (QM, QMc, LOCI; escolha 2000–2012, conferência 2013–2026; p99 cai ≥ 10% com IC do lado bom) |
| 6 | `registro/TRATAMENTOS_POR_PONTO.md` cobre todas as variáveis | ✅ (depois da correção) | §1–9 por variável (`9bfed59`); §10 com K17, K19 e K1–K7 (`bfe03d6`). Divisas: §1 e §2 (D26); degraus no tempo: D10/K19 em cada variável |
| 7 | Fila do Actions com avisos na issue #25 e vigia de 3 h | ✅ com ressalva | Cadeia `solo_degrau_2015,sab_v2_tratamento_m2,sab_v2_tratamentos_fx,m2_pixels` (run 47268252711; 2 ok, FX rodando, m2_pixels a seguir) e `resolucao_modis` (run 47268409451, rodando). K7 e resumo final (`fim_sequencia_v18s`) já terminaram ok às 01h41. Avisos na #25 com @adaojunior0909-85 (`aviso_issue.py`). Ressalva abaixo |
| 8 | Nada gravado no SAB_V1 nem no SAB_V2; V1.8 depende do "pode gravar" | ✅ | `gravar_v18`, backup e troca são `so_disparo` com trava em `rotinas/gravacao/AUTORIZACAO_GRAVAR_V18.txt` (`c4cba4f`); o `gravar_v18_ensaio` das 01h53 só leu (log: "ENSAIO (só leitura)": 327 dias seriam trocados) |

## O que foi apontado e corrigido (commit `bfe03d6`)
- K17 e K1–K7 não estavam no inventário → seção 10 criada.
- `PLANO_GRAVACAO_V18.md` §4 dizia que os scripts do SAB_V2 não existiam → atualizado.
- O asset do M2 no SAB_SIM não está na fila: **de propósito**, só depois que o `m2_pixels` passar (escrito no §4).
- Vigia de 3 h: a `rotina_encadear.yml` não rodava pelo horário desde 23h51 de 03/12 (o GitHub pulou o das 01h27).
  Agora o `fila.py` dispara a `rotina_encadear.yml` ao fim de cada tarefa quando a última execução tem mais de 60 min.

## Para decidir à noite
- Deixar o horário da `rotina_encadear.yml` mais frequente mexe na `main` e precisa do seu "pode".
- "Pode gravar" a V1.8 no SAB_V1 (passo a passo em `registro/PLANO_GRAVACAO_V18.md`).
- Detalhe menor: o título do §4 do `PLANO_GRAVACAO_V18.md` diz "atualizado ~02h40", mas o commit é das 02h08.

## Checagens das 05h11 e 05h45 (Brasília)
- **Achado às 05h11:** o `m2_pixels` estava parado desde 02h36 (log do run 47268252711: "não cabe no tempo deste job"),
  sem novo disparo, e o vigia (`rotina_encadear.yml`) não rodava desde 23h51 de 03/12 (o GitHub pulou 01h27 e 04h27).
  Avisado ao thread de auditoria; não corrigido aqui.
- **Desfecho:** o thread de auditoria redisparou a cadeia às 05h11 (commit `493bc7e`, run 47295416331) e ajustou o tempo
  previsto do `m2_pixels` (`f05710b`). O `m2_pixels` começou às 05h15 (run 47295778329) e o vigia voltou a rodar
  (05h12 e 05h20). Fila andando.
- **Resultado novo que muda o item 3:** pela regra fixada antes (emenda 5), **o F2 não passa** na metade de escolha
  (nem F2, F2o ou F2r): fica o **F0 com aviso**. **Extremos: entra o QMc** (erro do p99 37,2% → 31,6%, IC −7,2 a −4,2
  pontos). Detalhe em `pesquisa/resultados_sab_v2/TRATAMENTO_F2_EXTREMOS.md`; registrado no `CONTINUAR_AQUI.md`
  (04/12 ~05h15) e no `PLANO_GRAVACAO_V18.md`. Para você confirmar à noite.
