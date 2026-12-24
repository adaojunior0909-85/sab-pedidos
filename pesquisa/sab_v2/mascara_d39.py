"""Máscara do Brasil e região de cada pixel na grade diária do D39 (452 × 391, regras['pixel']).

[23/12/2026] Item (7) da fila de código do responsável (23/12/2026, 16h18 de Brasília): "Grade diária ligada ao programa, com a
máscara do Brasil e a região de cada pixel." Teste pesquisa/sab_v2/teste_mascara_d39.py, escrito junto e rodado também contra o
módulo vazio, em que falha.

Regras (PROTOCOLO_D39_GRADE_PROPRIA.md e registro/SAB_V2_DECISOES.md):
  - a malha é a BR_Pais_2024 do IBGE (escolha (d) de 21/12/2026, l.773; FONTES.md §7), com o SHA-256 do ZIP conferido antes de abrir;
  - o ponto da grade é o centro do pixel (PQ-1, l.625); pixel da BP-1;
  - as ilhas ficam fora da grade continental (l.533);
  - região: a RE-1 (l.640-641) aplicada ao pixel, que não tem UF no cadastro: a da estação com UF mais próxima, pela haversine.

Leituras declaradas (⚠, para a revisão; onde for escolha, "decidido pela recomendação"):
  ⚠ pixel do Brasil = o centro dele está dentro do polígono (a malha não tem os corpos d'água recortados); num centro exatamente
    sobre o contorno, vale o lado que a contagem de cruzamentos der;
  ⚠ grade continental = o maior conjunto de pixels ligados, inclusive na diagonal; os outros (ilhas oceânicas e as costeiras que
    não encostam) saem e são contados;
  ⚠ SIRGAS 2000 (malha) e WGS 84 (grade) são tratados como iguais;
  ⚠ na RE-1, a estação com UF pode ser qualquer uma do cadastro, também a da rede guardada: só a UF e a coordenada entram;
  ⚠ a comparação com a máscara do SAB_V1 (pesquisa/dados/capa_mapa_medias.npz, 394 × 394, outra origem) só conta as diferenças.
[24/12/2026] Item 13 do código único do responsável: a região sai da malha de estados do IBGE (BR_UF_2024), se ele a trouxer antes da
primeira ida com dado real; depois disso, vale a regra de cima até o fim da rodada, e a malha só conta quantos pixels mudariam.
  ⚠ o pixel da máscara cujo centro não cai em nenhum estado (contornos das duas malhas) fica com a regra de cima, e é contado.
Só a biblioteca padrão, numpy e scipy (cKDTree e label). Sem Earth Engine, sem rede, sem gravar nada.
"""
import hashlib
import io
import os
import struct
import zipfile

import numpy as np
from scipy.ndimage import label
from scipy.spatial import cKDTree

import grade_d39 as GR
import limites_d39 as LIM

MALHA = {'arquivo': 'BR_Pais_2024.zip', 'sha256': 'e84c4d4ab199e646b5a180e0f5b7a991fe4c3d424dff8ae3dcf4495992c128d5'}  # FONTES.md §7
CAPA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dados', 'capa_mapa_medias.npz')
CAPA_OESTE, CAPA_NORTE = -73.9000015258789, 5.400000095367432                     # a origem da grade 394 × 394 (sab_pedido.TRANSFORM)


