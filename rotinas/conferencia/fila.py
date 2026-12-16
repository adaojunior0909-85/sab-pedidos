# FILA DA CONFERÊNCIA FINAL: roda sozinha, no GitHub, tudo o que falta para fechar a auditoria, uma tarefa atrás da
# outra, e guarda tudo no repositório (resultados, LOG de cada tarefa e rotinas/conferencia/CONFERENCIA_FINAL.md).
# O agendamento (rotina_conferencia.yml) chama esta fila de 2 em 2 horas; cada chamada pega as tarefas pendentes que
# podem rodar naquela hora e segue até acabar o tempo do job. Uma tarefa que quebra é tentada de novo (até 3 vezes) e
# não impede as outras. Quando não sobra nenhuma, escreve a conferência final e desliga o próprio agendamento.
#   código de saída de uma tarefa: 0 = pronta; 3 = adiantou, mas falta (continua na próxima); outro = quebrou
#     python rotinas/conferencia/fila.py            roda o que der
#     python rotinas/conferencia/fila.py --lista    só mostra a fila
import glob
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, os.path.dirname(AQUI))
import estado  # noqa: E402

LOGS = os.path.join(AQUI, 'logs')
FINAL = os.path.join(AQUI, 'CONFERENCIA_FINAL.md')
ORCAMENTO_MIN = float(os.environ.get('FILA_MINUTOS') or 320)     # o job tem 350 min
MAX_TENTATIVAS = 3
MAX_PARCIAIS = 12      # [02/12] rodadas seguidas com código 3 ou corte por tempo antes de virar 'falhou'
PY = [sys.executable, '-W', 'ignore']
K26 = PY + ['rotinas/k26/rodar_rodada1.py']
FIM_DA_JANELA = 22 * 60 + 50                                     # a K26 não começa se não acabar antes das 22h50
# K26: 2026 só depois das 11h (o motor tem rodado de manhã) e depois que o motor V1.7 regravou 2026
NOMES_K26 = {1: '2026 inteiro (inclui os dias de previsão GFS)', 2: '2026: Rs = 0 cru do ERA5 e escoamento',
             3: '2026: vento', 4: '2026: umidade do solo', 5: '1961-1970', 6: '1971-1980', 7: '1981-1990',
             8: '1991-2000', 9: '2001-2010', 10: '2011-2020', 11: '2021-2025'}
DURACAO_K26 = {1: 45, 2: 60, 3: 30, 4: 60}


def tarefa_k26(r, nao_antes=None):
    return {'id': f'k26_rodada{r}', 'nome': f'K26 rodada {r} ({NOMES_K26[r]})', 'cmd': K26, 'env': {'K26_RODADA': str(r)},
            'min': DURACAO_K26.get(r, 90), 'k26': True, 'ano2026': r <= 4, 'nao_antes': nao_antes,
            'resultado': f'rotinas/resultados/k26_rodada{r}/'}


