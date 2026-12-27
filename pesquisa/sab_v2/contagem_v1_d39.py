"""Quantos pixels do SAB_V1 ficam sem a grade própria e quantos ficam vazios pela máscara do Brasil do D39. Só contagem.

[25/12/2026] Item 8 do bloco do responsável (25/12/2026, 13:32:30 UTC); é o número que ele quer ver antes do "pode gravar"
(nº 369 e 390). Escrito depois do teste pesquisa/sab_v2/teste_contagem_v1_d39.py. Só código: a contagem com as grades e a
máscara reais tem "pode" próprio.
Entrada: a máscara do D39 (mascara_d39), a pasta com os arquivos grade_d39_AAAA_MM.npz (grade_d39.salvar_mes) e a máscara do
SAB_V1 (pesquisa/dados/capa_mapa_medias.npz, 'pr' com valor, como no mascara_d39.compara).
Saída (CSV): pixels do SAB_V1; vazios pela máscara (fora dela, inclusive os que não cabem na grade nova); dentro dela; e, por
banda da grade própria, os pixels do SAB_V1 dentro da máscara sem valor em dia nenhum e os pixels-dia sem valor.
  ⚠ "sem a grade própria" é o pixel do SAB_V1 dentro da máscara em que a banda não tem valor em nenhum dia dos meses lidos; os
    dias soltos saem nos pixels-dia. Os vazios pela máscara não entram nessas duas contagens.
[27/12/2026] A conta foi dividida em `soma_meses` e `linhas`, para somar em blocos (fila_montagem_v2.py), com a mesma saída.
Uso: contagem_v1_d39.py MALHA_DO_IBGE.zip PASTA_DAS_GRADES SAIDA.csv
"""
import csv
import glob
import os
import sys

import numpy as np

import mascara_d39 as M

CURTAS = ('pr', 'tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'vpd', 'eto')
COLUNAS = ('banda', 'contagem', 'pixels', 'pct_dos_pixels_do_SAB_V1', 'pixels_dia', 'pct_dos_pixels_dia')


def pixels_do_v1(regras, capa=M.CAPA):
    """(pixels do SAB_V1 na grade nova (bool), quantos não cabem nela)."""
    rp = regras['pixel']
    forma, passo = (int(rp['linhas']), int(rp['colunas'])), float(rp['passo'])
    v1 = np.isfinite(np.load(capa)['pr'])
    dc = (M.CAPA_OESTE - float(rp['origem_oeste'])) / passo
    dl = (float(rp['origem_norte']) - M.CAPA_NORTE) / passo
    if abs(dc - round(dc)) > 1e-3 or abs(dl - round(dl)) > 1e-3:
        raise ValueError('máscara do SAB_V1: as duas grades não se encaixam')
    li, co = np.nonzero(v1)
    li, co = li + round(dl), co + round(dc)
    cabe = (li >= 0) & (li < forma[0]) & (co >= 0) & (co < forma[1])
    out = np.zeros(forma, bool)
    out[li[cabe], co[cabe]] = True
    return out, int((~cabe).sum())


def soma_meses(caminhos, dentro):
    """O que se soma dos arquivos de mês da grade própria, nos pixels de `dentro`; blocos de meses diferentes se juntam em `linhas`."""
    algum, sem, dias = {c: np.zeros(int(dentro.sum()), bool) for c in CURTAS}, dict.fromkeys(CURTAS, 0), 0
    for caminho in caminhos:
        with np.load(caminho) as z:
            faltam = [c for c in CURTAS if c not in z.files]
            if faltam:
                raise ValueError(f'{os.path.basename(caminho)}: falta a banda {faltam}')
            nd = None
            for c in CURTAS:
                x = z[c]
                if x.ndim != 3 or x.shape[1:] != dentro.shape or (nd is not None and x.shape[0] != nd):
                    raise ValueError(f'{os.path.basename(caminho)}: banda {c} na forma {x.shape}')
                nd = x.shape[0]
                ha = np.isfinite(x[:, dentro])
                algum[c] |= ha.any(axis=0)
                sem[c] += int((~ha).sum())
            dias += nd
    return {'algum': algum, 'sem': sem, 'dias': dias, 'meses': len(caminhos)}


def linhas(v1, fora_da_grade, mascara, somas):
    """As linhas do CSV (ver o texto do módulo), das somas de um ou mais blocos de meses."""
    total, n = int(v1.sum()) + fora_da_grade, int((v1 & mascara).sum())
    dias = sum(s['dias'] for s in somas)

    def linha(banda, nome, pixels='', pixels_dia=''):
        return {'banda': banda, 'contagem': nome, 'pixels': pixels,
                'pct_dos_pixels_do_SAB_V1': '' if pixels == '' or nome == 'meses lidos' else f'{100 * pixels / total:.4f}',
                'pixels_dia': pixels_dia, 'pct_dos_pixels_dia': '' if pixels_dia == '' or not n else f'{100 * pixels_dia / (n * dias):.4f}'}
    saida = [linha('todas', 'pixels do SAB_V1', total), linha('todas', 'vazios pela máscara', total - n),
             linha('todas', 'dentro da máscara', n), linha('todas', 'meses lidos', sum(s['meses'] for s in somas))]
    for c in CURTAS:
        saida.append(linha(c, 'sem a grade própria em dia nenhum', int((~np.any([s['algum'][c] for s in somas], axis=0)).sum())))
        saida.append(linha(c, 'pixels-dia sem valor', pixels_dia=sum(s['sem'][c] for s in somas)))
    return saida


def conta(mascara, pasta_das_grades, regras, capa=M.CAPA):
    """As linhas do CSV, com todos os meses da pasta."""
    v1, fora_da_grade = pixels_do_v1(regras, capa)
    mascara = np.asarray(mascara)
    if mascara.dtype != bool or mascara.shape != v1.shape:
        raise ValueError(f'máscara: bool na forma {v1.shape}, veio {mascara.dtype} {mascara.shape}')
    meses = sorted(glob.glob(os.path.join(pasta_das_grades, 'grade_d39_????_??.npz')))
    if not meses:
        raise ValueError(f'{pasta_das_grades}: nenhum mês da grade própria (grade_d39_AAAA_MM.npz)')
    return linhas(v1, fora_da_grade, mascara, [soma_meses(meses, v1 & mascara)])


def grava(linhas, caminho):
    """Grava o CSV; não regrava."""
    if os.path.exists(caminho):
        raise ValueError(f'{caminho} já existe: não regravo')
    with open(caminho, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLUNAS, lineterminator='\n')
        w.writeheader()
        w.writerows(linhas)


def principal(args):
    if len(args) != 3:
        print(__doc__.rsplit('Uso: ', 1)[1])
        return 2
    import regras_producao_d39 as RG
    regras = RG.regras()
    mascara, _relatorio = M.mascara_do_brasil(args[0], regras)
    grava(conta(mascara, args[1], regras), args[2])
    return 0


if __name__ == '__main__':
    sys.exit(principal(sys.argv[1:]))
