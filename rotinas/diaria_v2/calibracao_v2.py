"""A recalibração do ERA5-Land contra a referência do ramo A (SAB-E): quantis, climatologia e teto da precipitação, por pixel e mês
(REGRA_ANO_CORRENTE_SAB_V2.md §2.2; decisão 2a). As contas são as do motor (05b_motor_sab_v1_7_GRAVACAO.py: calib_aditiva, calib_multiplicativa,
aplicar_eqm, teto_chuva e limitar_rs, l.626-720), escritas com numpy. No ramo B nada aqui roda: valem as matrizes de hoje, contra o BR-DWGD.
Da Emenda 10 do D38 está aqui só: a janela dos últimos 5 anos completos (item 2), a razão C3 de 0,8 a 1,5, o teto de 1,5 × o maior dia e a radiação solar
até a de céu claro (item 1). NÃO está: Norte e Sudeste com fator 1; o expoente (Sul 0, Nordeste 0,5, Centro-Oeste 0,5); a interpolação que preserva a
média do mês (D28); a transição suave de 1° entre regiões (D26); o k3 (item 3); a troca do fator só pela regra do D38 §1 (item 4). O fator_c3 não pode ir
para a precipitação sem isso.
O período do ajuste não tem padrão: o desenho é PROPOSTA (§2.2: ajuste 1986–2015, teste 2016–2025, e depois o período mais longo).
Leituras declaradas (⚠): só os dias com as duas bases entram nas médias e nos quantis; o quantil é o do numpy, e o do Earth Engine é aproximado, então as
matrizes não saem iguais no último algarismo; a borda de 1 pixel do motor (expandir_borda) não está aqui.
"""
import numpy as np

from travas_v2 import ErroRotina

FATOR_MAX, FATOR_TETO, NIVEIS = 5.0, 1.5, np.arange(0, 101, 5)
SOMA, FATOR, QUANTIS = ('tasmax', 'tasmin'), ('pr', 'u2', 'rsds'), ('hurs',)
C3_MIN, C3_MAX, C3_ANOS = 0.8, 1.5, 5


def ajustar(variavel, era5, referencia, dias, *, periodo):
    """`era5` e `referencia`: (dias × pixels), NaN = sem dado. Só recebe pixels do Brasil com as duas bases: pixel fora do Brasil,
    ou sem a referência, faz parar. Devolve {mês: parâmetros por pixel}."""
    if variavel not in SOMA + FATOR + QUANTIS:
        raise ErroRotina(f'{variavel}: sem calibração definida')
    par = np.isfinite(era5) & np.isfinite(referencia)
    e, r = np.where(par, era5, np.nan), np.where(par, referencia, np.nan)
    saida = {}
    for mes in range(1, 13):
        q = np.array([d.month == mes and periodo[0] <= d.year <= periodo[1] for d in dias])
        if not par[q].any(axis=0).all():
            raise ErroRotina(f'{variavel}, mês {mes}: pixel sem nenhum dia com as duas bases em {periodo[0]}–{periodo[1]}')
        me, mr = np.nanmean(e[q], axis=0), np.nanmean(r[q], axis=0)
        if variavel in SOMA:
            saida[mes] = {'soma': mr - me}
        elif variavel in FATOR:
            saida[mes] = {'fator': np.minimum(mr / np.maximum(me, 1e-3), FATOR_MAX), 'maior': np.nanmax(r[q], axis=0)}
        else:
            saida[mes] = {'era5': np.nanpercentile(e[q], NIVEIS, axis=0), 'referencia': np.nanpercentile(r[q], NIVEIS, axis=0)}
    return saida


def _quantis(x, qe, qr):
    """Entre dois quantis, linear; fora deles, a diferença do quantil da ponta (aplicar_eqm do motor)."""
    y = x + (qr[0] - qe[0])
    for k in range(len(NIVEIS) - 1):
        y = np.where(x >= qe[k], qr[k] + (x - qe[k]) * (qr[k + 1] - qr[k]) / np.maximum(qe[k + 1] - qe[k], 1e-6), y)
    return np.where(x > qe[-1], x + (qr[-1] - qe[-1]), y)


def aplicar(variavel, era5, dias, parametros, claro=None):
    """`claro`: radiação de céu claro (dias × pixels), obrigatória na radiação solar."""
    if variavel == 'rsds' and claro is None:
        raise ErroRotina('radiação solar sem a de céu claro: o limite do motor não pode ser aplicado')
    y = np.array(era5, float)
    for k, d in enumerate(dias):
        p, x = parametros[d.month], y[k].copy()
        if variavel in SOMA:
            y[k] = x + p['soma']
        elif variavel in QUANTIS:
            y[k] = np.clip(_quantis(x, p['era5'], p['referencia']), 0, 100)
        else:
            y[k] = np.maximum(x * p['fator'], 0)
            if variavel == 'pr':
                y[k] = np.minimum(y[k], np.maximum(x, FATOR_TETO * p['maior']))
            elif variavel == 'rsds':
                y[k] = np.minimum(y[k], claro[k])
    return y


def janela_c3(anos_completos, alvo):
    """Os últimos 5 anos completos da referência antes do ano alvo, em sequência: (primeiro, último)."""
    a = sorted(x for x in set(anos_completos) if x < alvo)[-C3_ANOS:]
    if len(a) < C3_ANOS or a[-1] - a[0] != C3_ANOS - 1:
        raise ErroRotina(f'fator C3 de {alvo}: a referência não tem {C3_ANOS} anos completos em sequência ({a})')
    return a[0], a[-1]


def fator_c3(total_da_referencia, total_do_era5_calibrado):
    """Razão dos totais da região e do mês na janela, de 0,8 a 1,5; sem precipitação no ERA5-Land, 1 (validar_correcao_era5.razao_c3)."""
    if total_do_era5_calibrado <= 0:
        return 1.0
    return min(max(total_da_referencia / total_do_era5_calibrado, C3_MIN), C3_MAX)
