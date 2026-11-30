# Confirmação no censo (PLANO_SAB_V2.md): o escoamento ATUAL × o CORRIGIDO (superficial E3 do D9, subsuperficial R2 do
# D11) em TODOS os pixels entregues, resumido por estado e grade de 0,5°. Só LÊ o Earth Engine. Anos de todas as
# décadas (1965, 1975, 1985, 1995, 2005, 2015, 2024, 2025) e 2026 até o último mês completo. Por pixel e ano:
#   % de dias com escoamento superficial ATUAL > chuva + 0,1 mm (com o E3 tem de ser 0);
#   soma do ano: chuva, superficial atual e E3, subsuperficial atual e R2 (para a mudança por estado);
#   % de meses com k3 >= 0,8 (o E3 perto de toda a chuva).
# Saída: pesquisa/resultados_censo_escoamento/<ano>_estados.csv e <ano>_grade.csv (retoma; código 3).
#     python pesquisa/escoamento/d9_censo.py
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
sys.path.insert(0, RAIZ)
sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'solo'))
import ee  # noqa: E402
import sab_pedido as sp  # noqa: E402
import escoamento_camels as ec  # noqa: E402
import d11_extrair as d11  # noqa: E402
import d13_censo as C  # noqa: E402  (unidades, resumir, máscara)

SAIDA = os.path.join(RAIZ, 'pesquisa', 'resultados_censo_escoamento')
ANOS = [1965, 1975, 1985, 1995, 2005, 2015, 2024, 2025, 2026]


def mes(ano, m):
    ini = ee.Date.fromYMD(ano, m, 1)
    fim = ini.advance(1, 'month')
    c = sp._correcao_mes(m)

    def ler(i):
        i = ec.padronizar(i)
        v10 = ee.String(ee.Algorithms.If(i.propertyNames().contains('versao_algoritmo'), i.get('versao_algoritmo'),
                                         'V1.0')).equals('V1.0')
        sup = ee.Image(ee.Algorithms.If(v10, i.select('runoff_sup_mm').multiply(c.select('c_rsup')), i.select('runoff_sup_mm')))
        sub = ee.Image(ee.Algorithms.If(v10, i.select('runoff_sub_mm').multiply(c.select('c_rsub')), i.select('runoff_sub_mm')))
        pr = i.select('pr_mm')
        return ee.Image.cat([pr.rename('chuva'), sup.rename('sup'), sub.rename('sub'),
                             sup.gt(pr.add(0.1)).rename('passa'), ee.Image(1).rename('dias')]).toFloat()
    col = ee.ImageCollection(sp.SAB).filterDate(ini, fim).filter(
        ee.Filter.Or(ee.Filter.notNull(['versao']).Not(), ee.Filter.inList('versao', ['definitiva', 'provisoria_era5'])))
    s = col.map(ler).sum()
    era = ee.ImageCollection(ec.ERA5M).filterDate(ini, fim)
    e = ee.Image(ee.Algorithms.If(era.size().gt(0), era.first(), ee.Image(ec.ERA5M.first()).multiply(0).selfMask()))
    tp = e.select('total_precipitation_sum').multiply(1000).max(1)
    k3 = s.select('sup').divide(tp).clamp(0, 1)
    r2 = e.select('sub_surface_runoff_sum').multiply(1000).max(0).multiply(d11.fator_rsub(m).clamp(0.5, 2))
    return ee.Image.cat([s.select(['chuva', 'sup', 'sub', 'passa', 'dias']), k3.multiply(s.select('chuva')).rename('e3'),
                         r2.rename('r2'), k3.gte(0.8).And(s.select('chuva').gt(5)).rename('k3_alto'),
                         s.select('chuva').gt(5).rename('meses_chuva')]).toFloat()


def ano_img(ano, meses):
    s = ee.ImageCollection([mes(ano, m) for m in meses]).sum()
    return ee.Image.cat([s.select('passa').divide(s.select('dias').max(1)).rename('pct_dias_atual_passa_chuva'),
                         s.select('chuva').rename('chuva_ano'), s.select('sup').rename('sup_atual_ano'),
                         s.select('e3').rename('sup_e3_ano'), s.select('sub').rename('sub_atual_ano'),
                         s.select('r2').rename('sub_r2_ano'),
                         s.select('e3').divide(s.select('sup').max(0.1)).rename('razao_sup_e3_atual'),
                         s.select('r2').divide(s.select('sub').max(0.1)).rename('razao_sub_r2_atual'),
                         s.select('k3_alto').divide(s.select('meses_chuva').max(1)).rename('pct_meses_k3_alto')])


def main():
    os.makedirs(SAIDA, exist_ok=True)
    est, grade = C.unidades()
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    for ano in ANOS:
        meses = list(range(1, 13)) if ano < 2026 else list(range(1, 11))
        for tipo, fc in [('estados', est), ('grade', grade)]:
            arq = os.path.join(SAIDA, f'{ano}_{tipo}.csv')
            if os.path.exists(arq):
                continue
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui.')
                raise SystemExit(3)
            t0 = time.time()
            df = C.resumir(ano_img(ano, meses), fc, tipo, 1 if tipo == 'estados' else 150)
            df['ano'] = ano
            df.round(5).to_csv(arq, index=False)
            print(f'   {ano} {tipo}: {len(df)} unidades em {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
