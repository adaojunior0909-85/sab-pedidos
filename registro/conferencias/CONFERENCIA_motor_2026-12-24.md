# Conferência das fontes (decisor-sab, 24/12/2026, ~16h de Brasília): rodar o motor do SAB_V1 à mão

## sab-motor, main 0c24a10
- ✅ Diária no commit 7f79c0f7: `.github/workflows/motor_05b.yml` l.111
- ✅ Fila única, sem cancelar: l.39-40
- ✅ Modo padrão é "simular"; o disparo tem de levar `modo=gravar`: l.31
- ✅ A reserva pula se houve gravação nas últimas 20 h: l.55-57
- ✅ Se a diária falha, o motor segue verde: l.117
- ✅ Travas 2025-12-31 e 2026-12-31: `05b_motor_sab_v1_7d_GRAVACAO.py` l.210 e l.213
- ✅ SHA-256 do motor igual ao de `SHA256_MOTOR.txt` (c43df9fa…)
- ✅ Dia V1.7 com a mesma rodada não é refeito; dia V1.9 é: l.1098-1100
- ✅ Um dia refeito obriga a refazer os seguintes: l.1646
- ✅ A umidade do solo parte do dia anterior: l.1657
- ✅ Espera pedidos por e-mail até 45 min: `rodar_motor.py` l.41 e l.131-132

## sab-pedidos, commit 7f79c0f7
- ✅ Copia e refaz todo dia de previsão V1.7: `rotinas/gravacao/v18_diario.py` l.131-145
- ✅ Cópia da previsão sobrescrita: l.348
- ✅ Cópia ERA5 só quando não existe: l.277-278 e l.331-332
- ✅ Só troca se o dia ainda for igual à cópia: l.379-381
- ✅ Só dias de 2026: `rotinas/gravacao/gravar_v18.py` l.46 e l.80-83
- ✅ Correção da umidade do solo aplicada na diária: `pesquisa/cascata/sim.py` l.296
- ✅ Autorização "toda noite": `rotinas/gravacao/AUTORIZACAO_V19_DIARIO.txt`

## sab-pedidos, validacoes-2 em 96758997
- ✅ Correção em dobro já declarada, −0,0043 m³/m³, 1 de 7 noites: `registro/SAB_V2_DECISOES.md` l.69
- ✅ Leitura do LOG em 25/12: `registro/CONTINUAR_AQUI.md` l.58
- ✅ Teste do D42 usa a cópia V17G de 13 a 31/12: `pesquisa/PROTOCOLO_D42_PREVISAO_PROPRIA.md` l.143
- ✅ Pedidos esperam o motor; sem MOTOR_REPO, só a janela de horário: `entrega/base_07/automacao_email/apps_script/Codigo.gs` l.1015-1040
- ✅ D39: credencial do Earth Engine só na ida "covariáveis": `.github/workflows/fase1_d39.yml`
- ✅ Coleta às 16h51: `rotina_previsao_v2.yml` (main) l.14; as 5 últimas começaram entre 22:35 e 01:53 UTC

## LOG da última gravação (run 51508208262, 24/12, 04:20 a 04:55 UTC)
- ✅ Último ERA5: 15/12. Rodada do GFS usada: 23/12
- ✅ Dias 23 a 31/12 na V1.9; 16 a 22/12 (7 dias) não trocados

## Testes sintéticos
- ✅ `teste_v18_diario_previsao.py`: 14 conferências, 0 falhas
- ✅ `teste_rodar_motor.py`: todos passaram

## Às 18:57 UTC
- ✅ Nenhum motor rodando; "fase 1 do D39" (51639503012) em andamento

Não conferido: se o ERA5 de 16/12 já chegou (o Earth Engine não foi lido).
