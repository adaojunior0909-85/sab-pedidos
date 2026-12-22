"""Versão de volume da etapa das duplicatas do D39: a mesma saída do duplicatas_d39.duplicatas, com as séries em arranjos e
sem comparar todos os pares de estações.

[22/12/2026] Item (25) do "pode" do responsável de 22/12/2026 10:13:33 UTC (R-1 (a)): "quatro versões de volume (duplicatas,
QC, validação cruzada e decisão), aceitas só com a mesma saída das funções de hoje". Escrita depois do teste
pesquisa/sab_v2/teste_duplicatas_volume_d39.py (rodado antes contra a função vazia).

Nenhuma regra está neste arquivo: cada par é decidido pelo próprio duplicatas_d39.duplicatas, que segue como gabarito. O que
muda é só quem ele recebe:
  1. por variável, um índice acha os pares candidatos (a ≤ a distância máxima do `regras`, ou com o mesmo código OMM ou
     ICAO), com a mesma distância haversine do duplicatas_d39.py;
  2. as estações ligadas por esses pares formam grupos; a função de hoje roda em cada grupo, com as linhas só dele, e as
     estações sem par candidato nem entram (não há par delas para decidir);
  3. as tabelas dos grupos são juntadas na ordem da função de hoje (variável, e as duas séries em ordem de rede e código), e
     as contagens (CN-1) são refeitas com o pareamento inteiro e com o índice das faixas informativas.

Por que dá o mesmo: um par só depende das duas séries, das fichas e do cadastro das duas; uma série só sai por um par do
próprio grupo; as contagens só somam pares e distâncias.

Entrada: `series` e `vento` no formato do compacto_d39.py (compactar e compactar_vento); cadastro, fichas e regras iguais aos
da função de hoje. Saída: o mesmo dicionário das três tabelas.
⚠ A memória de um grupo é a das linhas dele em lista; um grupo é de estações a ≤ 1 km umas das outras, em cadeia.
Só numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A função não muda a entrada.
"""
import math

import numpy as np

import compacto_d39 as K
import duplicatas_d39 as REF


def pares_ate(posicoes, km, raio):
    """[(i, j, distância)] com i < j e distância ≤ km, na ordem (i, j). O filtro final é o _haversine do duplicatas_d39.py; a
    latitude e a corda só escolhem quem medir."""
    n = len(posicoes)
    if n < 2:
        return []
    lat = np.radians(np.array([p[0] for p in posicoes], float))
    lon = np.radians(np.array([p[1] for p in posicoes], float))
    xyz = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], axis=1)
    ang = min(km / raio, math.pi)
    faixa = ang * (1 + 1e-6) + 1e-9
    corda2 = (2 * math.sin(ang / 2) * (1 + 1e-6) + 1e-9) ** 2
    ordem = np.argsort(lat, kind='stable')
    lat_o, xyz_o = lat[ordem], xyz[ordem]
    fim = np.searchsorted(lat_o, lat_o + faixa, side='right')
    out = []
    for a in range(n):
        b = np.arange(a + 1, fim[a])
        if len(b) == 0:
            continue
        dif = xyz_o[b] - xyz_o[a]
        for x in b[(dif * dif).sum(axis=1) <= corda2]:
            i, j = sorted((int(ordem[a]), int(ordem[x])))
            d = REF._haversine(*posicoes[i], *posicoes[j], raio)
            if d <= km:
                out.append((i, j, d))
    return sorted(out)


def _grupos(n, pares):
    pai = list(range(n))

    def raiz(x):
        while pai[x] != x:
            pai[x] = pai[pai[x]]
            x = pai[x]
        return x
    for i, j in pares:
        a, b = raiz(i), raiz(j)
        if a != b:
            pai[max(a, b)] = min(a, b)
    g = {}
    for i in sorted({x for p in pares for x in p}):
        g.setdefault(raiz(i), []).append(i)
    return [g[r] for r in sorted(g)]