def ler_malha(caminho, sha256=MALHA['sha256'], siglas=False):
    """[[anel (n × 2, longitude e latitude), ...] por registro] do .shp dentro do ZIP, depois de conferir o SHA-256 do ZIP.
    Com `siglas` (malha de estados), {sigla: [anel, ...]}, pelo campo SIGLA_UF do .dbf."""
    with open(caminho, 'rb') as f:
        dados = f.read()
    achado = hashlib.sha256(dados).hexdigest()
    if achado != sha256:
        raise ValueError(f'malha do país: SHA-256 {achado}, esperado {sha256}')
    with zipfile.ZipFile(io.BytesIO(dados)) as z:
        nomes = [n for n in z.namelist() if n.lower().endswith('.shp')]
        if len(nomes) != 1:
            raise ValueError(f'malha do país: {len(nomes)} arquivos .shp no ZIP, esperado 1')
        b = z.read(nomes[0])
        das = _siglas(z) if siglas else None
    if len(b) < 100 or struct.unpack('>i', b[:4])[0] != 9994 or 2 * struct.unpack('>i', b[24:28])[0] != len(b):
        raise ValueError('malha do país: .shp cortado ou que não é shapefile')
    out, p = [], 100
    while p < len(b):
        n = 2 * struct.unpack('>i', b[p + 4:p + 8])[0]
        c = b[p + 8:p + 8 + n]
        p += 8 + n
        tipo = struct.unpack('<i', c[:4])[0]
        if tipo not in (5, 15, 25):                                               # polígono, com ou sem Z e M
            raise ValueError(f'malha do país: registro do tipo {tipo}, esperado polígono')
        partes, pontos = struct.unpack('<ii', c[36:44])
        ini = list(struct.unpack(f'<{partes}i', c[44:44 + 4 * partes])) + [pontos]
        xy = np.frombuffer(c, '<f8', 2 * pontos, 44 + 4 * partes).reshape(-1, 2)
        out.append([xy[a:z_] for a, z_ in zip(ini, ini[1:])])
    if not out:
        raise ValueError('malha do país: nenhum polígono')
    if not siglas:
        return out
    if len(das) != len(out) or len(set(das)) != len(das):
        raise ValueError(f'malha de estados: {len(out)} polígonos e {len(das)} linhas no .dbf ({len(set(das))} siglas)')
    return dict(zip(das, out))


def _siglas(z):
    """As siglas (campo SIGLA_UF) do .dbf do ZIP, na ordem dos registros."""
    nomes = [n for n in z.namelist() if n.lower().endswith('.dbf')]
    if len(nomes) != 1:
        raise ValueError(f'malha de estados: {len(nomes)} arquivos .dbf no ZIP, esperado 1')
    b = z.read(nomes[0])
    n, inicio, tamanho = struct.unpack('<IHH', b[4:12])
    p, onde = 1, None                                                             # o 1º byte de cada linha diz se ela foi apagada
    for i in range(32, inicio - 31, 32):
        if b[i] == 0x0D:
            break
        if b[i:i + 11].split(b'\0')[0] == b'SIGLA_UF':
            onde = p, b[i + 16]
        p += b[i + 16]
    if onde is None:
        raise ValueError('malha de estados: sem o campo SIGLA_UF no .dbf')
    if len(b) < inicio + n * tamanho:
        raise ValueError('malha de estados: .dbf cortado')
    linhas = [b[inicio + k * tamanho:inicio + (k + 1) * tamanho] for k in range(n)]
    if any(x[:1] == b'*' for x in linhas):
        raise ValueError('malha de estados: linha apagada no .dbf')
    return [x[onde[0]:onde[0] + onde[1]].decode('latin-1').strip() for x in linhas]


def dentro(registros, regras):
    """(linhas × colunas) True onde o centro do pixel está dentro de algum registro (número ímpar de cruzamentos a oeste)."""
    rp = regras['pixel']
    nl, nc, passo = int(rp['linhas']), int(rp['colunas']), float(rp['passo'])
    lat = float(rp['origem_norte']) - (np.arange(nl) + 0.5) * passo
    lon = float(rp['origem_oeste']) + (np.arange(nc) + 0.5) * passo
    out = np.zeros((nl, nc), bool)
    for aneis in registros:
        a = np.concatenate([r[:-1] for r in aneis])
        z = np.concatenate([r[1:] for r in aneis])
        for i in range(nl):
            corta = np.flatnonzero((a[:, 1] > lat[i]) != (z[:, 1] > lat[i]))
            if len(corta):
                a1, z1 = a[corta], z[corta]
                x = a1[:, 0] + (lat[i] - a1[:, 1]) * (z1[:, 0] - a1[:, 0]) / (z1[:, 1] - a1[:, 1])
                out[i] |= np.searchsorted(np.sort(x), lon, 'left') % 2 == 1
    return out


def continental(m):
    """(a máscara só com o maior conjunto de pixels ligados, quantos pixels saíram)."""
    grupos, n = label(m, np.ones((3, 3), int))
    if n == 0:
        raise ValueError('máscara do Brasil: nenhum pixel com o centro dentro da malha')
    fica = grupos == 1 + int(np.argmax(np.bincount(grupos[m])[1:]))
    return fica, int(m.sum() - fica.sum())


def mascara_do_brasil(caminho, regras, sha256=MALHA['sha256']):
    """(máscara, relatório) da grade continental."""
    m, fora = continental(dentro(ler_malha(caminho, sha256), regras))
    return m, {'pixels': int(m.sum()), 'fora_da_grade_continental': fora, **compara(m, regras)}


