# D19 (pesquisa/PROTOCOLO_D19_RONI_ESTIMADO.md, fixado em 30/11/2026, no validacoes-2): o RONI estimado pelo OISST
# nos meses que o CPC ainda não publicou. Teste retrospectivo com a auditoria mensal (estimativa do SAB × CPC):
# para cada trimestre t, finge-se que o CPC ainda não publicou t e t−1; O0 = OISST de t (o atual); Ok = OISST de t −
# média de (OISST − CPC) nos k trimestres publicados antes (t−2, t−3, ...), k = 3, 6, 12. Regra: substitui o O0 o de
# menor erro médio absoluto (MAE) se reduzir o MAE em >= 20% e a fase (El Niño/neutro/La Niña e intensidade) não
# acertar menos. Só lê arquivos. Saída: rotinas/resultados/roni/D19_RESULTADOS.md
#     python rotinas/roni/d19_roni_estimado.py [auditoria.csv]
import glob
import os
import sys

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
PASTA = os.path.join(RAIZ, 'rotinas', 'resultados', 'roni')


def fase(v):
    s = np.sign(v) * (np.abs(v) >= 0.5)
    inten = np.select([np.abs(v) >= 2, np.abs(v) >= 1.5, np.abs(v) >= 1, np.abs(v) >= 0.5], [4, 3, 2, 1], 0)
    return s * inten


def main():
    completa = os.path.join(PASTA, 'd19_serie_completa.csv')
    arq = sys.argv[1] if len(sys.argv) > 1 else (completa if os.path.exists(completa) else
                                                  sorted(glob.glob(os.path.join(PASTA, '*', 'auditoria_RONI_SAB_x_CPC.csv')))[-1])
    d = pd.read_csv(arq, sep=';', decimal=',').sort_values(['ano', 'mes'])
    d['provisorio_tri'] = d.get('provisorio_tri', False).astype(str).str.lower().eq('true')
    d['t'] = d.ano * 12 + d.mes
    d['dif'] = d.RONI_SAB_2c - d.RONI_2c
    serie = d.set_index('t')
    res = []
    for t, r in serie.iterrows():
        linha = {'t': t, 'ano': r.ano, 'mes': r.mes, 'cpc': r.RONI_2c, 'O0': r.RONI_SAB_2c}
        for k in (3, 6, 12):
            ant = [serie.dif.get(t - 2 - j) for j in range(k)]
            ant = [x for x in ant if x is not None and not pd.isna(x)]
            linha[f'O{k}'] = r.RONI_SAB_2c - np.mean(ant) if len(ant) == k else np.nan
        res.append(linha)
    x = pd.DataFrame(res).dropna()
    L = ['# D19: o RONI estimado nos meses sem número do CPC (resultado)', '',
         f'Teste retrospectivo na auditoria mensal `{os.path.relpath(arq, RAIZ)}`: {len(x)} trimestres com os 12 '
         f'anteriores publicados ({int(x.ano.min())}–{int(x.ano.max())}). ', '',
         '| Método | MAE (°C) | Redução × O0 | Fase certa | Viés médio |', '|---|---|---|---|---|']
    f0 = (fase(x.O0) == fase(x.cpc)).mean()
    m0 = (x.O0 - x.cpc).abs().mean()
    melhor = None
    for m, nome in [('O0', 'O0 atual (OISST)'), ('O3', 'O1: desconta 3 trimestres'), ('O6', 'O2: desconta 6'),
                    ('O12', 'O3: desconta 12')]:
        mae = (x[m] - x.cpc).abs().mean()
        acerto = (fase(x[m]) == fase(x.cpc)).mean()
        red = 1 - mae / m0
        L.append(f'| {nome} | {mae:.3f} | {100 * red:+.0f}% | {100 * acerto:.1f}% | {(x[m] - x.cpc).mean():+.3f} |')
        if m != 'O0' and red >= 0.20 and acerto >= f0 and (melhor is None or mae < melhor[1]):
            melhor = (nome, mae)
    rec = x[x.ano >= 2015]
    pv = x.merge(d[['t', 'provisorio_tri']], on='t')
    pv = pv[pv.provisorio_tri]
    if len(pv):
        L += ['', f'Trimestres com OISST provisório ({len(pv)}, os que a operação usa): MAE O0 '
              f'{(pv.O0 - pv.cpc).abs().mean():.3f}; O3 {(pv.O3 - pv.cpc).abs().mean():.3f}; '
              f'O6 {(pv.O6 - pv.cpc).abs().mean():.3f}; O12 {(pv.O12 - pv.cpc).abs().mean():.3f}; viés O0 '
              f'{(pv.O0 - pv.cpc).mean():+.3f}.']
    L += ['', f'Só 2015 em diante ({len(rec)} trimestres): MAE O0 {(rec.O0 - rec.cpc).abs().mean():.3f}; '
          f'O3 {(rec.O3 - rec.cpc).abs().mean():.3f}; O6 {(rec.O6 - rec.cpc).abs().mean():.3f}; '
          f'O12 {(rec.O12 - rec.cpc).abs().mean():.3f}.', '',
          '## Decisão (regra fixada antes)', '',
          (f'**{melhor[0]}** substitui o O0 (reduz o MAE em pelo menos 20% sem errar mais a fase). Entra numa versão nova '
           'do painel e do sab_pedido.py, com K16.' if melhor else
           '**O O0 fica**: nenhum desconto reduziu o erro em 20% sem errar mais a fase. A diferença OISST − CPC não é '
           'persistente o bastante para ser descontada; o aviso de estimativa (Fonte_ENSO) continua.')]
    with open(os.path.join(PASTA, 'D19_RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
