# D35: estratos usados no quadro de evidências (pesquisa/PROTOCOLO_D35_EVIDENCIAS.md), todos tirados de dados fixos,
# definidos antes de olhar qualquer resultado:
#   clima    índice de aridez (UNEP; Middleton e Thomas 1997) = precipitação ÷ ETo, normal 1961–2025 do SAB
#            (pesquisa/dados/capa_mapa_medias.npz; ETo de Hargreaves-Samani com Tmax e Tmin médias e Ra anual médio):
#            semiárido (< 0,5) · subúmido seco (0,5–0,65) · subúmido úmido (0,65–1,0) · úmido (1,0–1,5) · muito úmido (≥ 1,5)
#   altitude < 200 m · 200–500 m · 500–800 m · ≥ 800 m
#   costa    litoral (< 100 km do mar) · interior. [02/12, auditoria item 8] 'mar' = fora da terra da grade e a leste do
#            Brasil na mesma linha (ao norte só a leste de 51,5° O, por causa das Guianas) ou ao norte dele na mesma
#            coluna a leste de 51,5° O. Antes era a distância a qualquer pixel fora do Brasil: Foz do Iguaçu, Uruguaiana,
#            Corumbá, Tabatinga e Ponta Porã saíam 'litoral'.
#   estacao  DJF · MAM · JJA · SON (do mês)
import os

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
TRANSFORM = [0.09999847412109375, 0, -73.9000015258789, 0, -0.09999847412109375, 5.400000095367432]
CLIMAS = ['semiárido', 'subúmido seco', 'subúmido úmido', 'úmido', 'muito úmido']
ALTS = ['< 200 m', '200–500 m', '500–800 m', '≥ 800 m']
ESTACAO = {12: 'DJF', 1: 'DJF', 2: 'DJF', 3: 'MAM', 4: 'MAM', 5: 'MAM', 6: 'JJA', 7: 'JJA', 8: 'JJA', 9: 'SON', 10: 'SON', 11: 'SON'}
_GRADE = {}


def ra_anual(lat_graus):
    """Radiação no topo da atmosfera média do ano (MJ/m²/dia), FAO-56 eq. 21."""
    lat = np.radians(np.asarray(lat_graus, float))[..., None]
    J = np.arange(1, 366)
    dr = 1 + 0.033 * np.cos(2 * np.pi * J / 365)
    d = 0.409 * np.sin(2 * np.pi * J / 365 - 1.39)
    ws = np.arccos(np.clip(-np.tan(lat) * np.tan(d), -1, 1))
    ra = 24 * 60 / np.pi * 0.0820 * dr * (ws * np.sin(lat) * np.sin(d) + np.cos(lat) * np.cos(d) * np.sin(ws))
    return ra.mean(-1)


def classe_aridez(ai):
    ai = np.asarray(ai, float)
    out = np.full(ai.shape, None, object)
    for lim, nome in zip([0.5, 0.65, 1.0, 1.5, np.inf], CLIMAS):
        sel = (out == None) & (ai < lim) & np.isfinite(ai)  # noqa: E711
        out[sel] = nome
    return out


def grade():
    if not _GRADE:
        from scipy.ndimage import distance_transform_edt
        z = np.load(os.path.join(PESQ, 'dados', 'capa_mapa_medias.npz'))
        pr, tx, tn = z['pr'], z['tmax'], z['tmin']
        n = pr.shape[0]
        lat = TRANSFORM[5] + (np.arange(n) + 0.5) * TRANSFORM[4]
        ra = np.repeat(ra_anual(lat)[:, None], n, 1)
        eto = 0.0023 * 0.408 * ra * ((tx + tn) / 2 + 17.8) * np.sqrt(np.clip(tx - tn, 0, None)) * 365
        terra = np.isfinite(pr)
        _GRADE.update(ai=pr / eto, terra=terra, dist_km=distance_transform_edt(~mascara_mar(terra)) * 11.1)
    return _GRADE


def mascara_mar(terra):
    n = terra.shape[0]
    lon = TRANSFORM[2] + (np.arange(n) + 0.5) * TRANSFORM[0]
    lat = TRANSFORM[5] + (np.arange(n) + 0.5) * TRANSFORM[4]
    J, I = np.meshgrid(np.arange(n), np.arange(n))
    LON, LAT = np.meshgrid(lon, lat)
    maxj = np.where(terra.any(1), np.where(terra, J, -1).max(1), n)
    mini = np.where(terra.any(0), np.where(terra, I, n).min(0), -1)
    leste = (J > maxj[:, None]) & ((LAT < 2) | (LON > -51.5))
    norte = (I < mini[None, :]) & (LON > -51.5)
    return ~terra & (leste | norte)


def ij(lat, lon):
    i = ((TRANSFORM[5] - np.asarray(lat, float)) / -TRANSFORM[4]).astype(int)
    j = ((np.asarray(lon, float) - TRANSFORM[2]) / TRANSFORM[0]).astype(int)
    return np.clip(i, 0, 393), np.clip(j, 0, 393)


def estratos(lat, lon, alt=None):
    """Clima, costa e (se houver) altitude de cada ponto."""
    g = grade()
    i, j = ij(lat, lon)
    ai = g['ai'][i, j]
    out = {'clima': classe_aridez(ai), 'costa': np.where(g['dist_km'][i, j] < 100, 'litoral', 'interior')}
    if alt is not None:
        a = np.asarray(alt, float)
        out['altitude'] = np.select([a < 200, a < 500, a < 800, a >= 800], ALTS, default=None)
    return out


def sintetico():
    assert 35 < ra_anual(0) < 37 and ra_anual(-30) < ra_anual(0)
    assert list(classe_aridez([0.3, 0.6, 0.8, 1.2, 2.0])) == CLIMAS
    e = estratos([-9.0, -3.1, -25.4], [-40.5, -60.0, -49.3], [400, 50, 900])
    assert e['clima'][0] in ('semiárido', 'subúmido seco'), e          # Petrolina
    assert e['clima'][1] in ('úmido', 'muito úmido'), e               # Manaus
    f = estratos([-25.5, -29.75, -19.0, -4.25, -22.53, -22.9, -33.69, -8.05], [-54.6, -57.08, -57.65, -69.94, -55.73, -43.2, -53.46, -34.95])
    assert list(f['costa']) == ['interior'] * 5 + ['litoral'] * 3, f['costa']      # fronteira seca não é litoral
    assert e['costa'][1] == 'interior' and list(e['altitude']) == ['200–500 m', '< 200 m', '≥ 800 m'], e
    print('✅ teste sintético dos estratos: ok (aridez, costa, altitude)', flush=True)


if __name__ == '__main__':
    sintetico()
