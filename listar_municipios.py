# >>> SAB: lista dos municípios do GAUL 2025 para o formulário (GitHub Actions, rodar uma vez). Versão 2026.12.01 <<<
# [2026.12.01] FAO/GAUL/2025/level2 (o mesmo do sab_pedido.py 2026.12.01 e do painel 2026.12.1), sem a feição 'Waterbody';
#   arquivo SAB_municipios_GAUL2025.csv (o Codigo.gs 2026.12.01 lê esse nome). Rode de novo e depois o montarFormulario.
# Exporta para a pasta SAB_config do Drive o arquivo SAB_municipios_GAUL2025.csv (colunas Estado, Municipio), com os
# nomes EXATOS que a rotina sab_pedido.py procura. O montarFormulario do Apps Script lê esse arquivo e monta uma
# lista de municípios para cada estado: quem pede pelo formulário escolhe em vez de digitar.
# Só LÊ o Earth Engine (FAO/GAUL/2025/level2) e exporta 1 CSV. Não grava asset. Termina em 1 a 2 minutos; a
# exportação aparece na aba Tasks (SAB_lista_municipios) e o arquivo chega ao Drive em poucos minutos.
import time

import ee

PROJETO = 'clima-492922'
ee.Initialize(project=PROJETO)
mun = ee.FeatureCollection('FAO/GAUL/2025/level2').filter(ee.Filter.eq('GAUL0_NAME', 'Brazil')) \
    .filter(ee.Filter.neq('GAUL2_NAME', 'Waterbody'))
fc = mun.map(lambda f: ee.Feature(None, {'Estado': f.get('GAUL1_NAME'), 'Municipio': f.get('GAUL2_NAME')})) \
    .distinct(['Estado', 'Municipio']).sort('Municipio').sort('Estado')
n = fc.size().getInfo()
print(f'📋 {n} municípios (Estado + Município distintos) no GAUL 2025 do Brasil')
# [30/11/2026] --arquivo CAMINHO: grava a MESMA lista num CSV local (para o repositório: busca do formulário novo e do
# painel), em vez de exportar para o Drive. Sem a opção, nada muda.
import sys  # noqa: E402
if '--arquivo' in sys.argv:
    import csv  # noqa: E402
    destino = sys.argv[sys.argv.index('--arquivo') + 1]
    linhas = fc.toList(n).map(lambda f: ee.Feature(f).toDictionary(['Estado', 'Municipio'])).getInfo()
    with open(destino, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=['Estado', 'Municipio'])
        w.writeheader()
        w.writerows(linhas)
    print(f'✅ {len(linhas)} municípios gravados em {destino}')
    raise SystemExit(0)
t = ee.batch.Export.table.toDrive(collection=fc, description='SAB_lista_municipios', folder='SAB_config',
                                  fileNamePrefix='SAB_municipios_GAUL2025', fileFormat='CSV',
                                  selectors=['Estado', 'Municipio'])
t.start()
print(f'🚀 Exportação enviada: tarefa {t.id}')
for _ in range(60):
    estado = ee.data.getTaskStatus([t.id])[0].get('state')
    if estado in ('COMPLETED', 'SUCCEEDED', 'FAILED', 'CANCELLED'):
        break
    time.sleep(10)
print(f'   estado: {estado}')
if estado not in ('COMPLETED', 'SUCCEEDED'):
    raise SystemExit('❌ A exportação não terminou bem: confira a aba Tasks do Code Editor.')
print('✅ SAB_municipios_GAUL2025.csv na pasta SAB_config do Drive. Agora rode montarFormulario no Apps Script.')
