# QC D39 §2b.2 parcial, passo 2: critério 1 (coordenada no Brasil ou a até 50 km da divisa).
# Limite usado: o limite oficial (IBGE BR_Pais) não pôde ser baixado (host recusado pela rede desta sessão). Usa-se
# a máscara dos pixels válidos da grade do SAB (0,1°) já guardada no repositório:
#   pesquisa/dados/capa_mapa_medias.npz, campo 'pr' (394 × 394; canto superior esquerdo -73,9 / 5,4; passo de
#   sab_pedido.TRANSFORM). Pixel válido = dentro do domínio do SAB (Brasil continental).
# Distância = haversine da estação ao CENTRO do pixel válido mais próximo (0 se o próprio pixel é válido).
# Grava trab/fora_br.csv (fonte, codigo, dentro_pixel, dist_km).
#     python3 -I 02_fora_br.py <pasta dados> <pasta repo>
import os
import sys

import numpy as np
import pandas as pd

DADOS, REPO = sys.argv[1], sys.argv[2]
TRAB = os.path.join(DADOS, 'trab')
DX = 0.09999847412109375            # sab_pedido.py, TRANSFORM
X0, Y0 = -73.9000015258789, 5.400000095367432
R = 6371.0


def hav(la1, lo1, la2, lo2):
    la1, lo1, la2, lo2 = map(np.radians, (la1, lo1, la2, lo2))
    a = np.sin((la2 - la1) / 2) ** 2 + np.cos(la1) * np.cos(la2) * np.sin((lo2 - lo1) / 2) ** 2
    return 2 * R * np.arcsin(np.sqrt(np.clip(a, 0, 1)))


def main():
    ok = np.isfinite(np.load(os.path.join(REPO, 'pesquisa/dados/capa_mapa_medias.npz'))['pr'])
    H, W = ok.shape
    # borda: pixel válido com algum vizinho (4) inválido ou na beira da matriz
    pad = np.pad(ok, 1, constant_values=False)
    borda = ok & ~(pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:])
    bi, bj = np.nonzero(borda)
    blat, blon = Y0 - (bi + 0.5) * DX, X0 + (bj + 0.5) * DX
    print(f'máscara: {ok.sum()} pixels válidos, {borda.sum()} de borda')
    L = []
    for f in ('INMET_CONV', 'INMET_AUT', 'ANA_CONV', 'ANA_TELE'):
        m = pd.read_csv(os.path.join(TRAB, f'est_{f}.csv'), dtype={'codigo': str})
        i = np.floor((Y0 - m.lat.to_numpy()) / DX).astype(int)
        j = np.floor((m.lon.to_numpy() - X0) / DX).astype(int)
        na_grade = (i >= 0) & (i < H) & (j >= 0) & (j < W)
        dentro = np.zeros(len(m), bool)
        dentro[na_grade] = ok[i[na_grade], j[na_grade]]
        dist = np.zeros(len(m))
        for k in np.flatnonzero(~dentro):
            dist[k] = hav(m.lat.iat[k], m.lon.iat[k], blat, blon).min()
        L.append(pd.DataFrame({'fonte': f, 'codigo': m.codigo, 'dentro_pixel': dentro, 'dist_km': dist.round(2)}))
        print(f'{f}: {len(m)}; dentro de pixel válido {dentro.sum()}; fora > 50 km {(dist > 50).sum()}; '
              f'entre 40 e 60 km {((dist > 40) & (dist <= 60)).sum()}')
    pd.concat(L).to_csv(os.path.join(TRAB, 'fora_br.csv'), index=False)


if __name__ == '__main__':
    main()
