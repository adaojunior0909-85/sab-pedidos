# Faixas de cor de TODOS os mapas da capa da página de pedido (uma definição só, usada por capa_mapa.py,
# capa_anomalia.py e, pelo JSON que eles gravam, pela legenda da página). Cada mapa: 8 limites → 9 faixas, em três
# famílias de cor (pedido do responsável, 30/11/2026). A legenda mostra os limites entre as cores.
import json

import numpy as np

PR = ['8c510a', 'd8a35d', 'f6e08b', 'c7e9a0', '7fc97f', '2e9e5b', '6baed6', '2171b5', '08306b']    # pouca→muita
PR_DIF = ['8c510a', 'bf812d', 'dfc27d', 'f6e8c3', 'f5f5f5', 'c7eae5', '80cdc1', '35978f', '01665e']  # seco→úmido
TEMP = ['313695', '4575b4', '74add1', 'fee090', 'fdae61', 'f46d43', 'd73027', 'a50026', '67001f']  # frio→quente
T_DIF = ['2166ac', '4393c3', '92c5de', 'd1e5f0', 'f7f7f7', 'fddbc7', 'f4a582', 'd6604d', 'b2182b']

FAIXAS = {
    # normais 1961–2025 (capa_mapa.py)
    'normal_precipitacao': ([600, 900, 1200, 1500, 1800, 2100, 2500, 3000], PR, 'mm'),
    'normal_tmax': ([22, 24, 26, 27, 28, 29, 30, 32], TEMP, '°C'),
    'normal_tmin': ([10, 12, 14, 16, 18, 19, 20, 22], TEMP, '°C'),
    # janelas (capa_anomalia.py): valor
    'valor_precipitacao': ([10, 25, 50, 75, 100, 150, 200, 300], PR, 'mm'),
    'valor_tmax': ([20, 24, 27, 30, 32, 34, 36, 38], TEMP, '°C'),
    'valor_tmin': ([8, 11, 14, 17, 19, 21, 23, 25], TEMP, '°C'),
    # janelas: diferença para o normal
    'dif_precipitacao': ([-75, -50, -25, -10, 10, 25, 50, 75], PR_DIF, '%'),
    'dif_tmax': ([-3, -2, -1, -0.5, 0.5, 1, 2, 3], T_DIF, '°C'),
    'dif_tmin': ([-3, -2, -1, -0.5, 0.5, 1, 2, 3], T_DIF, '°C'),
}


def classe(v, limites):
    """Índice da faixa (0 a 8): faixa k vai de limites[k-1] (incluído) a limites[k] (excluído)."""
    return np.searchsorted(limites, np.nan_to_num(v), side='right')


def png(v, chave, arq, escala=2):
    from PIL import Image
    lim, cores, _ = FAIXAS[chave]
    rgb = np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in cores], float)[classe(v, lim)]
    alfa = np.where(np.isfinite(v), 255, 0)
    img = Image.fromarray(np.dstack([rgb, alfa]).astype(np.uint8), 'RGBA')
    img.resize((img.width * escala, img.height * escala), Image.NEAREST).save(arq, optimize=True)


def para_json(chaves):
    return {k: {'lim': FAIXAS[k][0], 'cor': ['#' + c for c in FAIXAS[k][1]], 'un': FAIXAS[k][2]} for k in chaves}


def teste():
    assert classe(np.array([0, 9.99, 10, 299, 300, 1e4]), FAIXAS['valor_precipitacao'][0]).tolist() == [0, 0, 1, 7, 8, 8]
    assert classe(np.array([-100, -75, -10.1, -10, 0, 9.9, 10, 80]), FAIXAS['dif_precipitacao'][0]).tolist() == [0, 1, 3, 4, 4, 4, 5, 8]
    for k, (lim, cores, _) in FAIXAS.items():
        assert len(lim) == 8 and len(cores) == 9 and lim == sorted(lim), k
    print('✅ faixas: ok', flush=True)


if __name__ == '__main__':
    teste()
    print(json.dumps(para_json(FAIXAS), ensure_ascii=False)[:200])