def duplicatas(series, cadastro, fichas, vento, regras):
    """A mesma saída de duplicatas_d39.duplicatas(diario, cadastro, fichas, vento_medido, regras)."""
    rd, raio = regras['duplicatas'], regras['raio_da_terra_km']
    cad = {(str(e['rede']), str(e['estação'])): e for e in REF._linhas(cadastro)}
    com_medida = {k for k, w in vento.items() if not np.isnan(w.velocidade).all()}
    por_var = {}
    for rede, est, var in series:
        por_var.setdefault(var, set()).add((rede, est))
    if com_medida:
        por_var.setdefault(REF.VENTO, set())
    redes_faixa = set(rd['redes_do_INMET']) | set(rd['redes_da_ANA'])
    faixas = sorted(rd['faixas_informativas_km'])

    pareamento, retiradas, contagens = [], [], []
    for var in sorted(por_var):
        ps = sorted((e for e in por_var[var] | (com_medida if var == REF.VENTO else set()) if e in cad), key=REF._ordem_saida)
        pos = [(float(cad[e]['latitude']), float(cad[e]['longitude'])) for e in ps] if len(ps) > 1 else []

        # ---- candidatos: a distância máxima, e o mesmo código OMM ou ICAO (3A)
        perto = pares_ate(pos, rd['distância_máxima_km'], raio)
        candidatos = {(i, j) for i, j, _d in perto}
        for c in ('código_OMM', 'código_ICAO'):
            iguais = {}
            for i, e in enumerate(ps):
                x = cad[e].get(c)
                if not REF._vazio(x):
                    iguais.setdefault(str(x).strip(), []).append(i)
            for ii in iguais.values():
                candidatos |= {(a, b) for m, a in enumerate(ii) for b in ii[m + 1:]}

        # ---- cada grupo pela função de hoje
        linhas_var, saem = [], {}
        for g in _grupos(len(ps), candidatos):
            es = [ps[i] for i in g]
            diario = [l for e in es if (e[0], e[1], var) in series
                      for l in K.linhas_da_serie((e[0], e[1], var), series[(e[0], e[1], var)])]
            medido = [l for e in es if e in vento for l in K.linhas_do_vento(e, vento[e])] if var == REF.VENTO else []
            r = REF.duplicatas(diario, [cad[e] for e in es], fichas, medido, regras)
            linhas_var += r['pareamento']
            for x in r['séries_retiradas']:
                saem[(x['rede'], x['estação'])] = x
        linhas_var.sort(key=lambda p: (REF._ordem_saida((p['fonte_a'], p['codigo_a'])),
                                       REF._ordem_saida((p['fonte_b'], p['codigo_b']))))
        pareamento += linhas_var
        for p in linhas_var:                                               # a ordem do primeiro par que tira cada série
            if p['reprovada_por_este_par']:
                for e in ((p['fonte_a'], p['codigo_a']), (p['fonte_b'], p['codigo_b'])):
                    if REF._rot(e) == p['reprovada_por_este_par'] and e in saem:
                        retiradas.append(saem.pop(e))

        # ---- contagens (CN-1 e 1A), como na função de hoje
        em_par = {ps[x] for i, j, _d in perto for x in (i, j)}
        menor = {}                                                         # distância até o INMET ou a ANA mais perto
        for i, j, d in pares_ate(pos, faixas[-1], raio) if faixas else []:
            for a, b in ((i, j), (j, i)):
                if ps[b][0] in redes_faixa and d < menor.get(a, math.inf):
                    menor[a] = d
        for rede in sorted({e[0] for e in ps}, key=lambda x: x.encode('utf-8')):
            lin = {'rede': rede, 'variável': var, 'duplicatas': 0, 'inconclusivas': 0, 'co_localizadas': 0, 'novas': 0}
            for km in faixas:
                lin[f'faixa_{km:g}_km'] = 0
            lin['pares_A_DECIDIR'] = 0
            for p in linhas_var:
                if rede not in (p['fonte_a'], p['fonte_b']):
                    continue
                if p['decisao'] in REF.DUPLICATAS:
                    lin['duplicatas'] += 1
                    if p['fonte_original'] == REF.A_DECIDIR:
                        lin['pares_A_DECIDIR'] += 1
                elif p['decisao'] == 'INCONCLUSIVO':
                    lin['inconclusivas'] += 1
                elif p['decisao'] == 'NAO_DUPLICATA':
                    lin['co_localizadas'] += 1
            for i, e in enumerate(ps):
                if e[0] != rede or (e[0], e[1], var) not in series:
                    continue
                if e not in em_par:
                    lin['novas'] += 1
                for km in faixas:
                    if menor.get(i, math.inf) <= km:
                        lin[f'faixa_{km:g}_km'] += 1
            contagens.append(lin)
    return {'séries_retiradas': retiradas, 'pareamento': pareamento, 'contagens': contagens}