# [12/12, "pode corrigir a trava"] conferências da SAB_SIM/V19R que a gravação da V1.9 exige ok e mais novas que o último
# v19r_asset (auditoria total, achado A1)
PROVAS_V19R = ['v19r_conferir', 'v19r_tecnica', 'v19d_prova']
TAREFAS = [
    {'id': 'validar_2026', 'nome': '2026 (ERA5 calibrado) contra CHIRPS (chuva) e MODIS (calor)',
     'cmd': PY + ['pesquisa/validar_2026_independente.py'], 'min': 20, 'resultado': 'pesquisa/resultados_2026/RESULTADOS.md'},
    {'id': 'solo_folha', 'nome': 'Umidade do solo, temperatura da folha e do solo, ET real contra satélites (2016-2021)',
     'cmd': PY + ['pesquisa/validar_solo_folha.py'], 'min': 40, 'resultado': 'pesquisa/resultados_solo_folha/RESULTADOS.md'},
    {'id': 'escoamento_extrair', 'nome': 'Escoamento x vazão do CAMELS-BR: extração 1981-2018 (512 bacias)',
     'cmd': PY + ['pesquisa/escoamento/escoamento_camels.py'], 'min': 30, 'parcial': True},
    {'id': 'escoamento_metricas', 'nome': 'Escoamento x CAMELS-BR: métricas e decisão do protocolo',
     'cmd': PY + ['pesquisa/escoamento/escoamento_metricas.py'], 'min': 5, 'depois_de': 'escoamento_extrair',
     'resultado': 'pesquisa/resultados_escoamento/RESULTADOS.md'},
    # [30/11/2026] Protocolo D9 (escoamento superficial nunca acima da chuva): primeiro a auditoria bruto x gravado x
    # entregue (pedido do responsável), a validação (d9_extrair, d9_metricas) só depois
    {'id': 'd9_auditoria', 'nome': 'D9 etapa 0: auditoria do escoamento (bruto x gravado x entregue)',
     'cmd': PY + ['pesquisa/escoamento/d9_auditoria.py'], 'min': 40, 'parcial': True,
     'resultado': 'pesquisa/resultados_d9/AUDITORIA.md'},
    # [30/11] o responsável viu a auditoria e autorizou a validação
    {'id': 'd9_extrair', 'nome': 'D9: escoamento superficial pelos 4 métodos x vazão do CAMELS-BR (1981-2018)',
     'cmd': PY + ['pesquisa/escoamento/d9_extrair.py'], 'min': 30, 'parcial': True, 'depois_de': 'd9_auditoria'},
    {'id': 'd9_metricas', 'nome': 'D9: métricas e decisão do protocolo',
     'cmd': PY + ['pesquisa/escoamento/d9_metricas.py'], 'min': 5, 'depois_de': 'd9_extrair',
     'resultado': 'pesquisa/resultados_d9/RESULTADOS.md'},
    {'id': 'hist_d9', 'nome': 'Histórico 1961-1979: escoamento superficial (D9) nas bacias',
     'cmd': PY + ['pesquisa/escoamento/d9_extrair.py', '1961', '1979'], 'min': 30, 'parcial': True},
    {'id': 'hist_d11', 'nome': 'Histórico 1961-1979: escoamento subsuperficial (D11) nas bacias',
     'cmd': PY + ['pesquisa/escoamento/d11_extrair.py', '1961', '1979'], 'min': 30, 'parcial': True},
    {'id': 'hist_escoamento', 'nome': 'Histórico 1961-1979: E3 e R2 contra a vazão dos rios',
     'cmd': PY + ['pesquisa/escoamento/hist_escoamento.py'], 'min': 5, 'depois_de': ['hist_d9', 'hist_d11'],
     'resultado': 'pesquisa/resultados_historico_escoamento/RESULTADOS.md'},
    {'id': 'd19_dados', 'nome': 'D19: série completa RONI do SAB (OISST, inclusive provisório) x CPC, sem gravar',
     'cmd': PY + ['rotinas/roni/d19_dados.py'], 'min': 20},
    {'id': 'd19', 'nome': 'D19: teste retrospectivo do RONI estimado',
     'cmd': PY + ['rotinas/roni/d19_roni_estimado.py'], 'min': 5, 'depois_de': 'd19_dados',
     'resultado': 'rotinas/resultados/roni/D19_RESULTADOS.md'},
    # [30/11] D17, emenda 1 (1961-2026): chuva diária do SAB e do ERA5-Land nos pixels dos pluviômetros da ANA; os
    # dados diários ficam fora do repositório (grandes/, artefato do GitHub que a rodada seguinte baixa)
    {'id': 'd17_pixels', 'nome': 'D17: chuva diária do SAB (1961-2026) e do ERA5-Land (1981-2026) nos pixels dos pluviômetros',
     'cmd': PY + ['pesquisa/chuva/d17_pixels.py'], 'min': 60, 'parcial': True, 'so_disparo': True},
    # [30/11, 11h50] as séries da ANA e as análises do D17 e do D21 também no GitHub (o artefato não desce para o
    # contêiner da conversa: o servidor dos artefatos não está liberado na rede dela)
    {'id': 'd17_postos', 'nome': 'D17: séries diárias de 16.652 pluviômetros da ANA (1961-2026)',
     'cmd': PY + ['pesquisa/chuva/d17_postos.py', 'series'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'env': {'D17_WORKERS': '3'}},
    {'id': 'd17_analise', 'nome': 'D17: extremos de chuva, partes H e M, e a decisão',
     'cmd': PY + ['pesquisa/chuva/d17_analise.py'], 'min': 60, 'so_disparo': True, 'depois_de': 'd17_postos',
     'resultado': 'pesquisa/resultados_d17/RESULTADOS.md'},
    {'id': 'd21', 'nome': 'D21: chuva juntada aos pluviômetros dia a dia (1981-2026), validação cruzada',
     'cmd': PY + ['pesquisa/chuva/d21_fusao.py'], 'min': 60, 'so_disparo': True, 'depois_de': 'd17_postos',
     'resultado': 'pesquisa/resultados_d21/RESULTADOS.md'},
    {'id': 'd13_diario', 'nome': 'D13 emenda 4: umidade do solo nos 2.000 pixels, todos os dias de 2015-2023 (etapa B)',
     'cmd': PY + ['pesquisa/solo/d13_extrair.py'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'env': {'D13_DIARIO_2015': '1'}},
    {'id': 'd13_etapaB', 'nome': 'D13 Etapa B: métodos de correção da umidade (2015-2020 calibra, 2021-2025 testa)',
     'cmd': PY + ['pesquisa/solo/d13_etapaB.py'], 'min': 30, 'parcial': True, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d13/ETAPA_B.md'},
    {'id': 'd12_treino', 'nome': 'D12: treino e validação (V1, V2, V3, V5) do fator do escoamento e a decisão',
     'cmd': PY + ['pesquisa/escoamento/d12_treino.py'], 'min': 120, 'parcial': True, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d12/RESULTADOS.md'},
    {'id': 'd15_analise', 'nome': 'D15: nível de 2026 (GLDAS e MODIS) e a previsão das temperaturas do solo e da folha (fase 1)',
     'cmd': PY + ['pesquisa/solo/d15_analise.py'], 'min': 60, 'so_disparo': True, 'depois_de': 'd15_extrair',
     'resultado': 'pesquisa/resultados_d15/RESULTADOS.md'},
    {'id': 'd20_extrair', 'nome': 'D20: ERA5-Land na janela 12-12 UTC x 0-24 UTC e o SAB gravado, 2.000 pixels, dias sorteados 1961-2026',
     'cmd': PY + ['pesquisa/solo/d20_extrair.py'], 'min': 60, 'parcial': True, 'so_disparo': True},
    {'id': 'd14_d22', 'nome': 'D14 (ET real contra o balanço das bacias) e D22 etapa A (resíduo do balanço hídrico)',
     'cmd': PY + ['pesquisa/escoamento/d14_d22.py'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d14/RESULTADOS.md'},
    {'id': 'd20_analise', 'nome': 'D20: J0 x J1 (janela 12-12 UTC; estado no fim da janela) e a decisão',
     'cmd': PY + ['pesquisa/solo/d20_analise.py'], 'min': 30, 'so_disparo': True, 'depois_de': 'd20_extrair',
     'resultado': 'pesquisa/resultados_d20/RESULTADOS.md'},
    # [30/11] D23: diário e mensal contra as 626 estações convencionais do INMET (1961-2026)
    {'id': 'd23_extrair', 'nome': 'D23: SAB diário (8 variáveis, 1961-2026) no pixel das 626 estações convencionais do INMET',
     'cmd': PY + ['pesquisa/d23_validacao_diaria.py', 'extrair'], 'min': 60, 'parcial': True, 'so_disparo': True},
    {'id': 'd23_analise', 'nome': 'D23: medidas diárias e mensais por variável, região e década',
     'cmd': PY + ['pesquisa/d23_validacao_diaria.py', 'analise'], 'min': 60, 'so_disparo': True, 'depois_de': 'd23_extrair',
     'resultado': 'pesquisa/resultados_d23/RESULTADOS.md'},
    {'id': 'd23b_extrair', 'nome': 'D23 emenda 1: ERA5-Land, CHIRPS, PERSIANN, IMERG, GLDAS 2.0/2.1 e NASA POWER no pixel das 626 estações',
     'cmd': PY + ['pesquisa/d23_bases.py', 'extrair'], 'min': 60, 'parcial': True, 'so_disparo': True},
    {'id': 'd23b_analise', 'nome': 'D23 emenda 1: SAB × outras bases, mesma amostra, diário e mensal, por período e região',
     'cmd': PY + ['pesquisa/d23_bases.py', 'analise'], 'min': 60, 'so_disparo': True, 'depois_de': 'd23b_extrair',
     'resultado': 'pesquisa/resultados_d23/BASES.md'},
    # [05/12, "todo os outros que estouraram nao daria para refazer?"] os 366 lotes do D23 pulados por memória ou tempo
    # (ERA5-Land 66, GLDAS 2.0 291, GLDAS 2.1 6, IMERG 3) refeitos um ponto por pedido; depois a análise de novo
    {'id': 'd23b_refazer', 'nome': 'D23 emenda 1: lotes pulados por memória refeitos, um ponto por pedido',
     'cmd': PY + ['pesquisa/d23_bases.py', 'extrair'], 'env': {'D23_REFAZER_PULADOS': '1'}, 'min': 60, 'parcial': True,
     'so_disparo': True, 'max_parciais': 60},
    {'id': 'd23b_analise_refeita', 'nome': 'D23 emenda 1: análise de novo com os lotes refeitos',
     'cmd': PY + ['pesquisa/d23_bases.py', 'analise'], 'min': 60, 'so_disparo': True, 'depois_de': 'd23b_refazer',
     'depois_de_ok': True, 'resultado': 'pesquisa/resultados_d23/BASES.md'},
    {'id': 'd22_etapaB', 'nome': 'D22 etapa B: fechar o balanço hídrico (B1/B2) com as correções aprovadas (T2, E3 + R2)',
     'cmd': PY + ['pesquisa/escoamento/d22_etapaB.py'], 'min': 90, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d22/ETAPA_B.md'},
    {'id': 'd26_bordas', 'nome': 'D26: degraus nas divisas entre regiões criados pelas correções por região da V1.8 (2026)',
     'cmd': PY + ['pesquisa/d26_bordas.py'], 'min': 40, 'so_disparo': True, 'resultado': 'pesquisa/resultados_d26/BORDAS.md'},
    {'id': 'd25_estacoes', 'nome': 'D25: V1.7 × V1.8 × V1.8 com transição suave nas 626 estações do INMET (2026)',
     'cmd': PY + ['pesquisa/d25_integrado.py'], 'min': 40, 'so_disparo': True, 'resultado': 'pesquisa/resultados_d25/ESTACOES.md'},
    {'id': 'd27_cascata', 'nome': 'D27: cascata das correções da V1.8, da mais influente à menos, nas 626 estações (2026)',
     'cmd': PY + ['pesquisa/d27_cascata.py'], 'min': 40, 'so_disparo': True, 'resultado': 'pesquisa/resultados_d27/CASCATA.md'},
    {'id': 'd28_tempo', 'nome': 'D28: degraus no tempo (virada do mês, 2025 → 2026, observado → previsão) com e sem a V1.8',
     'cmd': PY + ['pesquisa/d28_tempo.py'], 'min': 90, 'so_disparo': True, 'resultado': 'pesquisa/resultados_d28/TEMPO.md'},
    {'id': 'capa_mapa', 'nome': 'Página de pedido: médias 1991-2020 do SAB em células de 0,5 grau (mapa da capa)',
     'cmd': PY + ['pesquisa/capa_mapa.py'], 'min': 30, 'so_disparo': True, 'resultado': 'pesquisa/dados/capa_mapa.csv'},
    {'id': 'capa_anomalia', 'nome': 'Página de pedido: anomalia atual (últimos 30 dias e previsão) × normal 1961-2025',
     'cmd': PY + ['pesquisa/capa_anomalia.py'], 'min': 40, 'so_disparo': True,
     'resultado': 'pesquisa/dados/capa_anomalia/resumo.json'},
    {'id': 'capa_checar_sul', 'nome': 'Capa: precipitação do Sul nos últimos 30 dias, SAB × IMERG, CHIRPS e ERA5-Land',
     'cmd': PY + ['pesquisa/capa_checar_sul.py'], 'min': 20, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_capa/CHECAGEM_SUL.md'},
    {'id': 'capa_checar_grade', 'nome': 'Capa: anomalia da precipitação do SAB × ERA5-Land e IMERG contra o próprio histórico',
     'cmd': PY + ['pesquisa/capa_checar_grade.py'], 'min': 60, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_capa/CHECAGEM_GRADE.md'},
    {'id': 'd12_d14_v4', 'nome': 'D12 emenda 7 e D14 emenda 2: M2 e T2 no teste V4 (vazão da ANA 2019-2025, nunca vista)',
     'cmd': PY + ['pesquisa/escoamento/d12_d14_v4.py'], 'min': 90, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d12/V4.md'},
    {'id': 'd13_v4', 'nome': 'D13 emenda 5: umidade do solo, candidatos U0T, UF e U1 em 2026 contra o SMAP L3 (nunca visto)',
     'cmd': PY + ['pesquisa/solo/d13_v4.py'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d13/V4.md'},
    {'id': 'd12_opcoes', 'nome': 'D12 exploratório: 6 opções do escoamento treinado no V4 (vazão da ANA 2019-2025)',
     'cmd': PY + ['pesquisa/escoamento/d12_opcoes.py'], 'min': 60, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d12/OPCOES.md'},
    {'id': 'd15_extrair', 'nome': 'D15: tsolo, tfolha e entradas do SAB (1981-2026), MODIS LST (2000-2025) e GLDAS (2020-2026) nos 2.000 pixels',
     'cmd': PY + ['pesquisa/solo/d15_extrair.py'], 'min': 60, 'parcial': True, 'so_disparo': True},
    {'id': 'd11s_extrair', 'nome': 'D11 emenda 2: sensibilidade do limite do fator (1981-2018)',
     'cmd': PY + ['pesquisa/escoamento/d11_extrair.py'], 'env': {'D11_SENSIBILIDADE': '1'}, 'min': 30, 'parcial': True},
    {'id': 'd11s_metricas', 'nome': 'D11 emenda 2: relato da sensibilidade',
     'cmd': PY + ['pesquisa/escoamento/d11s_metricas.py'], 'min': 5, 'depois_de': 'd11s_extrair',
     'resultado': 'pesquisa/resultados_d11s/RESULTADOS.md'},
    {'id': 'censo_escoamento', 'nome': 'Censo: escoamento atual x E3 + R2 em todos os pixels (anos de todas as décadas), por estado',
     'cmd': PY + ['pesquisa/escoamento/d9_censo.py'], 'min': 60, 'parcial': True},
    {'id': 'd13_censo', 'nome': 'D13: censo da umidade do solo em todos os pixels (2015-2026), por estado e grade de 0,5 grau',
     'cmd': PY + ['pesquisa/solo/d13_censo.py'], 'min': 60, 'parcial': True},
    {'id': 'd13_extrair', 'nome': 'D13: umidade do solo nos 2.000 pixels (todos os dias 2024-2026 e dia 15 de 1961-2023) x SMAP',
     'cmd': PY + ['pesquisa/solo/d13_extrair.py'], 'min': 60, 'parcial': True},
    {'id': 'd12_estaticos', 'nome': 'D12: entradas fixas do lugar nas 897 bacias (relevo, solo, uso da terra)',
     'cmd': PY + ['pesquisa/escoamento/d12_estaticos.py'], 'min': 60, 'resultado': 'pesquisa/resultados_d12/FONTES.md'},
    {'id': 'd12_extrair', 'nome': 'D12: entradas mês a mês nas 897 bacias (1980-2025)',
     'cmd': PY + ['pesquisa/escoamento/d12_extrair.py'], 'min': 60, 'parcial': True},
    {'id': 'd9b_extrair', 'nome': 'D9-B: 2.000 pixels mês a mês (1961-10/2026), o k do E3 em solo encharcado',
     'cmd': PY + ['pesquisa/escoamento/d9b_extrair.py'], 'min': 40, 'parcial': True},
    {'id': 'd9b_analise', 'nome': 'D9-B: análise e decisão (E3 fica ou E3L)',
     'cmd': PY + ['pesquisa/escoamento/d9b_analise.py'], 'min': 5, 'depois_de': 'd9b_extrair',
     'resultado': 'pesquisa/resultados_d9b/RESULTADOS_A.md'},
    {'id': 'd11_extrair', 'nome': 'D11: escoamento subsuperficial pelos 4 métodos x vazão do CAMELS-BR (1981-2018)',
     'cmd': PY + ['pesquisa/escoamento/d11_extrair.py'], 'min': 30, 'parcial': True},
    {'id': 'd11_metricas', 'nome': 'D11: métricas e decisão do protocolo',
     'cmd': PY + ['pesquisa/escoamento/d11_metricas.py'], 'min': 5, 'depois_de': 'd11_extrair',
     'resultado': 'pesquisa/resultados_d11/RESULTADOS.md'},
    {'id': 'auditoria_geral', 'nome': 'Auditoria geral antes do SAB_V2: bruto x gravado x entregue, 19 variáveis, 1961-2026',
     'cmd': PY + ['pesquisa/auditoria_v2/auditoria_geral.py'], 'min': 60, 'parcial': True,
     'resultado': 'pesquisa/auditoria_v2/AUDITORIA_GERAL.md'},
    {'id': 'metodo_2026_A', 'nome': 'As 16 variáveis: o método de 2026 aplicado a 2021-2025 (contra o BR-DWGD)',
     'cmd': PY + ['pesquisa/validar_metodo_2026.py', 'A'], 'min': 30, 'parcial': True,
     'resultado': 'pesquisa/resultados_metodo_2026/RESULTADOS_A.md'},
    {'id': 'metodo_2026_B', 'nome': 'As 16 variáveis de 2026 contra o GLDAS-2.1 (NASA), régua 2022-2024',
     'cmd': PY + ['pesquisa/validar_metodo_2026.py', 'B'], 'min': 60,
     'resultado': 'pesquisa/resultados_metodo_2026/RESULTADOS_B.md'},
    {'id': 'historico', 'nome': 'O histórico 1961-2025, década por década, contra TerraClimate e CHIRPS',
     'cmd': PY + ['pesquisa/validar_historico.py'], 'min': 30, 'parcial': True,
     'resultado': 'pesquisa/resultados_historico/RESULTADOS.md'},
    {'id': 'por_mes', 'nome': 'Todas as validações abertas por mês do ano (estação chuvosa x seca)',
     'cmd': PY + ['pesquisa/resumo_por_mes.py'], 'min': 5, 'depois_de': ['metodo_2026_B', 'historico'],
     'resultado': 'pesquisa/RESULTADOS_POR_MES.md'},
    {'id': 'metricas', 'nome': 'Todas as métricas, região por região, período e mês (para replicação)',
     'cmd': PY + ['pesquisa/metricas_completas.py'], 'min': 5, 'depois_de': ['metodo_2026_B', 'historico'],
     'resultado': 'pesquisa/METODOS_REPLICACAO.md'},
    {'id': 'multifonte_era5', 'nome': 'O banco contra o ERA5-Land bruto, 1961-2025 (fase 2, emenda 1 do M5)',
     'cmd': PY + ['pesquisa/validar_multifonte.py', 'era5'], 'min': 30, 'parcial': True,
     'resultado': 'pesquisa/resultados_multifonte/RESULTADOS.md'},
    {'id': 'multifonte_gldas20', 'nome': 'O banco contra o GLDAS-2.0, 1961-2014 (fase 2, emenda 1 do M5)',
     'cmd': PY + ['pesquisa/validar_multifonte.py', 'gldas20'], 'min': 30, 'parcial': True,
     'resultado': 'pesquisa/resultados_multifonte/RESULTADOS.md'},
    {'id': 'multifonte_gldas21', 'nome': 'O banco contra o GLDAS-2.1, 2000-2025 (fase 2, emenda 1 do M5)',
     'cmd': PY + ['pesquisa/validar_multifonte.py', 'gldas21'], 'min': 30, 'parcial': True,
     'resultado': 'pesquisa/resultados_multifonte/RESULTADOS.md'},
    {'id': 'multifonte_chuva', 'nome': 'O banco contra PERSIANN-CDR e IMERG (chuva) (fase 2, emenda 1 do M5)',
     'cmd': PY + ['pesquisa/validar_multifonte.py', 'chuva'], 'min': 30, 'parcial': True,
     'resultado': 'pesquisa/resultados_multifonte/RESULTADOS.md'},
    {'id': 'multifonte_mod16', 'nome': 'O banco contra o MOD16 (ET real), 2001-2025 (fase 2, emenda 1 do M5)',
     'cmd': PY + ['pesquisa/validar_multifonte.py', 'mod16'], 'min': 30, 'parcial': True,
     'resultado': 'pesquisa/resultados_multifonte/RESULTADOS.md'},
    {'id': 'brdwgd', 'nome': 'Investigação do BR-DWGD bruto ano a ano (metadados, decomposição da chuva, banco = bruto?)',
     'cmd': PY + ['pesquisa/investigar_brdwgd.py'], 'min': 30, 'parcial': True,
     'resultado': 'pesquisa/resultados_brdwgd/RESULTADOS.md'},
    {'id': 'power', 'nome': 'Auditoria profunda: testemunha NASA POWER (MERRA-2 e CERES/GEWEX), 1981-2025',
     'cmd': PY + ['pesquisa/testemunha_power.py'], 'min': 30,
     'resultado': 'pesquisa/resultados_power/FONTE.md'},
    {'id': 'agua', 'nome': 'Auditoria profunda A3: GRACE e SMAP contra a chuva de cada base',
     'cmd': PY + ['pesquisa/testemunha_agua.py'], 'min': 30, 'parcial': True,
     'resultado': 'pesquisa/resultados_agua/RESULTADOS_A3.md'},
    {'id': 'decisiva_d1', 'nome': 'Análise decisiva D1: pluviômetros estáveis da ANA x grade e referências (2010-2024)',
     'cmd': PY + ['pesquisa/decisiva_d1.py'], 'min': 30, 'parcial': True,
     'resultado': 'pesquisa/resultados_decisiva/RESULTADOS_D1.md'},
    {'id': 'decisiva_d3', 'nome': 'Análise decisiva D3: rede do BR-DWGD (controles da v_3.2.4) x salto da chuva',
     'cmd': PY + ['pesquisa/decisiva_d3.py'], 'min': 60,
     'resultado': 'pesquisa/resultados_decisiva/RESULTADOS_D3.md'},
    {'id': 'decisiva_d5', 'nome': 'D5: pluviômetros da ANA de 2026 x V1.7 (gravada) e V1.8 (proposta)',
     'cmd': PY + ['pesquisa/decisiva_d5.py'], 'min': 60, 'parcial': True,
     'resultado': 'pesquisa/resultados_decisiva/RESULTADOS_D5.md'},
    {'id': 'decisiva_d6', 'nome': 'D6: estações automáticas do INMET (2025-2026) x o banco, todas as variáveis medidas',
     'cmd': PY + ['pesquisa/decisiva_d6.py'], 'min': 60, 'parcial': True,
     'resultado': 'pesquisa/resultados_decisiva/RESULTADOS_D6.md'},
    {'id': 'decisiva_d6c', 'nome': 'D6 (emenda 3): estações convencionais do INMET (2025-2026) x o banco',
     'cmd': PY + ['pesquisa/decisiva_d6.py'], 'env': {'D6_REDE': 'convencionais'}, 'min': 60, 'parcial': True,
     'resultado': 'pesquisa/resultados_decisiva/RESULTADOS_D6C.md'},
    {'id': 'decisiva_d6h', 'nome': 'D6-H: estações estáveis do INMET (2010-2024) x BR-DWGD, ERA5-Land, TerraClimate e POWER',
     'cmd': PY + ['pesquisa/decisiva_d6h.py'], 'min': 90, 'parcial': True,
     'resultado': 'pesquisa/resultados_decisiva/RESULTADOS_D6H.md'},
    # [02/12, pedido do responsável] ensaios curtos com dados reais antes das cadeias longas
    {'id': 'resolucao_ensaio', 'nome': 'Ensaio da resolução: 1 mês de cada fonte (sem gravar resultado)',
     'cmd': PY + ['pesquisa/sensibilidade_resolucao.py'], 'env': {'RESOLUCAO_ENSAIO': '1'}, 'min': 40, 'so_disparo': True},
    {'id': 'cascata_ensaio', 'nome': 'Ensaio da cascata: E1–E5 em 2 dias reais (SAB_SIM/ENSAIO) e testes da E1 só em janeiro',
     'cmd': ['bash', '-c', f'{" ".join(PY)} pesquisa/cascata/sim.py ensaio && CASCATA_ENSAIO=1 {" ".join(PY)} pesquisa/cascata/testes.py E1'],
     'min': 90, 'parcial': True, 'so_disparo': True, 'resultado': 'pesquisa/resultados_cascata/ensaio/E1.md'},
    {'id': 'resolucao', 'nome': 'Sensibilidade à resolução: cada referência na grade do SAB x na resolução nativa',
     'cmd': PY + ['pesquisa/sensibilidade_resolucao.py'], 'min': 30, 'parcial': True,
     'resultado': 'pesquisa/resultados_resolucao/RESULTADOS.md'},
    tarefa_k26(7),                                   # a única década que ainda estava na contagem antiga (v1.8)
    *[tarefa_k26(r, '2026-11-26') for r in (1, 2, 3, 4)],        # 2026 e a previsão, depois da regravação V1.7
    *[tarefa_k26(r, '2026-12-01') for r in (5, 6, 8, 9, 10, 11)],  # o histórico (travado) de novo, no mês seguinte
    {'id': 'd24_dados', 'nome': 'D24 A/B: estações automáticas do INMET 2000–2026 (ZIPs do Drive, dia de 12 a 12 UTC)',
     'cmd': PY + ['pesquisa/chuva/d24_automaticas.py', 'dados'], 'min': 120, 'parcial': True, 'so_disparo': True},
    {'id': 'd24_pixels', 'nome': 'D24 A/B: ERA5-Land 2000–2025, SAB 2026, fator e teto nos pixels das automáticas (só leitura)',
     'cmd': PY + ['pesquisa/chuva/d24_automaticas.py', 'pixels'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'depois_de': 'd24_dados'},
    {'id': 'd24_analise', 'nome': 'D24 A/B: D17 X2c e D21 F1/F2 nas automáticas do INMET, e as decisões',
     'cmd': PY + ['pesquisa/chuva/d24_automaticas.py', 'analise'], 'min': 90, 'so_disparo': True,
     'depois_de': 'd24_pixels', 'resultado': 'pesquisa/resultados_d24/V4.md'},
    {'id': 'd32_sul_ana', 'nome': 'D32: V1.8 da precipitação no Sul × telemétricas da ANA de 2026 (contraprova)',
     'cmd': PY + ['pesquisa/d32_sul_ana.py'], 'min': 120, 'parcial': True, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d32/SUL_ANA.md'},
    {'id': 'd33_parnaiba', 'nome': 'D33: contraprovas do veto do Parnaíba ao M2 (retiradas, vizinhas, poder, 2026)',
     'cmd': PY + ['pesquisa/escoamento/d33_parnaiba.py'], 'min': 150, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d12/D33_PARNAIBA.md'},
    {'id': 'cascata_e0_asset', 'nome': 'D34 E0: asset de simulação SAB_SIM/E0 (base (cópia do SAB_V1 de 2026))',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'E0'], 'min': 60, 'parcial': True, 'so_disparo': True},
    {'id': 'cascata_e0_testes', 'nome': 'D34 E0: testes da etapa (base (cópia do SAB_V1 de 2026)) e veredito',
     'cmd': PY + ['pesquisa/cascata/testes.py', 'E0'], 'min': 150, 'so_disparo': True, 'depois_de_ok': True, 'depois_de': 'cascata_e0_asset',
     'resultado': 'pesquisa/resultados_cascata/VEREDITOS.md'},
    {'id': 'cascata_e1_asset', 'nome': 'D34 E1: asset de simulação SAB_SIM/E1 (precipitação)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'E1'], 'min': 60, 'parcial': True, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': 'cascata_e0_testes'},
    {'id': 'cascata_e1_testes', 'nome': 'D34 E1: testes da etapa (precipitação) e veredito',
     'cmd': PY + ['pesquisa/cascata/testes.py', 'E1'], 'min': 150, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': ['cascata_e1_asset', 'cascata_e0_testes'],
     'resultado': 'pesquisa/resultados_cascata/VEREDITOS.md'},
    {'id': 'cascata_e2_asset', 'nome': 'D34 E2: asset de simulação SAB_SIM/E2 (radiação solar)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'E2'], 'min': 60, 'parcial': True, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': 'cascata_e1_testes'},
    {'id': 'cascata_e2_testes', 'nome': 'D34 E2: testes da etapa (radiação solar) e veredito',
     'cmd': PY + ['pesquisa/cascata/testes.py', 'E2'], 'min': 150, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': ['cascata_e2_asset', 'cascata_e1_testes'],
     'resultado': 'pesquisa/resultados_cascata/VEREDITOS.md'},
    {'id': 'cascata_e3_asset', 'nome': 'D34 E3: asset de simulação SAB_SIM/E3 (velocidade do vento a 2 m)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'E3'], 'min': 60, 'parcial': True, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': 'cascata_e2_testes'},
    {'id': 'cascata_e3_testes', 'nome': 'D34 E3: testes da etapa (velocidade do vento a 2 m) e veredito',
     'cmd': PY + ['pesquisa/cascata/testes.py', 'E3'], 'min': 150, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': ['cascata_e3_asset', 'cascata_e2_testes'],
     'resultado': 'pesquisa/resultados_cascata/VEREDITOS.md'},
    {'id': 'cascata_e4_asset', 'nome': 'D34 E4: asset de simulação SAB_SIM/E4 (escoamento)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'E4'], 'min': 60, 'parcial': True, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': 'cascata_e3_testes'},
    {'id': 'cascata_e4_testes', 'nome': 'D34 E4: testes da etapa (escoamento) e veredito',
     'cmd': PY + ['pesquisa/cascata/testes.py', 'E4'], 'min': 150, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': ['cascata_e4_asset', 'cascata_e3_testes'],
     'resultado': 'pesquisa/resultados_cascata/VEREDITOS.md'},
    {'id': 'cascata_e5_asset', 'nome': 'D34 E5: asset de simulação SAB_SIM/E5 (umidade do solo)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'E5'], 'min': 60, 'parcial': True, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': 'cascata_e4_testes'},
    {'id': 'cascata_e5_testes', 'nome': 'D34 E5: testes da etapa (umidade do solo) e veredito',
     'cmd': PY + ['pesquisa/cascata/testes.py', 'E5'], 'min': 150, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': ['cascata_e5_asset', 'cascata_e4_testes'],
     'resultado': 'pesquisa/resultados_cascata/VEREDITOS.md'},
    # [03/12/2026 21h17, pedido do responsável] registro minucioso para retomar em outra conversa depois da E5
    # (só lê o repositório; disparado pelo encadeamento quando cascata_e5_testes fica ok)
    {'id': 'registro_pos_e5', 'nome': 'Registro pós-E5: tudo o que uma conversa nova precisa para retomar (só leitura)',
     'cmd': PY + ['registro/registro_pos_e5.py'], 'min': 5, 'so_disparo': True,
     'resultado': 'registro/RETOMADA_POS_E5.md'},
    # [02/12/2026 ~22h23, pedido do responsável] sequência automática depois da E5 até o item 4 do plano (para antes
    # de gravar no SAB_V1). Cada passo só começa se o anterior ficou ok; falha ou fim avisam na issue #25.
    {'id': 'pos_e5_desligar', 'nome': 'Pós-E5: desligar o encadeamento a cada 3 h (decisão do responsável)',
     'cmd': ['gh', 'workflow', 'disable', 'rotina_encadear.yml'], 'min': 5, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': 'registro_pos_e5'},
    {'id': 'pos_e5_decidir', 'nome': 'Passo 3: regra do D35 (emendas 1 e 2) nas fichas E1–E5 → λ de cada estrato',
     'cmd': PY + ['pesquisa/cascata/decidir.py'], 'min': 30, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': 'pos_e5_desligar', 'resultado': 'pesquisa/resultados_cascata/DECISAO_V18.md'},
    {'id': 'v18e_ensaio', 'nome': 'Passo 3: ensaio curto da V1.8 estratificada (2 dias reais em SAB_SIM/ENSAIO)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'ensaio_v18e'], 'min': 45, 'parcial': True, 'so_disparo': True,
     'depois_de_ok': True, 'depois_de': 'pos_e5_decidir'},
    {'id': 'v18e_asset', 'nome': 'Passo 3: V1.8 estratificada em SAB_SIM/V18E (todos os dias de 2026)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'V18E'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'depois_de_ok': True, 'depois_de': 'v18e_ensaio'},
    {'id': 'v18e_testes', 'nome': 'Passo 3: testes da V1.8 estratificada contra a E0 (mesmo quadro do D35)',
     'cmd': PY + ['pesquisa/cascata/testes.py', 'V18E'], 'min': 150, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': 'v18e_asset', 'resultado': 'pesquisa/resultados_cascata/V18E.md'},
    # [03/12 ~09h45, decisão 2 do responsável no cartão de 09h33] D26: V1.8 estratificada com transição suave nas
    # divisas, depois que a V18E e os testes dela terminarem (cadeia própria, disparada à mão).
    {'id': 'v18s_ensaio', 'nome': 'Passo 3 + D26: ensaio da V1.8 estratificada com transição suave (2 dias em SAB_SIM/ENSAIO)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'ensaio_v18s'], 'min': 45, 'parcial': True, 'so_disparo': True,
     'depois_de_ok': True, 'depois_de': 'v18e_testes'},
    {'id': 'v18s_asset', 'nome': 'Passo 3 + D26: V1.8 estratificada com transição suave em SAB_SIM/V18S (todos os dias de 2026)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'V18S'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'depois_de_ok': True, 'depois_de': 'v18s_ensaio'},
    {'id': 'v18s_testes', 'nome': 'Passo 3 + D26: testes da V1.8 com transição suave contra a E0 (quadro do D35 e degraus nas divisas)',
     'cmd': PY + ['pesquisa/cascata/testes.py', 'V18S'], 'min': 150, 'so_disparo': True, 'depois_de_ok': True,
     'depois_de': 'v18s_asset', 'resultado': 'pesquisa/resultados_cascata/V18S.md'},
    # [02/12/2026 ~23h, cartão do responsável "Fixar e rodar a fase A"] D35 emenda 3: modelos alternativos nos estratos
    # que pioram, só nos pontos de estação (lê a E0 do cache da cascata; nada é exportado no Earth Engine). Cadeia própria.
    {'id': 'alternativas_fase_a', 'nome': 'D35 emenda 3, fase A: modelos alternativos por estrato nos pontos (só leitura)',
     'cmd': PY + ['pesquisa/cascata/alternativas.py'], 'min': 180, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_alternativas/FASE_A.md'},
    {'id': 'd10_etapa2', 'nome': 'D10 etapa 2: degraus no histórico (8 variáveis das estações; SAB, TerraClimate e ERA5-Land no ponto, 1961–2026)',
     'cmd': PY + ['pesquisa/d10/d10_etapa2.py'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d10/ETAPA2.md'},
    # [03/12] K16 no GitHub (autorizado em 03/12, 05h27): identidade do envio por e-mail com o painel 2026.12.3. Só lê o
    # Earth Engine; exporta CSV de teste para o Drive, como a rotina do e-mail. Só roda disparada pelo nome (so=k16).
    {'id': 'k16', 'nome': 'K16: o envio por e-mail entrega o mesmo arquivo do painel 2026.12.3? (casos A1-A8, B1, B2, E1, R7)',
     'cmd': PY + ['rotinas/k16/rodar_k16.py'], 'min': 210, 'so_disparo': True, 'resultado': 'rotinas/resultados/k16/'},
    {'id': 'd36_fator_clima', 'nome': 'D36: fator da precipitação e da radiação por clima, clima × região e pixel × por região (2026)',
     'cmd': PY + ['pesquisa/d36_fator_clima.py'], 'min': 60, 'so_disparo': True, 'resultado': 'pesquisa/resultados_d36/FATOR_CLIMA.md'},
    {'id': 'cascata_historico', 'nome': 'D34/D35: cascata do histórico 1961–2025 (escoamento, ET real, umidade do solo) nas bacias e pontos',
     'cmd': PY + ['pesquisa/cascata/historico.py'], 'min': 90, 'so_disparo': True, 'resultado': 'pesquisa/resultados_cascata/HISTORICO.md'},
    {'id': 'd31_sul', 'nome': 'D31: por que a V1.8 piora a precipitação no Sul (diagnóstico)',
     'cmd': PY + ['pesquisa/d31_sul.py'], 'min': 40, 'so_disparo': True, 'resultado': 'pesquisa/resultados_d31/SUL.md'},
    {'id': 'd30_continuo', 'nome': 'D30: fator contínuo no espaço × fator por região, validação cruzada por blocos de 5° (2026)',
     'cmd': PY + ['pesquisa/d30_fator_continuo.py'], 'min': 40, 'so_disparo': True, 'resultado': 'pesquisa/resultados_d30/CONTINUO.md'},
    {'id': 'd29_incerteza', 'nome': 'D29: incerteza das decisões (bootstrap por blocos, Holm, limite ±50%)',
     'cmd': PY + ['pesquisa/d29_incerteza.py'], 'min': 60, 'so_disparo': True,
     'depois_de': ['d12_d14_v4', 'd13_v4', 'd22_etapaB', 'd25_estacoes'],
     'resultado': 'pesquisa/resultados_d29/INCERTEZA.md'},
    # [03/12] K1-K7 RECONSTRUÍDAS (o código original de 20/10/2026 se perdeu): reproduzir os números do roteiro, parte
    # A.3. Só leitura no Earth Engine. Só rodam disparadas pelo nome, depois do "pode" do responsável para rodar.
] + [{'id': f'k1k7_{n}', 'nome': f'K1-K7 reconstruídas: {d}',
      'cmd': PY + ['entrega/base_07/validacoes/K1_K7_reconstrucao.py'],
      'env': {'K1K7_PARTES': partes, 'K1K7_SAIDA': f'rotinas/resultados/k1_k7/{n}',
              'K1K7_CACHE': 'grandes/cache_K1_K7'},
      'min': m, 'so_disparo': True, 'resultado': f'rotinas/resultados/k1_k7/{n}/K1_K7_esperado_x_obtido.csv'}
     for n, partes, m, d in (
         ('grade', 'K1d,K1a,K1c,K6', 180, 'pixels de borda (K1d, K1a, K1c) e escoamento (K6), grade inteira'),
         ('k4', 'K4', 15, 'completude e atraso das rodadas do GFS (K4)'),
         ('k2k5', 'K2,K5', 200, 'GFS por versão (K2) e precipitação da previsão na seca (K5)'),
         ('k3', 'K3a,K3b', 150, 'prazos dentro da faixa (K3a) e janela da precipitação (K3b)'),
         ('k7', 'K7', 90, 'temperatura máxima da previsão com a matriz V1 (K7)'))]

# [03/12/2026 ~09h50, pedido do responsável: "Deixa tudo atualizado no GitHub, tudo automatizado lá tbm, avisar somente
# se der erro e ou terminar"] SEQUÊNCIA AUTOMÁTICA PÓS-V18E. Quando a v18e_testes fica ok, a própria fila (gancho no fim
# de cada tarefa, abaixo) e o encadeamento a cada 3 h disparam a cadeia SEQ_V18S (linha autorizada em
# rotinas/conferencia/encadeamento.json). Nela cada passo só começa se o anterior ficou ok (depois_de_ok); falha para a
# cadeia e avisa na issue #25; o último passo comenta o resumo e desliga o encadeamento de novo. Fora dela: gravar no
# SAB_V1, o PR do sab_pedido, cancelar a resolução e o SAB_V2 (esperam o "pode" do responsável).
# K17 e K19 rodam COMO ESTÃO (somente leitura; trava delas mesmas), fora da janela do motor (fora_motor_min).
TAREFAS += [
    {'id': 'd36_litoral', 'nome': 'D36 refeito com o litoral novo, só para o registro (decisão 4, 03/12 09h35; sem Earth Engine)',
     'cmd': PY + ['pesquisa/d36_fator_clima.py'], 'min': 60, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d36/FATOR_CLIMA.md'},
    {'id': 'k17', 'nome': 'K17 v4 como está: validação final do SAB (somente leitura)',
     'cmd': PY + ['rotinas/k17_k19/rodar.py', 'K17'], 'min': 90, 'fora_motor_min': 90, 'so_disparo': True,
     'resultado': 'rotinas/resultados/k17/'},
    {'id': 'k19', 'nome': 'K19 v4 como está: auditoria profunda do SAB (somente leitura)',
     'cmd': PY + ['rotinas/k17_k19/rodar.py', 'K19'], 'min': 200, 'fora_motor_min': 180, 'so_disparo': True,
     'resultado': 'rotinas/resultados/k19/'},
    # [03/12 ~10h25, pedido do responsável: "todas as métricas ... com os erros, correlação e etc"] métricas completas
    # (viés, |viés|, MAE, RMSE, ubRMSE, r, KGE com r/β/γ, NSE; diária e mensal) de E0, V18E e V18S com os pares dos
    # testes da cascata (caches do artefato; o que faltar é lido no Earth Engine, só leitura)
    {'id': 'metricas_completas', 'nome': 'Métricas completas E0 × V18E × V18S por variável e região (só leitura)',
     'cmd': PY + ['pesquisa/cascata/metricas.py', 'completas'], 'min': 150, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_cascata/METRICAS_COMPLETAS.md'},
    # [03/12 ~14h45, pedido do responsável: "Faça o máximo de testes possíveis"] MODIS Terra (LST) e MOD16 (ET) na
    # resolução nativa sem esgotar o tempo: exportação em lote (CSV no Drive) e quadrados de 2°; corrige o nome da média
    # nativa de uma banda. Disparada pelo encadeamento depois da sequência da V1.8 (não compete com ela)
    {'id': 'resolucao_modis', 'nome': 'Resolução nativa do MODIS Terra e do MOD16 por exportação em lote e quadrados de 2°',
     'cmd': PY + ['pesquisa/resolucao_modis.py'], 'min': 120, 'parcial': True, 'so_disparo': True, 'max_parciais': 40,
     'resultado': 'pesquisa/resultados_resolucao/RESULTADOS.md'},
    # [03/12, pedido do responsável: "Faça o máximo de testes possíveis" e "Eu tenho já cadastro nesse site da nasa"]
    # 3ª forma: o AppEEARS da NASA calcula a média nativa por estado (conta só pelos segredos EARTHDATA_USERNAME e
    # EARTHDATA_PASSWORD; sem eles, pula com aviso e sai com 0). Disparada pelo encadeamento depois de resolucao_modis
    {'id': 'resolucao_appeears', 'nome': 'Resolução nativa do MODIS Terra e do MOD16 pelo AppEEARS da NASA (3ª forma)',
     'cmd': PY + ['pesquisa/resolucao_appeears.py'], 'min': 60, 'parcial': True, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_resolucao/APPEEARS.md'},
    {'id': 'appeears_login', 'nome': 'Teste rápido do login no AppEEARS com os segredos do repositório (só entra e sai)',
     'cmd': PY + ['pesquisa/resolucao_appeears.py', '--login'], 'min': 2, 'so_disparo': True, 'sem_vez': True},
    # [04/12 ~01h, "pode seguir" do responsável] SAB_V2 pelo D35 (sem gravar nada): a análise do D24 refeita guardando a
    # tabela por estação (F2 e extremos), depois o quadro do D35 de M2, U0T, F2 e X2c (pesquisa/sab_v2/d35_sab_v2.py)
    {'id': 'd24_por_estacao', 'nome': 'D24 refeito guardando a tabela por estação (F2 e extremos para o D35 do SAB_V2)',
     'cmd': PY + ['pesquisa/chuva/d24_automaticas.py', 'analise'], 'min': 90, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d24/por_estacao.csv'},
    {'id': 'sab_v2_d35', 'nome': 'D35 do SAB_V2 com os dados que já existem: M2, U0T, F2 e extremos (sem Earth Engine)',
     'cmd': PY + ['pesquisa/sab_v2/d35_sab_v2.py'], 'min': 15, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_sab_v2/D35_SAB_V2.md'},
    # [04/12] conferência da V1.8 GRAVADA (SAB_V1 de 2026 igual ao SAB_SIM/V18S, pixel a pixel); disparada pelo
    # encadeamento depois da tarefa de gravação (gravar_v18, que só existe depois do "pode gravar"), junto com a K16
    {'id': 'conferencia_v18_gravada', 'nome': 'Conferência da V1.8 gravada: SAB_V1 de 2026 igual ao SAB_SIM/V18S (só leitura)',
     'cmd': PY + ['pesquisa/conferencias/conferir_gravacao_v18.py'], 'min': 90, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_gravacao_v18/CONFERENCIA.md'},
    # [04/12 ~01h04, pedido do responsável: "pode por na fila a umidade"] ficha 5 / emenda 1 do D13: porosidade do
    # ponto × da grade (desempate do U0T: V4 melhora, E5 piora), GLDAS por década 1961–2025 e degrau de 2015. Só leitura
    {'id': 'solo_porosidade_gldas', 'nome': 'Umidade do solo antes do SAB_V2: porosidade ponto × grade, GLDAS por década e degrau de 2015',
     'cmd': PY + ['pesquisa/solo/conferir_porosidade_gldas.py'], 'min': 120, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d13/CONFERENCIA_POROSIDADE_GLDAS.md'},
    # [04/12 ~01h50, "Pode, salve tudo, colocar rodar tudo no GitHub, qualquer erro e conclusão notificar"] D35, emenda 5:
    # tratamento individual do que piora (regras fixadas antes no PROTOCOLO_D35_EVIDENCIAS.md); só leitura, nada gravado
    {'id': 'solo_degrau_2015', 'nome': 'Umidade do solo: degrau de 2015 (placebo 2005–2020) e viés seco contra o GLDAS, ponto a ponto',
     'cmd': PY + ['pesquisa/solo/degrau_2015_vies_seco.py'], 'min': 15, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d13/DEGRAU_2015_VIES_SECO.md'},
    {'id': 'sab_v2_tratamento_m2', 'nome': 'SAB_V2: M2 com recuo por região hidrográfica (escolha no V4, conferência em 2026)',
     'cmd': PY + ['pesquisa/sab_v2/d35_tratamentos.py', 'M'], 'min': 15, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_sab_v2/TRATAMENTO_M2.md'},
    {'id': 'sab_v2_tratamentos_fx', 'nome': 'SAB_V2: F2 tratado (F2o/F2r) e extremos QM/QMc/LOCI, escolha e conferência separadas',
     'cmd': PY + ['pesquisa/sab_v2/d35_tratamentos.py', 'FX'], 'min': 120, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_sab_v2/TRATAMENTO_F2_EXTREMOS.md'},
    # [04/12 ~07h00] pedido do responsável ("todos os resultados detalhados"): o FX das 02h36 não guardou os quadros da
    # escolha do F2 por estrato. Só leitura; mesma conta, mesmas metades; só escreve os quadros (regras não mudam).
    {'id': 'sab_v2_f2_escolha', 'nome': 'SAB_V2: quadros da escolha do F2/F2o/F2r por região e clima (só saída)',
     'cmd': PY + ['pesquisa/sab_v2/d35_tratamentos.py', 'F'], 'min': 90, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_sab_v2/TRATAMENTO_F2_ESCOLHA.md'},
    # [04/12 ~07h45] emenda 6 do D35 (regras fixadas antes): F2h, F2reg, QMf, QMfc, LOCI95c. Só leitura.
    {'id': 'sab_v2_e6', 'nome': 'SAB_V2: emenda 6 (F2h, F2reg, QMf, QMfc, LOCI95c), escolha e conferência separadas',
     'cmd': PY + ['pesquisa/sab_v2/d35_tratamentos.py', 'E6'], 'min': 120, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_sab_v2/E6_F_X.md'},
    # [04/12 ~10h50] emenda 7 do D35 (regras fixadas antes, commit 67fec45): F2hc, F2oc, F2w, F2t, F7reg; QMfc90, QMfc95,
    # QMc95, LOCI90c, X7reg; divisão principal (semente 20261204) e sensibilidade (20261205). Só leitura.
    {'id': 'sab_v2_e7', 'nome': 'SAB_V2: emenda 7 (F7 e X7, tratamentos individuais por região), escolha e conferência',
     'cmd': PY + ['pesquisa/sab_v2/d35_tratamentos.py', 'E7'], 'min': 180, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_sab_v2/E7_F_X.md'},
    # [04/12 ~02h20] gravação da V1.8 no SAB_V1 (rotinas/gravacao/gravar_v18.py), PREPARADA: o ensaio só lê; backup,
    # conferência do backup e troca param sozinhos sem o "pode gravar" (rotinas/gravacao/AUTORIZACAO_GRAVAR_V18.txt),
    # sem o backup conferido e sem o motor diário aceitando a V1.8 (sab-motor V1.7b). Fora da janela do motor.
    {'id': 'gravar_v18_ensaio', 'nome': 'Gravação da V1.8: ensaio (só lê: o que seria trocado, dias iguais à E0, motor)',
     'cmd': PY + ['rotinas/gravacao/gravar_v18.py', 'ensaio'], 'min': 30, 'so_disparo': True,
     'resultado': 'rotinas/gravacao/GRAVAR_V18.md'},
    {'id': 'gravar_v18_backup', 'nome': 'Gravação da V1.8: cópia de segurança das imagens de 2026 (SAB_BACKUP_2026_V17)',
     'cmd': PY + ['rotinas/gravacao/gravar_v18.py', 'backup'], 'min': 120, 'parcial': True, 'so_disparo': True,
     'fora_motor_min': 120, 'resultado': 'rotinas/gravacao/GRAVAR_V18.md'},
    {'id': 'gravar_v18_conferir_backup', 'nome': 'Gravação da V1.8: conferência da cópia de segurança',
     'cmd': PY + ['rotinas/gravacao/gravar_v18.py', 'conferir_backup'], 'min': 60, 'so_disparo': True,
     'depois_de': 'gravar_v18_backup', 'depois_de_ok': True,      # [04/12 14h00] não conferir antes de haver cópia
     'resultado': 'rotinas/gravacao/GRAVAR_V18.md'},
    {'id': 'gravar_v18', 'nome': 'Gravação da V1.8: troca dos dias provisórios ERA5 de 2026 no SAB_V1 (de SAB_SIM/V18S)',
     'cmd': PY + ['rotinas/gravacao/gravar_v18.py', 'trocar'], 'min': 180, 'parcial': True, 'so_disparo': True,
     'depois_de': 'gravar_v18_conferir_backup', 'depois_de_ok': True,
     'fora_motor_min': 180, 'resultado': 'rotinas/gravacao/GRAVAR_V18.md'},
    # [06/12 ~16h, "seguir com 1" do responsável] V1.8 diária: leva os dias provisórios ERA5 novos (V1.7, do motor V1.7b)
    # para a V1.8 com a mesma conta da gravação de 04/12. ensaio e prova só leem / gravam no SAB_SIM; 'rodar' (SAB_V1)
    # só com o "pode gravar" em rotinas/gravacao/AUTORIZACAO_V18_DIARIO.txt.
    {'id': 'v18d_ensaio', 'nome': 'V1.8 diária: ensaio (lista os dias novos V1.7 de 2026; só lê)',
     'cmd': PY + ['rotinas/gravacao/v18_diario.py', 'ensaio'], 'min': 10, 'so_disparo': True,
     'resultado': 'rotinas/gravacao/GRAVAR_V18.md'},
    {'id': 'v18d_prova', 'nome': 'V1.8 diária: prova (refaz 2 dias já gravados e compara com a V18S; grava só no SAB_SIM)',
     'cmd': PY + ['rotinas/gravacao/v18_diario.py', 'prova'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'depois_de': 'v18d_ensaio', 'resultado': 'rotinas/gravacao/GRAVAR_V18.md'},
    {'id': 'v18d_rodar', 'nome': 'V1.8 diária: troca dos dias novos no SAB_V1 (só com o "pode gravar")',
     'cmd': PY + ['rotinas/gravacao/v18_diario.py', 'rodar'], 'min': 120, 'parcial': True, 'so_disparo': True,
     'fora_motor_min': 120, 'resultado': 'rotinas/gravacao/GRAVAR_V18.md'},
    # [08/12 ~14h, D35 emenda 9; "Faça todos os testes para a gravação anterior do v2 e vamos finalizar isso hoje"]
    # V1.9 = V18S com a precipitação do Sul sem fator (S7) e o fator pela metade no NE e CO (P8). Grava SÓ no
    # SAB_SIM/V19S; sem_vez para não esperar o D37 (o D37 só lê; a V19S só escreve no SAB_SIM).
    {'id': 'v19s_ensaio', 'nome': 'V1.9: ensaio (2 dias em SAB_SIM/ENSAIO; só SAB_SIM)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'ensaio_v19s'], 'min': 45, 'parcial': True, 'so_disparo': True, 'sem_vez': True},
    {'id': 'v19s_asset', 'nome': 'V1.9: todos os dias de 2026 em SAB_SIM/V19S (a partir da E0; só SAB_SIM)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'V19S'], 'min': 120, 'parcial': True, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19s_ensaio', 'depois_de_ok': True},
    {'id': 'v19s_tecnica', 'nome': 'V1.9: conferência técnica V19S × V18S × E0 (emenda 9; só lê)',
     'cmd': PY + ['pesquisa/cascata/v19.py', 'tecnica'], 'min': 60, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19s_asset', 'depois_de_ok': True, 'resultado': 'pesquisa/resultados_cascata/V19_TECNICA.md'},
    {'id': 'v19s_testes', 'nome': 'V1.9: testes da cascata contra a V1.8 (quadro do D35, degraus; só lê)',
     'cmd': PY + ['pesquisa/cascata/testes.py', 'V19S'], 'min': 150, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19s_tecnica', 'depois_de_ok': True, 'resultado': 'pesquisa/resultados_cascata/V19S.md'},
    # [11/12] a prova da V1.9 diária passa a ser contra a SAB_SIM/V19R (gravação apontada para a V19R; revisão do decisor-sab)
    {'id': 'v19d_prova', 'nome': 'V1.9 diária: prova (refaz 2 dias pelo caminho diário e compara com a V19R; grava só no SAB_SIM)',
     'cmd': PY + ['rotinas/gravacao/v18_diario.py', 'prova19'], 'env': {'GRAVAR_VERSAO': 'V1.9', 'GRAVAR_SIM': 'V19R'},
     'min': 60, 'parcial': True, 'so_disparo': True,
     'sem_vez': True, 'depois_de': 'v19r_asset', 'depois_de_ok': True, 'resultado': 'rotinas/gravacao/GRAVAR_V19.md'},
    {'id': 'v19s_decisao', 'nome': 'V1.9: decisão pela regra da emenda 9 (V1.8 → V1.9 por região; só lê)',
     'cmd': PY + ['pesquisa/cascata/v19.py', 'estatistica'], 'min': 150, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19s_testes', 'depois_de_ok': True, 'resultado': 'pesquisa/resultados_cascata/V19_DECISAO.md'},
    # [08/12 ~14h, D35 emenda 10; "Aonde piora vamos tratar de forma individual conforme a literatura..."] onde a V1.9
    # ainda piora: tratamento por célula região × clima (só lê); os aceitos vão juntos à SAB_SIM/V19T (só SAB_SIM).
    {'id': 'v19_trat', 'nome': 'V1.9: onde ainda piora e o tratamento individual (emenda 10; só lê)',
     'cmd': PY + ['pesquisa/cascata/v19_trat.py'], 'min': 150, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19s_decisao', 'depois_de_ok': True, 'resultado': 'pesquisa/resultados_cascata/V19_TRATAMENTOS.md'},
    {'id': 'v19t_ensaio', 'nome': 'V1.9 tratada: ensaio (2 dias em SAB_SIM/ENSAIO)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'ensaio_v19t'], 'min': 45, 'parcial': True, 'so_disparo': True,
     'sem_vez': True, 'depois_de': 'v19_trat', 'depois_de_ok': True},
    {'id': 'v19t_asset', 'nome': 'V1.9 tratada: todos os dias de 2026 em SAB_SIM/V19T (só SAB_SIM)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'V19T'], 'min': 120, 'parcial': True, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19t_ensaio', 'depois_de_ok': True},
    {'id': 'v19t_tecnica', 'nome': 'V1.9 tratada: conferência técnica (só lê)',
     'cmd': PY + ['pesquisa/cascata/v19.py', 'tecnica'], 'env': {'V19_ETAPA': 'V19T'}, 'min': 60, 'so_disparo': True,
     'sem_vez': True, 'depois_de': 'v19t_asset', 'depois_de_ok': True, 'resultado': 'pesquisa/resultados_cascata/V19T_TECNICA.md'},
    {'id': 'v19t_testes', 'nome': 'V1.9 tratada: testes da cascata contra a V1.8 (só lê)',
     'cmd': PY + ['pesquisa/cascata/testes.py', 'V19T'], 'min': 150, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19t_tecnica', 'depois_de_ok': True, 'resultado': 'pesquisa/resultados_cascata/V19T.md'},
    {'id': 'v19t_decisao', 'nome': 'V1.9 tratada: decisão pela regra da emenda 9 (só lê)',
     'cmd': PY + ['pesquisa/cascata/v19.py', 'estatistica'], 'env': {'V19_ETAPA': 'V19T'}, 'min': 150,
     'so_disparo': True, 'sem_vez': True, 'depois_de': 'v19t_testes', 'depois_de_ok': True,
     'resultado': 'pesquisa/resultados_cascata/V19T_DECISAO.md'},
    # [09/12, D35 emenda 12] V1.9 REVISTA: todas as regiões e variáveis, máximo de dados (corte 30/11/2026), cinco regras
    # de homogeneidade e peso das redes pela colocação tripla. Só leitura, menos o SAB_SIM/V19R. Nada no SAB_V1.
    {'id': 'v19r_baixar', 'nome': 'V1.9 revista: ANA telemétricas do Brasil (01/01–30/11/2026) e pluviômetros do D17 (sem Earth Engine)',
     'cmd': PY + ['pesquisa/cascata/v19r.py', 'baixar'], 'min': 60, 'parcial': True, 'so_disparo': True, 'sem_vez': True},
    {'id': 'v19r_extrair', 'nome': 'V1.9 revista: E0, V18S e CHIRPS nos pontos de todas as redes (só leitura)',
     'cmd': PY + ['pesquisa/cascata/v19r.py', 'extrair'], 'min': 60, 'parcial': True, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19r_baixar', 'depois_de_ok': True},
    {'id': 'v19r_analise', 'nome': 'V1.9 revista: escolha e conferência por célula, duas leituras (só leitura)',
     'cmd': PY + ['pesquisa/cascata/v19r.py', 'analise'], 'min': 200, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19r_extrair', 'depois_de_ok': True, 'resultado': 'pesquisa/resultados_cascata/V19R_REVISAO.md'},
    {'id': 'v19r_ensaio', 'nome': 'V1.9 revista: ensaio (2 dias em SAB_SIM/ENSAIO; só SAB_SIM)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'ensaio_v19r'], 'min': 45, 'parcial': True, 'so_disparo': True,
     'sem_vez': True, 'depois_de': 'v19r_analise', 'depois_de_ok': True},
    {'id': 'v19r_asset', 'nome': 'V1.9 revista: todos os dias de 2026 em SAB_SIM/V19R (a partir da E0; só SAB_SIM)',
     'cmd': PY + ['pesquisa/cascata/sim.py', 'V19R'], 'min': 120, 'parcial': True, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19r_ensaio', 'depois_de_ok': True,
     # [12/12 ~01h, "Teste mandar 3 por vez se estourar o limite voltamos a 1 por vez" do responsável] só esta montagem;
     # [12/12 01h10, "Já que 3 deu certo vai de 5 por vez" / "Quando 3 acabar enviar mais 5"] 5 abertas
     # [12/12 01h15, "Esse delay que me mata"] consulta a cada 10 s; [12/12 01h20, "Reduza o tempo a cada 5 segundos"] 5 s
     # [12/12 01h31, "Está com muito delay ainda o que consegue fazer?"] lista completa de tarefas no máximo a cada 60 s
     'env': {'EE_MAX_ABERTAS': '5', 'EE_ESPERA_S': '5', 'EE_LISTA_S': '60'}},
    {'id': 'v19r_conferir', 'nome': 'V1.9 revista: conferência V19R × V1.8 em todas as estações, guarda do Brasil (só leitura)',
     'cmd': PY + ['pesquisa/cascata/v19r.py', 'conferir'], 'min': 60, 'parcial': True, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19r_asset', 'depois_de_ok': True, 'resultado': 'pesquisa/resultados_cascata/V19R_DECISAO.md'},
    # [10/12 17h04, "Pode escrever a conferência técnica da V19R ... e rodá-la só lendo o SAB_SIM/V19R que já existe"
    # do responsável] emenda 12 do D35: T1 bandas não tratadas = V18S, T2 conta do U0b longe das divisas, T3 pixels.
    # Só lê o Earth Engine (sem exportação; por isso sem_vez). Resultado sempre em V19R_TECNICA.md (sai com 0).
    {'id': 'v19r_tecnica', 'nome': 'V1.9 revista: conferência técnica V19R × V18S (emenda 12; só lê)',
     'cmd': PY + ['pesquisa/cascata/v19r.py', 'tecnica'], 'min': 60, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'v19r_asset', 'depois_de_ok': True, 'resultado': 'pesquisa/resultados_cascata/V19R_TECNICA.md'},
    # [09/12 18h36, "Pode criar a tarefa d39_evaonline na fila" do responsável] EVAonline (Zenodo 10.5281/zenodo.19339254)
    # × automáticas do INMET: só leitura, sem Earth Engine (por isso sem_vez); usa o cache do D37 M1 (grandes/d37_m1).
    # Critérios fixados antes de ver os dados: pesquisa/resultados_d39_evaonline/CRITERIOS.md.
    {'id': 'd39_evaonline', 'nome': 'D39 EVAonline: ZIP do Zenodo (md5, colunas, cidades) e evapotranspiração de referência × automáticas do INMET até 2020 (só leitura)',
     'cmd': PY + ['pesquisa/sab_v2/d39_evaonline.py'], 'min': 60, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_d39_evaonline/EVAONLINE.md'},
    # [11/12 16h00, item 8 do "Pode tudo" do responsável] D39: cota e ocupação do clima-492922 (só leitura no EE)
    {'id': 'd39_cota_ee', 'nome': 'D39: cota e ocupação do Earth Engine no clima-492922 e tipo de pixel da SAB_V1 (só leitura)',
     'cmd': PY + ['pesquisa/sab_v2/d39_cota_ee.py'], 'min': 30, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_d39/COTA_EE.md'},
    # [11/12 20h22, "Pode os três" do responsável, item 3] SAB_V2 (B9): teste de quantas bandas cabem numa imagem.
    # Grava UMA imagem de teste (248 bandas, 1° x 1°) só em SAB_SIM/TESTE_BANDAS_V2_2026_01 e a APAGA no fim; lê o SAB_V1
    # (janeiro de 2026) só para ler. Disparada pelo encadeamento.json depois das 4 etapas da V1.9 ok. Sem sem_vez: exporta,
    # então espera a vez (uma exportação por vez).
    {'id': 'd39_teste_bandas', 'nome': 'SAB_V2 (B9): teste de 248 bandas numa imagem em SAB_SIM/TESTE_BANDAS_V2_2026_01, apagada no fim',
     'cmd': PY + ['pesquisa/sab_v2/d39_teste_bandas.py'], 'min': 110, 'fora_motor_min': 90, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d39/TESTE_BANDAS.md'},
    # [14/12/2026, "pode conforme o recomendado" do responsável] SAB_V2 (B9, escolha 16A): teste de gravação de 1 a 3 dias a 16 bits
    # com escala (grade lida do SAB_V1 (452 x 391)), lendo sizeBytes e a cota do Earth Engine antes, com o asset presente e depois de
    # apagar. Grava só em SAB_SIM/TESTE_B9_16BITS e o APAGA no fim; lê o SAB_V1 (janeiro de 2026) só para ler. Só roda
    # disparada pelo nome (so=d39_teste_b9), com o "pode gravar" próprio do responsável (regra 3); fora do encadeamento.json.
    # Sem env: 3 dias e float32 desligado (a escolha do float32 fica para o "pode gravar"). Sem sem_vez: exporta, espera a vez.
    {'id': 'd39_teste_b9', 'nome': 'SAB_V2 (B9, 16A): teste de 1 a 3 dias a 16 bits em SAB_SIM/TESTE_B9_16BITS, apagado no fim',
     'cmd': PY + ['pesquisa/sab_v2/d39_teste_b9.py'], 'min': 110, 'fora_motor_min': 90, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d39/TESTE_B9.md'},
    # [16/12/2026 ~08h38, "Pode pôr na fila" do responsável (cartão "Posso pôr na fila a tarefa que mede o relevo, sem
    # disparar?")] D39, pendências 6 e 7 da auditoria de 16/12: mede o relevo do pixel de 0,1° (GMTED mea e be75, SRTM 90 m e
    # 30 m) e o da estação (cadastro do INMET × SRTM 30 m no ponto, em 500 m e modelo do pixel). SÓ LEITURA no Earth Engine
    # (getInfo; nada exporta nem grava), por isso sem_vez; baixa o "BDMEP conv.zip" do Drive do responsável (só leitura) para
    # cache_d39_relevo/, fora das pastas que a fila sobe. Só roda disparada pelo nome (so=d39_relevo), com "pode" próprio;
    # fora do encadeamento.json. Código revisado pelo decisor-sab (commit a732cc7).
    {'id': 'd39_relevo', 'nome': 'D39: relevo do pixel de 0,1° e da estação (GMTED, SRTM 90 m e 30 m × cadastro do INMET; só leitura)',
     'cmd': PY + ['pesquisa/sab_v2/d39_relevo.py'], 'min': 90, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_d39/RELEVO.md'},
    # [16/12/2026 ~08h44, "Pode pôr na fila a tarefa d39_teste_bandas_496..." do responsável; script do "pode" de ~08h26,
    # commit dc42f5d8] SAB_V2: 496 bandas (16 x 31 dias) numa imagem da grade inteira no SAB_SIM/TESTE_496_*, apagada no fim;
    # plano B (2 x 248) só se a A for NÃO COUBE, na mesma rodada. Grava: só roda disparada pelo nome (so=d39_teste_bandas_496),
    # com o "pode gravar" próprio do responsável (regra 3) e o "pode" do disparo; fora do encadeamento.json. Sem sem_vez.
    {'id': 'd39_teste_bandas_496', 'nome': 'SAB_V2: teste de 496 bandas numa imagem da grade inteira em SAB_SIM/TESTE_496_*, apagado no fim',
     'cmd': PY + ['pesquisa/sab_v2/d39_teste_bandas_496.py'], 'min': 200, 'fora_motor_min': 320, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d39/TESTE_BANDAS_496.md'},
    # [09/12, pedido do responsável] cobertura do CHIRPS em 2026 (diagnóstico do v19r_extrair; só leitura)
    {'id': 'chirps_cobertura', 'nome': 'Cobertura do CHIRPS em 2026: última data e imagens por mês (só leitura)',
     'cmd': PY + ['pesquisa/cascata/chirps_cobertura.py'], 'min': 15, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_cascata/CHIRPS_COBERTURA.md'},
    # [08/12, D35 emenda 9] GRAVAÇÃO DA V1.9 (mesmo caminho da V1.8, GRAVAR_VERSAO=V1.9). O ensaio só lê; backup, troca e
    # V1.9 diária PARAM sozinhos sem "pode gravar" em rotinas/gravacao/AUTORIZACAO_GRAVAR_V19.txt (e _V19_DIARIO.txt) e
    # sem o motor aceitando 'V1.9'. Desfazer: gravar_v18.py voltar com GRAVAR_VERSAO=V1.9 (volta à V1.8).
    # [11/12, "apontar a gravação para a V19R (sem gravar)" do responsável] a V1.9 gravada vem da SAB_SIM/V19R (emenda 12 do
    # D35), não mais da V19S: GRAVAR_SIM=V19R em todas as tarefas abaixo. [11/12 ~20h, "pode corrigir os dois"] o Sul voltou à
    # V1.8 (só o Sudeste recebe a U0b; ids 'v4_sem_sul'). [12/12, "pode corrigir a trava"] backup, troca e V1.9 diária só
    # depois de v19r_conferir, v19r_tecnica e v19d_prova ok E mais novas que o último v19r_asset (depois_de_mais_novo_que);
    # a troca ainda confere os ids de cada imagem da V19R (gravar_v18.py).
    {'id': 'gravar_v19_ensaio', 'nome': 'Gravação da V1.9: ensaio (só lê: o que seria trocado, dias iguais à V18S, motor)',
     'cmd': PY + ['rotinas/gravacao/gravar_v18.py', 'ensaio'], 'env': {'GRAVAR_VERSAO': 'V1.9', 'GRAVAR_SIM': 'V19R'}, 'min': 30,
     'so_disparo': True, 'sem_vez': True, 'resultado': 'rotinas/gravacao/GRAVAR_V19.md'},
    {'id': 'gravar_v19_backup', 'nome': 'Gravação da V1.9: cópia de segurança das imagens de 2026 (SAB_BACKUP_2026_V18)',
     'cmd': PY + ['rotinas/gravacao/gravar_v18.py', 'backup'], 'env': {'GRAVAR_VERSAO': 'V1.9', 'GRAVAR_SIM': 'V19R'}, 'min': 120, 'parcial': True,
     'so_disparo': True, 'sem_vez': True, 'fora_motor_min': 120, 'depois_de': PROVAS_V19R, 'depois_de_ok': True,
     'depois_de_mais_novo_que': 'v19r_asset', 'resultado': 'rotinas/gravacao/GRAVAR_V19.md'},
    {'id': 'gravar_v19_conferir_backup', 'nome': 'Gravação da V1.9: conferência da cópia de segurança',
     'cmd': PY + ['rotinas/gravacao/gravar_v18.py', 'conferir_backup'], 'env': {'GRAVAR_VERSAO': 'V1.9', 'GRAVAR_SIM': 'V19R'}, 'min': 60,
     'so_disparo': True, 'sem_vez': True, 'depois_de': 'gravar_v19_backup', 'depois_de_ok': True,
     'resultado': 'rotinas/gravacao/GRAVAR_V19.md'},
    {'id': 'gravar_v19', 'nome': 'Gravação da V1.9: troca dos dias V1.8 de 2026 no SAB_V1 (de SAB_SIM/V19R)',
     'cmd': PY + ['rotinas/gravacao/gravar_v18.py', 'trocar'], 'env': {'GRAVAR_VERSAO': 'V1.9', 'GRAVAR_SIM': 'V19R'}, 'min': 180, 'parcial': True,
     'so_disparo': True, 'sem_vez': True, 'depois_de': ['gravar_v19_conferir_backup'] + PROVAS_V19R, 'depois_de_ok': True,
     'depois_de_mais_novo_que': 'v19r_asset', 'fora_motor_min': 180, 'resultado': 'rotinas/gravacao/GRAVAR_V19.md'},
    {'id': 'conferencia_v19_gravada', 'nome': 'Conferência da V1.9 gravada: SAB_V1 de 2026 igual ao SAB_SIM/V19R (só leitura)',
     'cmd': PY + ['pesquisa/conferencias/conferir_gravacao_v18.py'], 'env': {'GRAVAR_VERSAO': 'V1.9', 'GRAVAR_SIM': 'V19R'}, 'min': 90,
     'so_disparo': True, 'sem_vez': True, 'depois_de': 'gravar_v19', 'depois_de_ok': True,
     'resultado': 'pesquisa/resultados_gravacao_v19/CONFERENCIA.md'},
    {'id': 'v19d_rodar', 'nome': 'V1.9 diária: dias novos V1.7 de 2026 → V1.9 no SAB_V1 (só com o "pode gravar")',
     'cmd': PY + ['rotinas/gravacao/v18_diario.py', 'rodar'], 'env': {'GRAVAR_VERSAO': 'V1.9', 'GRAVAR_SIM': 'V19R'}, 'min': 120, 'parcial': True,
     'so_disparo': True, 'sem_vez': True, 'depois_de': ['conferencia_v19_gravada'] + PROVAS_V19R, 'depois_de_ok': True,
     'depois_de_mais_novo_que': 'v19r_asset', 'fora_motor_min': 120, 'resultado': 'rotinas/gravacao/GRAVAR_V19.md'},
    # [06/12 ~16h20, "faça todos os testes antes para aprovar a versão 2 do sab" do responsável] D37: teste de aprovação
    # do SAB_V2 (pesquisa/PROTOCOLO_D37_APROVACAO_SAB_V2.md, fixado antes, commit 3e44e39). Só leitura: usa os artefatos
    # do D24/D17, nada no Earth Engine. A parte local (escoamento, ET real, solo) já rodou no contêiner.
    {'id': 'd37_a0', 'nome': 'D37 A0: alinhamento das conferências (pixel, litoral preenchido, altitude SRTM) — só lê',
     'cmd': PY + ['pesquisa/sab_v2/d37_a0.py'], 'min': 30, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d37/A0_ALINHAMENTO.md'},
    {'id': 'd37_p1', 'nome': 'D37: precipitação atual × SAB_V2 nas automáticas do INMET 2000–2026 (todas as métricas)',
     'cmd': PY + ['pesquisa/sab_v2/d37_aprovacao.py', 'P1'], 'min': 120, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d37/P1.md'},
    # [07/12, D37 emenda 11, "Sim pode aplicar"] sensibilidade da escala mensal do P1 à regra do mês (feita depois do resultado)
    {'id': 'd37_p1_mensal', 'nome': 'D37 P1: sensibilidade da escala mensal à regra do mês (≥ 90%, 100%, ≥ 80%)',
     'cmd': PY + ['pesquisa/sab_v2/d37_aprovacao.py', 'P1m'], 'min': 120, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_d37/P1_MENSAL_SENSIBILIDADE.md'},
    {'id': 'inventario_periodos', 'nome': 'Inventário dos períodos de cada fonte (emenda 12 do D37; só lê o Earth Engine)',
     'cmd': PY + ['rotinas/conferencia/inventario_periodos.py'], 'min': 60, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'registro/INVENTARIO_PERIODOS.md'},
    {'id': 'd37_p2_mensal', 'nome': 'D37 P2: sensibilidade da escala mensal à regra do mês (≥ 90%, 100%, ≥ 80%)',
     'cmd': PY + ['pesquisa/sab_v2/d37_aprovacao.py', 'P2m'], 'min': 180, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_d37/P2_MENSAL_SENSIBILIDADE.md'},
    {'id': 'd37_p2', 'nome': 'D37: precipitação histórica (BR-DWGD) × SAB_V2 nos pluviômetros da ANA 1961–2025',
     'cmd': PY + ['pesquisa/sab_v2/d37_aprovacao.py', 'P2'], 'min': 180, 'so_disparo': True, 'depois_de': 'd37_p1',
     'resultado': 'pesquisa/resultados_d37/P2.md'},
    # [06/12 18h10, D37 emendas 4 e 5, "faça o que for preciso"] M1: automáticas do INMET, todas as variáveis, 2000–2026
    {'id': 'd37_m1_dados', 'nome': 'D37 M1: automáticas do INMET 2000–2026, todas as variáveis (ZIPs do Drive, diário por estação)',
     'cmd': PY + ['pesquisa/sab_v2/d37_m1.py', 'dados'], 'min': 60, 'parcial': True, 'so_disparo': True},
    {'id': 'd37_m1_extrair', 'nome': 'D37 M1: SAB nas 8 variáveis no pixel das automáticas, 2000–2026 (um pedido por vez) — só lê',
     'cmd': PY + ['pesquisa/sab_v2/d37_m1.py', 'extrair'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'depois_de': 'd37_m1_dados'},
    {'id': 'd37_m1_analise', 'nome': 'D37 M1: medidas por variável, região, clima, altitude, estação do ano (emenda 4)',
     'cmd': PY + ['pesquisa/sab_v2/d37_m1.py', 'analise'], 'min': 60, 'so_disparo': True, 'depois_de': 'd37_m1_extrair',
     'resultado': 'pesquisa/resultados_d37/M1.md'},
    # [06/12 18h30, D37 emendas 4 e 5] U1–U4: umidade do solo em todas as células de ~33 km, todos os dias, e 1961–2026
    {'id': 'd37_u_celulas', 'nome': 'D37 U: células de 3×3 pixels com dado, porosidade e região — só lê',
     'cmd': PY + ['pesquisa/sab_v2/d37_u.py', 'celulas'], 'min': 30, 'so_disparo': True},
    {'id': 'd37_u_dia', 'nome': 'D37 U: SAB, SMAP L3, SMAP L4 e GLDAS 2.1 por dia em todas as células, 2015–2026 (um pedido por vez) — só lê',
     'cmd': PY + ['pesquisa/sab_v2/d37_u.py', 'dia'], 'min': 60, 'parcial': True, 'so_disparo': True, 'depois_de': 'd37_u_celulas'},
    {'id': 'd37_u_hist', 'nome': 'D37 U: médias do mês do SAB e do GLDAS 2.0/2.1 em todas as células, 1961–2026 — só lê',
     'cmd': PY + ['pesquisa/sab_v2/d37_u.py', 'hist'], 'min': 60, 'parcial': True, 'so_disparo': True, 'depois_de': 'd37_u_dia'},
    {'id': 'd37_u_analise', 'nome': 'D37 U1–U4: atual × SAB_V2, colocação tripla, 0–100 cm, histórico e degrau de 2015',
     'cmd': PY + ['pesquisa/sab_v2/d37_u.py', 'analise'], 'min': 60, 'so_disparo': True, 'depois_de': 'd37_u_hist',
     'resultado': 'pesquisa/resultados_d37/U.md'},
    # [06/12 19h00, D37 emenda 6] T4, S1/S2, B5, D1 (tudo no GitHub, pedido do responsável)
    {'id': 'd37_mod16', 'nome': 'D37 T4: MOD16 por bacia e mês, 2001–2025 (um pedido por vez) — só lê',
     'cmd': PY + ['pesquisa/sab_v2/d37_resto.py', 'mod16'], 'min': 60, 'parcial': True, 'so_disparo': True},
    # [07/12, segredos GLEAM_USUARIO/GLEAM_SENHA postos pelo responsável] sonda do SFTP do GLEAM para o T5 (só lista)
    {'id': 'gleam_sonda', 'nome': 'GLEAM: entrar no SFTP e listar as pastas (só lista, nada baixa)',
     'cmd': PY + ['pesquisa/sab_v2/gleam_sonda.py'], 'min': 10, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_d37/GLEAM_SONDA.md'},
    # [06/12 22h20, "Pode release e rastreabilidade" do responsável] manifesto com SHA-256 e cópia permanente (Releases)
    # [06/12 22h10] 'min' ≤ 220: a fila só começa uma tarefa se min × 1,5 couber no job de 350 min (com 300/330 as
    # rodadas de 00h51 UTC terminaram sem rodar: "não cabe no tempo deste job"); o limite real vem do TEMPO_MAX_MIN
    {'id': 'rastro_drive', 'nome': 'Rastreabilidade: ZIPs do INMET (Drive, só leitura) com SHA-256 na Release bruto-inmet',
     'cmd': PY + ['pesquisa/rastro_tarefas.py', 'drive'], 'min': 200, 'parcial': True, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/rastro/manifesto_inmet.jsonl'},
    {'id': 'rastro_pacotes', 'nome': 'Rastreabilidade: retrato dos artefatos grandes-* (SHA-256) na Release pacotes-<data>',
     'cmd': PY + ['pesquisa/rastro_tarefas.py', 'pacotes'], 'min': 200, 'so_disparo': True, 'sem_vez': True},
    {'id': 'gleam_docs', 'nome': 'GLEAM: ler README, Log e atributos das variáveis (só lê)',
     'cmd': PY + ['pesquisa/sab_v2/gleam_sonda.py', 'docs'], 'min': 10, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_d37/GLEAM_DOCS.md'},
    # [06/12 21h25, "Pode t5" do responsável] D37 T5, emenda 8: GLEAM 4.3a por bacia (SFTP, só leitura) e análise
    {'id': 'd37_gleam', 'nome': 'D37 T5: GLEAM 4.3a mensal 1980–2025 (E, Et, Eb, SMs, SMrz) por bacia — só lê',
     'cmd': PY + ['pesquisa/sab_v2/d37_t5.py', 'baixar'], 'min': 200, 'parcial': True, 'so_disparo': True, 'sem_vez': True},
    {'id': 'd37_t5', 'nome': 'D37 T5: transpiração, ET real, umidade do solo, Ep, S e divisão da ET × GLEAM (emendas 8 e 9)',
     'cmd': PY + ['pesquisa/sab_v2/d37_t5.py', 't5'], 'min': 200, 'parcial': True, 'so_disparo': True, 'sem_vez': True,
     'depois_de': 'd37_gleam', 'resultado': 'pesquisa/resultados_d37/T5.md'},
    # [07/12 ~03h40, "Execute a melhor decisão possível ... rodando no GitHub" do responsável] D38 (protocolo
    # pesquisa/PROTOCOLO_D38_TRATAMENTOS.md): só lê arquivos do repositório, sem Earth Engine (por isso sem_vez)
    {'id': 'd38_quadro', 'nome': 'D38 §1 e §2: não inferioridade nos quadros do D37 e registro dos degraus das referências',
     'cmd': PY + ['pesquisa/sab_v2/d38.py', 'quadro'], 'min': 10, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_d38/NAO_INFERIORIDADE.md'},
    {'id': 'd38_quadro_final', 'nome': 'D38 §1 e §2 de novo, com todos os quadros do D37 (disparada sozinha no fim do D37)',
     'cmd': PY + ['pesquisa/sab_v2/d38.py', 'quadro'], 'min': 10, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_d38/NAO_INFERIORIDADE.md'},
    {'id': 'd38_qc', 'nome': 'D38 §3: controle de qualidade iterativo das estações; V1.7 → V1.8 com e sem as reprovadas',
     'cmd': PY + ['pesquisa/sab_v2/d38.py', 'qc'], 'min': 10, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/resultados_d38/QC_ESTACOES.md'},
    {'id': 'd37_t4', 'nome': 'D37 T4: evapotranspiração real × GLEAM e × MOD16, atual × SAB_V2',
     'cmd': PY + ['pesquisa/sab_v2/d37_resto.py', 't4'], 'min': 30, 'so_disparo': True, 'depois_de': 'd37_mod16',
     'resultado': 'pesquisa/resultados_d37/T4.md'},
    # emenda 13 do D37 (07/12/2026): variáveis das bases que já usamos e ficaram sem conferir (só leitura)
    {'id': 'd37_u_pm', 'nome': 'D37 U, emenda 13: SMAP L3 da tarde (18h) nas células do U, 2015–2026 — só lê',
     'cmd': PY + ['pesquisa/sab_v2/d37_u.py', 'dia_pm'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'depois_de': 'd37_u_celulas'},
    {'id': 'd37_u_tarde', 'nome': 'D37 U, emenda 13: umidade do solo × SMAP manhã, tarde e as duas',
     'cmd': PY + ['pesquisa/sab_v2/d37_u.py', 'tarde'], 'min': 30, 'so_disparo': True, 'depois_de': 'd37_u_pm',
     'resultado': 'pesquisa/resultados_d37/U_SMAP_TARDE.md'},
    {'id': 'd37_e13_mensal', 'nome': 'D37 emenda 13: TerraClimate, SMAP L4, MODIS Aqua e MOD16 por célula e mês, 1961–2026 — só lê',
     'cmd': PY + ['pesquisa/sab_v2/d37_e13.py', 'mensal'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'depois_de': 'd37_u_celulas'},
    {'id': 'd37_e13_camels', 'nome': 'D37 emenda 13: CAMELS-BR (MSWEP, CPC, CHIRPS, temperaturas do CPC, MGB) por bacia e mês',
     'cmd': PY + ['pesquisa/sab_v2/d37_e13.py', 'camels'], 'min': 30, 'so_disparo': True, 'sem_vez': True,
     'resultado': 'pesquisa/dados/camels_d12/e13_mensal.csv.gz'},
    {'id': 'd37_e13', 'nome': 'D37 emenda 13: SAB × as variáveis novas das bases (células e bacias)',
     'cmd': PY + ['pesquisa/sab_v2/d37_e13.py', 'analise'], 'min': 30, 'so_disparo': True, 'depois_de': 'd37_e13_mensal',
     'resultado': 'pesquisa/resultados_d37/E13.md'},
    {'id': 'd37_s_extrair', 'nome': 'D37 S1/S2: temperaturas do solo e da folha, SAB, GLDAS e MODIS por mês, 2001–2026 — só lê',
     'cmd': PY + ['pesquisa/sab_v2/d37_resto.py', 's_extrair'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'depois_de': 'd37_u_celulas'},
    {'id': 'd37_s', 'nome': 'D37 S1/S2: medidas das temperaturas do solo e da folha',
     'cmd': PY + ['pesquisa/sab_v2/d37_resto.py', 's'], 'min': 30, 'so_disparo': True, 'depois_de': 'd37_s_extrair',
     'resultado': 'pesquisa/resultados_d37/S.md'},
    {'id': 'd37_b5', 'nome': 'D37 B5: escoamento de base do CAMELS diário × subsuperficial; divisão do M2r',
     'cmd': PY + ['pesquisa/sab_v2/d37_resto.py', 'b5'], 'min': 90, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d37/B5.md'},
    {'id': 'd37_d1', 'nome': 'D37 D1: regras físicas em todos os pixels e dias, 1961–2026 — só lê',
     'cmd': PY + ['pesquisa/sab_v2/d37_resto.py', 'd1'], 'min': 60, 'parcial': True, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_d37/D1.md'},
    # [05/12 02h05 UTC, "cancele todos esses" do responsável] cancela as tarefas K16_* e RES_modis_* do Earth Engine
    # (não espera a vez: é o cancelamento que libera a fila)
    {'id': 'cancelar_ee', 'nome': 'Cancelar no Earth Engine as tarefas K16_* e RES_modis_* (pedido do responsável)',
     'cmd': PY + ['rotinas/conferencia/cancelar_ee.py', 'K16_', 'RES_modis_'], 'min': 5, 'so_disparo': True,
     'sem_vez': True, 'resultado': 'rotinas/conferencia/CANCELAMENTO_EE.md'},
    # [05/12 ~00h30 UTC, "pode usar o escoamento por regiao" do responsável] M7reg (emenda 7) na grade inteira no
    # SAB_SIM/M7REG_2026 (pesquisa/sab_v2/m7reg_sim.py): sonda e conferência só leem; o asset só grava no SAB_SIM e
    # só se a conferência nos 922 pixels passar (trava no próprio script)
    {'id': 'm7reg_sonda', 'nome': 'M7reg: o conjunto de árvores do Earth Engine soma ou tira a média? (só leitura)',
     'cmd': PY + ['pesquisa/sab_v2/m7reg_sim.py', 'sonda'], 'min': 5, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_sab_v2/m7reg/sonda.json'},
    {'id': 'm7reg_conferir', 'nome': 'M7reg: M2 montado no Earth Engine × conta local nos 922 pixels, 2025 (só leitura)',
     'cmd': PY + ['pesquisa/sab_v2/m7reg_sim.py', 'conferir'], 'min': 120, 'parcial': True, 'so_disparo': True,
     'depois_de': 'm7reg_sonda', 'depois_de_ok': True,
     'resultado': 'pesquisa/resultados_sab_v2/m7reg/CONFERENCIA_PIXELS.md'},
    # [10/12] em etapas gravadas (FIXOS, PCT, ENT, LN, RECUO, M7REG) em SAB_SIM/M7REG_2026_ETAPAS e _MESES; reenvia a etapa que falhou
    {'id': 'm7reg_asset', 'nome': 'M7reg: asset SAB_SIM/M7REG_2026_MESES em etapas gravadas (jan a nov de 2026; só no SAB_SIM)',
     'cmd': PY + ['pesquisa/sab_v2/m7reg_sim.py', 'asset'], 'min': 120, 'parcial': True, 'so_disparo': True,
     'depois_de': ['m7reg_conferir', 'v19s_asset'], 'depois_de_ok': True, 'fora_motor_min': 120,   # [08/12] depois da V19S
     'resultado': 'pesquisa/resultados_sab_v2/m7reg/CONFERENCIA_ETAPAS.md'},
    {'id': 'm7reg_relatorio', 'nome': 'M7reg: médias por região do M0 e do M7reg em 2026 no asset (só leitura)',
     'cmd': PY + ['pesquisa/sab_v2/m7reg_sim.py', 'relatorio'], 'min': 30, 'so_disparo': True,
     'depois_de': 'm7reg_asset', 'depois_de_ok': True, 'resultado': 'pesquisa/resultados_sab_v2/M7REG_SIM.md'},
    {'id': 'm2_pixels', 'nome': 'SAB_V2: M2 nos pixels da grade (922 pixels, 1991–2026), antes do asset no SAB_SIM',
     'cmd': PY + ['pesquisa/sab_v2/m2_pixels.py'], 'min': 120, 'parcial': True, 'so_disparo': True,
     'resultado': 'pesquisa/resultados_sab_v2/M2_PIXELS.md'},
    {'id': 'fim_sequencia_v18s', 'nome': 'Fim da sequência pós-V18E: resumo na issue #25 e desligar o encadeamento',
     'cmd': PY + ['rotinas/conferencia/fim_sequencia.py'], 'min': 5, 'so_disparo': True,
     'resultado': 'registro/FIM_SEQUENCIA_V18S.md'},
]
SEQ_V18S = ['v18s_ensaio', 'v18s_asset', 'v18s_testes', 'metricas_completas', 'd36_litoral', 'k17', 'k19',
            'k1k7_grade', 'k1k7_k4', 'k1k7_k2k5', 'k1k7_k3', 'k1k7_k7', 'fim_sequencia_v18s']
# janelas do motor (Brasília), as mesmas da K19 v4: K17 e K19 não começam se a próxima cair antes do fim estimado
SEM_VEZ_IDS = {t['id'] for t in TAREFAS if t.get('sem_vez')}
# [2026.12.11] motor disparado pelo Apps Script entre 01h00 e 02h00 (o cron das 23h07 atrasava 7 a 22 h; autorizado em
# 10/12/2026, 23h51): uma janela só, 00h50-03h30. As antigas eram [(5h50-8h30), (14h50-16h30), (22h50-24h), (0h-0h30)].
JANELAS_MOTOR = [((0, 50), (3, 30))]

# FILA_SO=id1,id2 roda só essas tarefas (ex.: num branch de teste); nesse modo a fila se chama de novo enquanto
# faltar alguma e nunca desliga o agendamento
SO = [x.strip() for x in (os.environ.get('FILA_SO') or '').split(',') if x.strip()]
if SO:
    TAREFAS = [t for t in TAREFAS if t['id'] in SO]
if SO == SEQ_V18S:
    # na sequência pós-V18E, a ordem é a da lista e cada passo depende do anterior ter ficado ok
    TAREFAS = sorted(TAREFAS, key=lambda t: SO.index(t['id']))
    TAREFAS = [t if i == 0 else dict(t, depois_de=SO[i - 1], depois_de_ok=True) for i, t in enumerate(TAREFAS)]
# cada cadeia FILA_SO tem o seu arquivo de estado (duas cadeias rodam juntas sem se atropelar); a leitura junta todos
# (o arquivo da própria cadeia por último, com prioridade). PARA RODAR DE NOVO uma tarefa 'falhou': gravar
# {'situacao': 'pendente', 'tentativas': 0} no arquivo DA CADEIA que vai rodá-la; apagar a entrada não basta.
ARQ_ESTADO = os.path.join(AQUI, 'fila_estado' + ('_' + '_'.join(SO) if SO else '') + '.json')


def ler():
    st = {}
    for arq in sorted(glob.glob(os.path.join(AQUI, 'fila_estado*.json')), key=lambda a: a == ARQ_ESTADO):
        try:
            st.update(json.load(open(arq)))
        except (OSError, ValueError):
            pass
    return st


def gravar(st):
    # [02/12, auditoria item 13] numa cadeia FILA_SO, o arquivo guarda só as tarefas dela (antes copiava todas, e o
    # painel mostrava "rodando" de tarefas de outras cadeias)
    ids = {t['id'] for t in TAREFAS}
    with open(ARQ_ESTADO, 'w') as f:
        json.dump({k: v for k, v in st.items() if not SO or k in ids}, f, ensure_ascii=False, indent=1)


def _quando(e, agora=None):
    """Momento da última mudança de uma entrada de estado ('dd/mm HH:MM' de fim ou início, sem ano: vale o ano
    de agora ou o anterior, o que não passar de 1 dia à frente). Liberada à mão ({'situacao': 'pendente', 'tentativas': 0},
    sem horário) conta como a mais nova."""
    agora = (agora or datetime.now()).replace(tzinfo=None)
    for t in [e[k] for k in ('fim', 'inicio') if e.get(k)]:
        for ano in (agora.year, agora.year - 1):
            try:
                q = datetime.strptime(f"{ano}/{t}", '%Y/%d/%m %H:%M')
            except (ValueError, TypeError):
                continue
            if q <= agora + timedelta(days=1):          # [11/12/2026] marca sem ano: a mais recente até 1 dia à frente
                return q
    return datetime.max if e.get('situacao') == 'pendente' else datetime.min


def entrada_dep(x, st):
    """[02/12, auditoria item 4] Entrada de uma tarefa da qual outra depende: a MAIS NOVA entre os arquivos das cadeias
    que têm essa tarefa (a cadeia longa da cascata guardava a E0 testes 'falhou' enquanto outra cadeia já a tinha
    refeito 'ok')."""
    melhor = st.get(x)
    for arq in glob.glob(os.path.join(AQUI, 'fila_estado_*.json')):
        if arq == ARQ_ESTADO or x not in os.path.basename(arq):
            continue
        try:
            e = json.load(open(arq)).get(x)
        except (OSError, ValueError):
            continue
        if e and (melhor is None or _quando(e) > _quando(melhor)):
            melhor = e
    return melhor


def inicio_de(e):
    """A entrada só com o horário de início (para 'mais nova que': conta quando a tarefa começou)."""
    e = e or {}
    return {k: v for k, v in e.items() if k != 'fim'} if e.get('inicio') else e


def situacao_dep(x, st):
    return (entrada_dep(x, st) or {}).get('situacao')


def git(*a, ok=False):
    r = subprocess.run(['git', *a], cwd=RAIZ, capture_output=True, text=True)
    if r.returncode and not ok:
        print(f'   git {" ".join(a)}: {r.stderr.strip()[:300]}')
    return r.returncode == 0


LIMITE_MB = 90     # o GitHub recusa o push inteiro se um arquivo passar de 100 MB (K26_R_serie.csv da rodada 2: 135 MB)


def comprimir_grandes():
    """Troca por .gz todo arquivo de rotinas/ e pesquisa/ acima de LIMITE_MB (o conteúdo é o mesmo; pandas lê .csv.gz).
    Se nem comprimido couber, o arquivo fica fora do commit (.git/info/exclude) e o aviso sai no LOG do job."""
    import gzip
    import shutil
    for base in ('rotinas', 'pesquisa'):
        for raiz, _, arqs in os.walk(os.path.join(RAIZ, base)):
            for a in arqs:
                p = os.path.join(raiz, a)
                if a.endswith('.gz') or os.path.getsize(p) < LIMITE_MB * 1e6:
                    continue
                with open(p, 'rb') as ent, gzip.open(p + '.gz', 'wb', compresslevel=9) as sai:
                    shutil.copyfileobj(ent, sai)
                os.remove(p)
                rel = os.path.relpath(p, RAIZ)
                git('rm', '-q', '--cached', '--ignore-unmatch', rel, ok=True)
                mb = os.path.getsize(p + '.gz') / 1e6
                print(f'   {rel}: grande demais; guardado comprimido ({mb:.0f} MB)', flush=True)
                if mb >= LIMITE_MB:
                    with open(os.path.join(RAIZ, '.git', 'info', 'exclude'), 'a') as f:
                        f.write(rel + '.gz\n')
                    print(f'   {rel}.gz ainda passa de {LIMITE_MB} MB: fica fora do commit', flush=True)


def subir(msg):
    """Sobe resultados, LOG e estado (sem perder o que outra rotina subiu no meio tempo)."""
    if os.environ.get('GITHUB_ACTIONS') != 'true':
        return
    comprimir_grandes()                    # [01/12] trazido da main (29/11): arquivo > 90 MB sobe como .gz
    git('add', 'rotinas', 'pesquisa', 'registro', 'REGISTRO_GERAL.md')
    if git('diff', '--cached', '--quiet', ok=True):
        return
    git('commit', '-q', '-m', msg)
    ramo = os.environ.get('GITHUB_REF_NAME', 'main')
    for i in range(5):
        git('pull', '-q', '--rebase', '-X', 'theirs', 'origin', ramo, ok=True)
        subprocess.run(PY + ['rotinas/estado.py'], cwd=RAIZ, capture_output=True)
        git('add', 'rotinas/PAINEL.md')
        if os.path.exists(os.path.join(RAIZ, 'pesquisa', 'resultados_cascata')):
            # [02/12, auditoria item 14] VEREDITOS refeito dos E<k>.md depois do pull (duas cadeias não se apagam)
            subprocess.run(PY + ['pesquisa/cascata/testes.py', '--vereditos'], cwd=RAIZ, capture_output=True)
            git('add', 'pesquisa/resultados_cascata/VEREDITOS.md')
        git('diff', '--cached', '--quiet', ok=True) or git('commit', '-q', '--amend', '--no-edit')
        if git('push', '-q', 'origin', f'HEAD:{ramo}'):
            return
        time.sleep(10 * (i + 1))


def pode(t, st, agora, sobra_min):
    e = st.get(t['id'], {})
    if e.get('situacao') in ('ok', 'falhou'):
        return False, 'já feita'
    if t.get('so_disparo') and not os.environ.get('FILA_SO'):
        return False, 'só quando disparada pelo nome (dados grandes num artefato próprio)'
    antes = t.get('depois_de') or []
    antes = [antes] if isinstance(antes, str) else antes
    sit = {x: situacao_dep(x, st) for x in antes}
    falta = [x for x in antes if sit[x] not in ('ok', 'falhou')]
    if falta:
        return False, f"espera {', '.join(falta)}"
    falhou = [x for x in antes if sit[x] == 'falhou']
    # [12/12, "pode corrigir a trava"; auditoria total D-01] anterior 'falhou' SEGURA por padrão (antes só com
    # depois_de_ok=True; 34 tarefas soltavam com a anterior falhada). Para soltar de propósito: 'depois_de_ok': False.
    if falhou and t.get('depois_de_ok', True):
        return False, f"{', '.join(falhou)} falhou: corrigir e liberar antes"
    ref_id = t.get('depois_de_mais_novo_que')
    if ref_id:
        # [12/12, achado A1] as anteriores têm de ser mais novas que a última rodada ok de ref_id (prova velha não vale)
        # (compara o INÍCIO da anterior com o fim do asset: prova que começou antes de o asset terminar não vale)
        ref = entrada_dep(ref_id, st)
        if not ref or ref.get('situacao') != 'ok' or _quando(ref) == datetime.min:
            return False, f"{ref_id} não está ok ({(ref or {}).get('situacao') or 'sem registro'}) ou sem horário"
        velhas = [x for x in antes if _quando(inicio_de(entrada_dep(x, st))) <= _quando(ref)]
        if velhas:
            return False, f"{', '.join(velhas)} mais velha que o último {ref_id}: refazer antes"
    if t.get('nao_antes') and agora.strftime('%Y-%m-%d') < t['nao_antes']:
        return False, f"só a partir de {t['nao_antes']}"
    if t.get('fora_motor_min') and minutos_ate_motor(agora) < t['fora_motor_min']:
        return False, 'fora do horário (janela do motor)'
    if t['min'] * 1.5 > sobra_min:
        return False, 'não cabe no tempo deste job'
    if t.get('k26'):
        m = agora.hour * 60 + agora.minute
        cedo = m < (11 * 60 if t.get('ano2026') else 7 * 60)
        if cedo and t.get('ano2026') and motor_de_hoje_terminou(agora):
            cedo = False                    # [01/12] o motor da noite já gravou: não precisa esperar as 11h
        if cedo or m + t['min'] * 1.3 > FIM_DA_JANELA:
            return False, 'fora do horário da K26'
        if t.get('ano2026') and not motor_v17_pronto():
            return False, 'o motor V1.7 ainda não regravou 2026'
    return True, ''


# [05/12 ~23h, pedido do responsável: "tudo esta sendo pedido em forma cascata e ao mesmo tempo, atualize tudo para que
# faça 1 busca por vez"] UMA TAREFA POR VEZ em todas as cadeias: antes de começar uma tarefa, a fila olha os arquivos
# de estado de TODAS as cadeias (depois de um git pull); se outra tarefa estiver 'rodando', espera (5 em 5 min). Estado
# 'rodando' com mais de VELHO_H horas é de um job que morreu e não segura a vez.
VELHO_H = 6


def rodando_em_outra(proprias, agora=None, base=None):
    """[(tarefa, início)] de tarefas 'rodando' em outras cadeias (estado de menos de VELHO_H horas)."""
    agora = agora or estado.agora()
    base = base or AQUI
    out = []
    for arq in glob.glob(os.path.join(base, 'fila_estado*.json')):
        try:
            d = json.load(open(arq))
        except (OSError, ValueError):
            continue
        for k, e in d.items():
            if k in proprias or not isinstance(e, dict) or e.get('situacao') != 'rodando' or k in SEM_VEZ_IDS:
                continue
            try:
                ini = datetime.strptime(f"{agora.year}/{e.get('inicio', '')}", '%Y/%d/%m %H:%M').replace(tzinfo=agora.tzinfo)
                if ini > agora:                             # virada do ano
                    ini = ini.replace(year=agora.year - 1)
            except ValueError:
                continue
            if (agora - ini).total_seconds() < VELHO_H * 3600:
                out.append((k, e.get('inicio')))
    return sorted(set(out))


def esperar_vez(inicio):
    """Espera a vez (uma tarefa por vez no projeto). Devolve False se o orçamento deste job acabou esperando."""
    if os.environ.get('GITHUB_ACTIONS') != 'true':
        return True
    proprias = {t['id'] for t in TAREFAS if not SO or t['id'] in SO}
    ramo = os.environ.get('GITHUB_REF_NAME', 'main')
    avisou = False
    while True:
        git('pull', '-q', '--rebase', '-X', 'theirs', 'origin', ramo, ok=True)
        outras = rodando_em_outra(proprias)
        if not outras:
            return True
        if not avisou:
            print(f"{estado.agora():%H:%M}: uma tarefa por vez; esperando {', '.join(k for k, _ in outras)}", flush=True)
            avisou = True
        if ORCAMENTO_MIN - (time.time() - inicio) / 60 < 30:
            return False
        time.sleep(300)


def reservar_vez(t, st, inicio):
    """[05/12] Fecha a brecha de duas cadeias que olham ao mesmo tempo e veem a vez livre: marca 'rodando', sobe,
    puxa de novo e, se outra também marcou, fica a de (início, nome) menor; a outra volta para a espera.
    Devolve False se o orçamento acabou esperando."""
    if os.environ.get('GITHUB_ACTIONS') != 'true' or t.get('sem_vez'):
        return True
    proprias = {x['id'] for x in TAREFAS if not SO or x['id'] in SO}
    ramo = os.environ.get('GITHUB_REF_NAME', 'main')
    while True:
        if not esperar_vez(inicio):
            return False
        e = st.setdefault(t['id'], {'tentativas': 0})
        antes = dict(e)
        e.update(situacao='rodando', inicio=estado.agora().strftime('%d/%m %H:%M'))
        gravar(st)
        subir(f"Conferência: vez reservada para {t['id']} [skip ci]")
        time.sleep(20)
        git('pull', '-q', '--rebase', '-X', 'theirs', 'origin', ramo, ok=True)
        def chave(i):                                   # 'dd/mm HH:MM' sem ano -> momento (vale na virada do ano)
            return _quando({'inicio': i}, estado.agora())
        meu = (chave(e['inicio']), t['id'])
        outras = [(chave(i), k) for k, i in rodando_em_outra(proprias)]
        if not [o for o in outras if o < meu]:
            return True
        print(f"{estado.agora():%H:%M}: {', '.join(k for _, k in outras)} pegou a vez antes; esperando", flush=True)
        st[t['id']] = antes
        gravar(st)
        subir(f"Conferência: {t['id']} volta a esperar a vez [skip ci]")
        time.sleep(60)


def minutos_ate_motor(agora):
    """Minutos até o início da próxima janela do motor (0 se já está dentro de uma); a mesma conta da K19 v4."""
    m = agora.hour * 60 + agora.minute
    melhor = 24 * 60
    for (h1, m1), (h2, m2) in JANELAS_MOTOR:
        ini, fim = h1 * 60 + m1, h2 * 60 + m2
        if ini <= m < fim:
            return 0
        melhor = min(melhor, (ini - m) % (24 * 60))
    return melhor


def minutos_ate_janela_k26(agora, ano2026):
    """[01/12] Minutos até a K26 poder começar (0 se já pode): das 11h (2026) ou 7h (histórico) até 22h50."""
    m = agora.hour * 60 + agora.minute
    abre = 11 * 60 if ano2026 else 7 * 60
    if m < abre:
        return abre - m
    if m > FIM_DA_JANELA - 30:
        return 24 * 60 - m + abre
    return 0


_MOTOR = {}


def motor_de_hoje_terminou(agora, runs=None):
    """[01/12] A rodada do motor (sab-motor, público) depois das 23h07 de ontem terminou com sucesso e nenhuma outra está
    rodando ou na espera. Só leitura da API do GitHub; guarda a resposta por 4 min."""
    import datetime as dt
    if runs is None:
        if _MOTOR.get('t', 0) > time.time() - 240:
            runs = _MOTOR['runs']
        else:
            try:
                import json as _j
                import urllib.request
                tok = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
                req = urllib.request.Request('https://api.github.com/repos/adaojunior0909-85/sab-motor/actions/runs?per_page=10',
                                             headers={'Accept': 'application/vnd.github+json',
                                                      **({'Authorization': f'Bearer {tok}'} if tok else {})})
                runs = _j.loads(urllib.request.urlopen(req, timeout=30).read())['workflow_runs']
            except Exception as e:  # noqa: BLE001
                print(f'   motor de hoje: não consegui conferir ({str(e)[:120]})', flush=True)
                return False
            _MOTOR.update(t=time.time(), runs=runs)
    corte = agora.replace(hour=23, minute=7, second=0, microsecond=0)
    if agora < corte:
        corte -= dt.timedelta(days=1)
    corte_utc = (corte + dt.timedelta(hours=3)).strftime('%Y-%m-%dT%H:%M:%SZ')      # Brasília = UTC − 3
    if any(r['status'] != 'completed' for r in runs):
        return False
    return any(r['conclusion'] == 'success' and r['created_at'] >= corte_utc for r in runs)


_V17 = {}


def motor_v17_pronto():
    """Todos os dias ERA5 de 2026 já estão na V1.7 (consulta só leitura, uma vez por job)."""
    if 'ok' not in _V17:
        try:
            import ee
            sys.path.insert(0, RAIZ)
            import sab_pedido as sp
            ee.Initialize(project=sp.PROJETO)
            c = ee.ImageCollection(sp.SAB).filterDate('2026-01-01', '2027-01-01').filter(
                ee.Filter.eq('versao', 'provisoria_era5'))
            faltam = c.filter(ee.Filter.neq('versao_algoritmo', 'V1.7')).size().getInfo()
            _V17['ok'] = faltam == 0
            print(f'   motor V1.7: {"2026 todo regravado" if faltam == 0 else f"faltam {faltam} dias"}')
        except Exception as e:  # noqa: BLE001
            print(f'   motor V1.7: não consegui conferir ({str(e)[:150]})')
            _V17['ok'] = False
    return _V17['ok']


def rodar(t, st, sobra_min):
    e = st.setdefault(t['id'], {'tentativas': 0})
    for k in ('fim', 'minutos', 'codigo'):          # campos da tentativa anterior não se misturam com esta
        e.pop(k, None)
    e.update(tentativas=e.get('tentativas', 0) + 1, situacao='rodando', inicio=estado.agora().strftime('%d/%m %H:%M'))
    gravar(st)
    subir(f"Conferência: começou {t['id']} [skip ci]")
    env = dict(os.environ, PYTHONUNBUFFERED='1', **t.get('env', {}))
    # [05/12] uma exportação por vez no Earth Engine para todo script (rotinas/conferencia/um_por_vez_ee/sitecustomize.py)
    env['UM_POR_VEZ'] = '1'
    env['PYTHONPATH'] = os.pathsep.join(x for x in (os.path.join(AQUI, 'um_por_vez_ee'), env.get('PYTHONPATH', '')) if x)
    if t.get('parcial'):
        env['TEMPO_MAX_MIN'] = str(int(sobra_min - 15))
    os.makedirs(LOGS, exist_ok=True)
    t0 = time.time()
    with open(os.path.join(LOGS, f"{t['id']}.txt"), 'a', encoding='utf-8') as log:
        commit = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=RAIZ, capture_output=True, text=True).stdout.strip()
        try:
            from importlib.metadata import version
            vee = version('earthengine-api')
        except Exception:  # noqa: BLE001
            vee = '?'
        log.write(f"\n===== {estado.agora():%d/%m/%Y %H:%M} (Brasília), tentativa {e['tentativas']} =====\n"
                  f"código: commit {commit} | earthengine-api {vee} | Python {sys.version.split()[0]}\n")
        log.flush()
        p = subprocess.run(t['cmd'], cwd=RAIZ, env=env, stdout=log, stderr=subprocess.STDOUT,
                           timeout=60 * max(sobra_min - 5, 10))
    dur = (time.time() - t0) / 60
    if p.returncode == 0:
        e['situacao'] = 'ok'
        e.pop('parciais', None)
    elif p.returncode == 3:
        e['situacao'], e['tentativas'] = 'pendente', 0       # adiantou: não conta como tentativa
        # [02/12, auditoria item 12] mas não para sempre: depois de MAX_PARCIAIS rodadas seguidas sem terminar, 'falhou'
        e['parciais'] = e.get('parciais', 0) + 1
        if e['parciais'] >= t.get('max_parciais', MAX_PARCIAIS):
            e['situacao'] = 'falhou'
            print(f"   {t['id']}: {e['parciais']} rodadas seguidas sem terminar -> falhou (conferir o LOG)", flush=True)
    else:
        e['situacao'] = 'falhou' if e['tentativas'] >= MAX_TENTATIVAS else 'pendente'
    e.update(fim=estado.agora().strftime('%d/%m %H:%M'), minutos=round(dur), codigo=p.returncode)
    gravar(st)
    print(f"   {t['id']}: código {p.returncode} em {dur:.0f} min -> {e['situacao']}", flush=True)
    return dur


def chamar_encadear(intervalo_min=60):
    """[04/12] O agendamento de 3 em 3 h da rotina_encadear.yml (vigia + encadeamento) quase não roda: o GitHub pula
    horários de cron (só 2 rodadas agendadas em 3 dias; as outras foram disparadas à mão). Cada fim de rodada da fila
    chama o encadear, se a última rodada dele tiver mais de intervalo_min minutos. O cron continua como reserva."""
    try:
        repo = os.environ.get('GITHUB_REPOSITORY', 'adaojunior0909-85/sab-pedidos')
        r = subprocess.run(['gh', 'api', f'repos/{repo}/actions/workflows/rotina_encadear.yml/runs?per_page=1',
                            '--jq', '.workflow_runs[0].created_at // ""'], capture_output=True, text=True, timeout=60)
        ultima = r.stdout.strip()
        if ultima:
            t = datetime.strptime(ultima, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
            if (datetime.now(timezone.utc) - t).total_seconds() < intervalo_min * 60:
                return False
        p = subprocess.run(['gh', 'api', '-X', 'POST', f'repos/{repo}/actions/workflows/rotina_encadear.yml/dispatches',
                            '-f', 'ref=main'], capture_output=True, text=True, timeout=60)
        print(f'encadear: {"chamado" if p.returncode == 0 else "não consegui chamar: " + p.stderr[:150]}', flush=True)
        return p.returncode == 0
    except Exception as x:  # noqa: BLE001
        print('encadear:', x, flush=True)
        return False


def numeros_k26(t):
    try:
        sys.path.insert(0, os.path.join(RAIZ, 'rotinas', 'k26'))
        import rodar_rodada1 as rr
        base = os.path.join(RAIZ, t['resultado'])
        dias = sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))
        st = rr.numeros(os.path.join(base, dias[-1])).get('status', {})
        return f"pasta {t['resultado']}{dias[-1]}/; itens: " + ', '.join(f'{i} {s}' for i, s in st.items())
    except Exception as e:  # noqa: BLE001
        return f'(sem os números: {str(e)[:80]})'


def escrever_final(st, acabou):
    if SO:
        return                     # numa cadeia parcial, só os resultados e o estado dela; o resumo é da fila toda
    L = ['# Conferência final do SAB (1961 até a previsão)', '',
         f'Atualizado em {estado.agora():%d/%m/%Y %H:%M} (Brasília) pela fila automática '
         f'(`rotinas/conferencia/fila.py`). ' + ('**Todas as tarefas terminaram.**' if acabou else 'Ainda há tarefas na fila.'),
         '', '| Tarefa | Situação | Tentativas | Quando | Resultado |', '|---|---|---|---|---|']
    for t in TAREFAS:
        e = st.get(t['id'], {})
        s = {'ok': '✅ pronta', 'falhou': '❌ quebrou 3 vezes', 'rodando': '🔄 rodando'}.get(e.get('situacao'), '⏳ na fila')
        onde = numeros_k26(t) if t.get('k26') and e.get('situacao') == 'ok' else (t.get('resultado') or '')
        L.append(f"| {t['nome']} | {s} | {e.get('tentativas', 0)} | {e.get('fim', '')} | {onde} |")
    L += ['', 'O LOG de cada tarefa fica em `rotinas/conferencia/logs/<tarefa>.txt`. ❌ = me mande esse LOG.', '']
    for t in TAREFAS:
        r = t.get('resultado', '')
        if r.endswith('.md') and os.path.exists(os.path.join(RAIZ, r)) and st.get(t['id'], {}).get('situacao') == 'ok':
            L += ['---', '', f"## {t['nome']}", '', f'(cópia de `{r}`)', '']
            L += [x.replace('# ', '### ', 1) if x.startswith('# ') else x
                  for x in open(os.path.join(RAIZ, r), encoding='utf-8').read().splitlines()]
            L.append('')
    with open(FINAL, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    subprocess.run(PY + ['registro/gerar_registro.py'], cwd=RAIZ, capture_output=True)   # REGISTRO_GERAL.md em dia
    feitas = sum(st.get(t['id'], {}).get('situacao') == 'ok' for t in TAREFAS)
    falhas = [t['id'] for t in TAREFAS if st.get(t['id'], {}).get('situacao') == 'falhou']
    sit = ('atencao' if falhas else 'conferir') if acabou else ('atencao' if falhas else 'esperando')
    estado.registrar('conferencia', sit, [f'{feitas} de {len(TAREFAS)} tarefas prontas'
                                          + (f'; quebraram: {", ".join(falhas)}' if falhas else '')
                                          + ('; TERMINOU: leia o CONFERENCIA_FINAL.md' if acabou else '')],
                     'rotinas/conferencia/CONFERENCIA_FINAL.md')


def main():
    try:                                   # dispara à mão o painel e a capa se o GitHub pulou o horário
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import vigia_agendamentos
        if os.environ.get('GITHUB_ACTIONS') == 'true' and '--lista' not in sys.argv:
            vigia_agendamentos.vigiar()
    except Exception as e:
        print('vigia:', e, flush=True)
    if SO == ['vigia']:                    # [03/12] rodada do vigia: avisa e religa cadeia parada (vigia_fila.py)
        import vigia_fila
        return vigia_fila.agir()
    st = ler()
    if SO and os.environ.get('GITHUB_ACTIONS') == 'true' and '--lista' not in sys.argv:
        try:                               # [03/12] o vigia sabe que esta cadeia está em andamento
            import vigia_fila
            vigia_fila.marcar(','.join(SO), True)
        except Exception as x:  # noqa: BLE001
            print('vigia:', x, flush=True)
    if '--lista' in sys.argv:
        for t in TAREFAS:
            print(t['id'], st.get(t['id'], {}).get('situacao', 'na fila'), pode(t, st, estado.agora(), ORCAMENTO_MIN)[1])
        return
    inicio = time.time()
    while True:
        sobra = ORCAMENTO_MIN - (time.time() - inicio) / 60
        agora = estado.agora()
        prontas = [t for t in TAREFAS if pode(t, st, agora, sobra)[0]]
        if not prontas:
            break
        t = prontas[0]
        if not t.get('sem_vez') and not reservar_vez(t, st, inicio):            # [05/12] uma tarefa por vez no projeto
            print('O tempo deste job acabou esperando a vez; a fila se chama de novo.', flush=True)
            break
        sobra = ORCAMENTO_MIN - (time.time() - inicio) / 60
        if not pode(t, st, estado.agora(), sobra)[0]:
            continue
        print(f"{agora:%d/%m %H:%M} -> {t['nome']}", flush=True)
        try:
            rodar(t, st, sobra)
        except subprocess.TimeoutExpired:
            # [26/11] corte por tempo com progresso salvo não é falha: não conta como tentativa
            e_ = st[t['id']]
            e_.update(situacao='pendente', tentativas=0, fim=estado.agora().strftime('%d/%m %H:%M'), codigo='tempo',
                      parciais=e_.get('parciais', 0) + 1)
            if e_['parciais'] >= t.get('max_parciais', MAX_PARCIAIS):              # [02/12, auditoria item 12]
                e_['situacao'] = 'falhou'
            gravar(st)
        acabou = all(st.get(x['id'], {}).get('situacao') in ('ok', 'falhou') for x in TAREFAS)
        escrever_final(st, acabou)
        try:                               # [03/12 ~19h55] linha automática na AUDITORIA e no CONTINUAR_AQUI (sem IA)
            import registro_auto
            registro_auto.registrar(t['id'], st[t['id']], t.get('resultado') or '')
        except Exception as x:  # noqa: BLE001
            print('registro automático:', x, flush=True)
        subir(f"Conferência: {t['id']} ({st[t['id']]['situacao']}) [skip ci]")
        try:                               # [03/12] aviso na issue #25 (falha ou fim; github-actions[bot])
            import aviso_issue
            aviso_issue.depois_da_tarefa(t['id'], st[t['id']])
        except Exception as x:  # noqa: BLE001
            print('aviso:', x, flush=True)
        # [03/12 ~09h50] gancho do encadeamento: a tarefa que acabou ok libera na hora as cadeias autorizadas que
        # esperavam por ela (antes só o encadear.py a cada 3 h fazia isso)
        if st[t['id']].get('situacao') == 'ok' and os.environ.get('GITHUB_ACTIONS') == 'true':
            try:
                import encadear
                if encadear.encadear(encadear.cadeias(), so_quando=t['id']):
                    subir(f"Encadeamento: disparado depois de {t['id']} [skip ci]")
            except Exception as x:  # noqa: BLE001
                print('encadear:', x, flush=True)
    for t in TAREFAS:
        print(f"   {t['id']}: {st.get(t['id'], {}).get('situacao', 'na fila')} | {pode(t, st, estado.agora(), ORCAMENTO_MIN)[1]}")
    acabou = all(st.get(x['id'], {}).get('situacao') in ('ok', 'falhou') for x in TAREFAS)
    escrever_final(st, acabou)
    parou_em_falha = any(st.get(x['id'], {}).get('situacao') == 'falhou' for x in TAREFAS)
    if SO and (acabou or parou_em_falha) and os.environ.get('GITHUB_ACTIONS') == 'true':
        # [03/12] cadeia acabou ou parou numa falha (já avisada na issue #25): sai da lista do vigia, que senão a
        # chamaria de novo à toa; para retomar, marcar a tarefa como pendente e disparar (o vigia volta a olhar)
        try:
            import vigia_fila
            vigia_fila.marcar(','.join(SO), False)
        except Exception as x:  # noqa: BLE001
            print('vigia:', x, flush=True)
    subir('Conferência: situação da fila [skip ci]')
    if os.environ.get('GITHUB_ACTIONS') == 'true':
        chamar_encadear()
    if SO and not acabou and os.environ.get('GITHUB_ACTIONS') == 'true':
        presas = [t['id'] for t in TAREFAS if st.get(t['id'], {}).get('situacao') not in ('ok', 'falhou')
                  and pode(t, st, estado.agora(), ORCAMENTO_MIN)[0]]
        # [01/12] disparada fora do horário da K26: em vez de parar, espera a janela abrir (até o fim do orçamento
        # deste job) e chama a fila de novo; o job seguinte começa já dentro da janela, com o orçamento inteiro
        fora = [t for t in TAREFAS if st.get(t['id'], {}).get('situacao') not in ('ok', 'falhou')
                and pode(t, st, estado.agora(), ORCAMENTO_MIN)[1].startswith('fora do horário')]
        if not presas and fora:
            # [01/12] confere a cada 5 min (o motor da noite pode terminar antes das 11h)
            print(f'{[x["id"] for x in fora]} fora do horário (K26 ou janela do motor): conferindo a cada 5 min.',
                  flush=True)
            while ORCAMENTO_MIN - (time.time() - inicio) / 60 > 15:
                time.sleep(300)
                if any(pode(x, st, estado.agora(), ORCAMENTO_MIN)[0] for x in fora):
                    print(f'{estado.agora():%H:%M}: já pode começar.', flush=True)
                    break
            presas = [x['id'] for x in fora]
        if presas:
            print(f'Ainda faltam {presas}: chamando a fila de novo neste branch.')
            # [03/12 19h50, achado] a rodada agendada da fila toda (sem so=) desliga o workflow quando a fila geral
            # acaba; a cadeia em andamento (sequência da V1.8) não conseguia mais se chamar ("disabled workflow", 422)
            # e parou sem aviso. Agora religa antes de chamar (idempotente) e, se ainda falhar, avisa na issue #25
            subprocess.run(['gh', 'workflow', 'enable', 'rotina_conferencia.yml'], cwd=RAIZ)
            for i in range(4):          # [25/11] o GitHub às vezes responde 500/502: sem repetir, a cadeia parava
                r = subprocess.run(['gh', 'workflow', 'run', 'rotina_conferencia.yml', '--ref',
                                    os.environ.get('GITHUB_REF_NAME', 'main'), '-f', f'so={",".join(SO)}'], cwd=RAIZ)
                if r.returncode == 0:
                    break
                print(f'   a chamada falhou (código {r.returncode}); de novo em {60 * (i + 1)} s', flush=True)
                time.sleep(60 * (i + 1))
            else:
                try:
                    import aviso_issue
                    aviso_issue.comentar(f'❌ A fila não conseguiu se chamar de novo para {presas} (4 tentativas). '
                                         'A cadeia está parada; precisa de um disparo à mão com o mesmo so=.')
                except Exception as x:  # noqa: BLE001
                    print('aviso:', x, flush=True)
        return
    if acabou and not SO and os.environ.get('GITHUB_ACTIONS') == 'true':
        print('Fila vazia: desligando o agendamento da conferência.')
        subprocess.run(['gh', 'workflow', 'disable', 'rotina_conferencia.yml'], cwd=RAIZ)


if __name__ == '__main__':
    main()
