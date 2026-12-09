# Cobertura do UCSB-CHG/CHIRPS/DAILY (e das coleções V3) em 2026: última data e número de imagens por mês.
# SÓ LEITURA no Earth Engine (nada é gravado lá); escreve só pesquisa/resultados_cascata/CHIRPS_COBERTURA.md.
# Motivo: v19r_extrair falhou em 09/12/2026 ("extração sem as bandas ['precipitation']"); hipótese: mês sem imagens.
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.dirname(AQUI))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), 'escoamento'))
import sim as S  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(AQUI))
COLECOES = ['UCSB-CHG/CHIRPS/DAILY', 'UCSB-CHG/CHIRPS/V3/DAILY_RNL', 'UCSB-CHG/CHIRPS/V3/DAILY_SAT']


def main():
    ee = S._ee()
    md = ['# Cobertura do CHIRPS em 2026 (só leitura no Earth Engine)', '']
    for c in COLECOES:
        md += [f'## {c}', '']
        try:
            col = ee.ImageCollection(c)
            ult = col.sort('system:time_start', False).first()
            ult_d = ee.Date(ult.get('system:time_start')).format('YYYY-MM-dd').getInfo()
            bandas = ult.bandNames().getInfo()
            md += [f'- última imagem da coleção: {ult_d}; bandas: {", ".join(bandas)}', '',
                   '| Mês de 2026 | Imagens | Dias do mês |', '|---|---|---|']
            for m in range(1, 13):
                ini = f'2026-{m:02d}-01'
                n = col.filterDate(ini, ee.Date(ini).advance(1, 'month')).size().getInfo()
                dm = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1]
                md.append(f'| {m:02d} | {n} | {dm} |')
        except Exception as x:  # noqa: BLE001
            md.append(f'- coleção indisponível: {type(x).__name__}: {str(x)[:200]}')
        md.append('')
    saida = os.path.join(RAIZ, 'pesquisa', 'resultados_cascata', 'CHIRPS_COBERTURA.md')
    open(saida, 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print('\n'.join(md), flush=True)


if __name__ == '__main__':
    main()