def compara(m, regras, capa=CAPA):
    """Só contagem: os pixels desta máscara e os da máscara do SAB_V1 que não estão na outra."""
    rp = regras['pixel']
    passo = float(rp['passo'])
    v1 = np.isfinite(np.load(capa)['pr'])
    dc = (CAPA_OESTE - float(rp['origem_oeste'])) / passo
    dl = (float(rp['origem_norte']) - CAPA_NORTE) / passo
    if abs(dc - round(dc)) > 1e-3 or abs(dl - round(dl)) > 1e-3:
        raise ValueError('máscara do SAB_V1: as duas grades não se encaixam')
    li, co = np.nonzero(v1)
    li, co = li + round(dl), co + round(dc)
    cabe = (li >= 0) & (li < m.shape[0]) & (co >= 0) & (co < m.shape[1])
    outra = np.zeros(m.shape, bool)
    outra[li[cabe], co[cabe]] = True
    return {'pixels_do_SAB_V1': int(v1.sum()), 'só_nesta': int((m & ~outra).sum()),
            'só_no_SAB_V1': int((outra & ~m).sum() + (~cabe).sum())}


def regiao_dos_pixels(mascara, cadastro, regras):
    """(linhas × colunas) de texto com a região de cada pixel da máscara (RE-1), None fora dela."""
    uf = regras['uf']
    com = []
    for e in cadastro:
        if e.get('UF') is not None:
            n = LIM._normaliza(e['UF'])
            n = uf['siglas'].get(n, n)
            if n in uf['UF_REG']:
                com.append((GR._oc1(e['estação']), float(e['latitude']), float(e['longitude']), uf['UF_REG'][n]))
    if not com:
        raise ValueError('região dos pixels: nenhuma estação com UF no cadastro (RE-1)')
    com.sort(key=lambda x: x[0])                                                  # no empate, a primeira na ordem OC-1
    la, lo = np.array([x[1] for x in com]), np.array([x[2] for x in com])
    pix = np.argwhere(mascara)
    plat, plon = GR.centros(pix, regras)
    xyz = GR._xyz(plat, plon)
    arvore = cKDTree(GR._xyz(la, lo))
    k = min(8, len(com))
    d, i = arvore.query(xyz, k=k)
    d, i = d.reshape(len(pix), k), i.reshape(len(pix), k)
    i = np.where(d <= d[:, :1] + 1e-12, i, len(com)).min(axis=1)
    out = np.full(np.asarray(mascara).shape, None, object)
    out[pix[:, 0], pix[:, 1]] = np.array([x[3] for x in com], object)[i]
    return out


def regiao_pela_malha(mascara, caminho, sha256, pela_estacao, regras):
    """(região de cada pixel pela malha de estados, contagens): onde o centro não cai em nenhum estado, vale `pela_estacao` (regiao_dos_pixels)."""
    uf = regras['uf']
    out, achou = np.asarray(pela_estacao, object).copy(), np.zeros(np.asarray(mascara).shape, bool)
    malha = ler_malha(caminho, sha256, siglas=True)
    estranhas = sorted(x for x in malha if uf['siglas'].get(x, x) not in uf['UF_REG'])
    if estranhas or len(malha) != len(uf['UF_REG']):
        raise ValueError(f"malha de estados: {len(malha)} siglas, esperadas {len(uf['UF_REG'])}; desconhecidas: {estranhas}")
    for sigla in sorted(malha):
        nele = dentro([malha[sigla]], regras) & mascara
        if (nele & achou).any():
            raise ValueError(f'malha de estados: {int((nele & achou).sum())} pixels em mais de um estado ({sigla})')
        achou |= nele
        out[nele] = uf['UF_REG'][uf['siglas'].get(sigla, sigla)]
    muda = mascara & (out != np.asarray(pela_estacao, object))
    conta = {'pixels_com_outra_região': int(muda.sum()), 'pixels_com_outra_região_%': round(100 * int(muda.sum()) / int(mascara.sum()), 2),
             'pixels_fora_de_todos_os_estados': int((mascara & ~achou).sum())}
    for de, para in sorted(set(zip(np.asarray(pela_estacao, object)[muda], out[muda]))):
        conta[f'{de} → {para}'] = int((muda & (pela_estacao == de) & (out == para)).sum())
    return out, conta
