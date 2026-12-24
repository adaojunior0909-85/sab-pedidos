"""Tratamento individual das células com veto no quadro final do D39 (§5, passos 1 a 4): o método trocado só ali.

[24/12/2026] Item 6 do código único do responsável (24/12/2026, 08h49 de Brasília), opções F-1 e P-0. Escrito depois do teste
pesquisa/sab_v2/teste_individual_d39.py. Só com dados sintéticos; rodar de verdade pede outro "pode" dele.

Regras (PROTOCOLO_D39_GRADE_PROPRIA.md, §5 e a nota de 24/12/2026 do tratamento individual):
  - célula: variável × período × região, clima ou Brasil que vá ao tratamento individual (veto, ou o caso da QF-4). No pixel, a região vale
    antes do clima, e o clima antes do Brasil; a região com menos de 10 unidades nunca pede por si, e então segue o clima (QF-5);
  - passo 1: a causa sai de uma lista fixa; é só anotação, não muda conta nenhuma e não tira estação;
  - passo 2: só as redes já admitidas; não há o que fazer aqui;
  - passo 3: só os métodos já calculados na fase 1; o satélite só se passou pela MS-1 e pela SH-1. Em cada dobra, o método da célula é o de
    menor |viés| nas outras nove; na grade e na rede guardada, o de menor |viés| nas dez;
  - passo 4: a regra do §4 uma vez, com as seis métricas (quadro_d39.py). Sem segunda volta: o que ainda tiver veto vai ao passo 5.

Leituras declaradas (⚠, para a revisão):
  ⚠ o |viés| da célula é o do §4: em °C nas temperaturas e em % nas outras, por pixel (as estações dele juntas), e a mediana entre os pixels;
  ⚠ a comparação entre os métodos usa os dias em comum de todos eles, e o pixel entra com pelo menos 365 desses dias no período (QF-2);
  ⚠ no empate fica o método nacional e, entre os outros, a ordem da lista; sem nenhum pixel para comparar, fica o nacional;
  ⚠ método sem nenhuma previsão na célula fica fora da lista dela;
  ⚠ o clima com veto vale também nos pixels da região que não pediu tratamento, como no teste do pixel (QF-5).
Só numpy e módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. As entradas não mudam.
"""
from datetime import date

import numpy as np

import camadas_d39 as CAM
import grade_d39 as GR

P, TX = GR.P, GR.TX
MIN_DIAS = 365                                                           # QF-2
CAUSAS = ('falta de estações', 'serra', 'litoral', 'anos antigos', 'defeito de estação que o controle de qualidade não pegou')      # §5, passo 1


def confere_causas(causas):
    fora = sorted({x for x in (causas or {}).values() if x not in CAUSAS})
    if fora:
        raise ValueError(f'causa fora da lista do §5, passo 1: {", ".join(fora)}')


def celula(regiao, clima, veto):
    """A célula que dá o método do pixel, ('região' | 'clima' | 'Brasil', nome), ou None. `veto`: a saída do quadro_d39.com_veto."""
    if regiao in veto['região']:
        return 'região', regiao
    if clima in veto['clima']:
        return 'clima', clima
    return ('Brasil', 'Brasil') if veto['Brasil'] else None


def _limites(a, b):
    return date(a, 1, 1).toordinal(), date(b, 12, 31).toordinal()


def _nela(cel, pixel, onde):
    return cel[0] == 'Brasil' or onde[pixel][cel[0]] == cel[1]


def celulas(veto):
    return ([('Brasil', 'Brasil')] if veto['Brasil'] else []) + [(t, e) for t in ('região', 'clima') for e in sorted(veto[t])]


def _somas(medidas, erros, sts, a, b):
    """({estação: {'dias', 'o', método: Σ erro}}, métodos que preveem ali), nos dias em comum dos métodos, de `a` a `b`."""
    d0, d1 = _limites(a, b)
    nomes = [n for n, x in erros.items() if any(st in x and ((x[st][0] >= d0) & (x[st][0] <= d1)).any() for st in sts)]
    out = {}
    for st in sts:
        if not nomes or any(st not in erros[n] for n in nomes):
            continue
        dias = None
        for n in nomes:
            d, e = erros[n][st]
            d = np.asarray(d)[(np.asarray(d) >= d0) & (np.asarray(d) <= d1) & np.isfinite(e)]
            dias = d if dias is None else np.intersect1d(dias, d, assume_unique=True)
        s = medidas[st]
        dias = np.intersect1d(dias, np.asarray(s.dia)[~np.isnan(np.asarray(s.valor, float))], assume_unique=True)
        if len(dias):
            x = {'dias': dias, 'o': float(np.asarray(s.valor, float)[np.searchsorted(s.dia, dias)].sum())}
            for n in nomes:
                d, e = erros[n][st]
                x[n] = float(np.asarray(e, float)[np.searchsorted(d, dias)].sum())
            out[st] = x
    return out, nomes


def _vieses(somas, nomes, por_pixel, fora, em_graus):
    """({método: mediana do |viés| entre os pixels}, pixels), sem as estações de `fora`."""
    linhas = []
    for sts in por_pixel.values():
        sts = [st for st in sts if st in somas and st not in fora]
        if not sts:
            continue
        n = sum(len(somas[st]['dias']) for st in sts)
        distintos = n if len(sts) == 1 else len(np.unique(np.concatenate([somas[st]['dias'] for st in sts])))
        if distintos < MIN_DIAS:
            continue
        base = n if em_graus else sum(somas[st]['o'] for st in sts) / 100
        linhas.append([abs(sum(somas[st][m] for st in sts) / base) if base else np.nan for m in nomes])
    if not linhas:
        return {}, 0
    x = np.array(linhas)
    return {m: float(np.nanmedian(x[:, i])) for i, m in enumerate(nomes) if np.isfinite(x[:, i]).any()}, len(linhas)


def escolher(variavel, medidas, erros, pixel_de, onde, grupo, veto, nacional, periodos):
    """{período: {célula: {'dez': método, 'dobras': {dobra: método}, 'viés': {método: |viés|}, 'unidades': pixels}}}. `medidas`: {estação: Serie};
    `erros`: {método: {estação: (dias, previsto − medido)}} da validação cruzada por blocos, na ordem da lista; `grupo`: {estação: dobra}; `veto`:
    {período: a saída do com_veto}; `nacional`: o método que a decisão nacional pôs na grade."""
    if nacional not in erros:
        raise ValueError(f'{variavel}: o método nacional {nacional!r} não está entre os calculados')
    em_graus = variavel in CAM.EM_GRAUS
    ordem = [nacional] + [n for n in erros if n != nacional]
    todas = sorted(set(grupo.values()))
    out = {}
    for per, a, b in periodos:
        out[per] = {}
        for cel in celulas(veto[per]):
            por_pixel = {}
            for st, p in pixel_de.items():
                if st in grupo and _nela(cel, p, onde):
                    por_pixel.setdefault(p, []).append(st)
            somas, nomes = _somas(medidas, erros, [st for v in por_pixel.values() for st in v], a, b)

            def menor(fora):
                v, n = _vieses(somas, nomes, por_pixel, fora, em_graus)
                return min((m for m in ordem if m in v), key=v.get, default=nacional), v, n
            dez, v, n = menor(set())
            out[per][cel] = {'dez': dez, 'viés': v, 'unidades': n,
                             'dobras': {g: menor({st for st in somas if grupo[st] == g})[0] for g in todas}}
    return out


def metodo_por_estacao(escolha, veto, pixel_de, onde, grupo=None):
    """{período: {estação: método}} das estações em célula tratada: o da dobra dela (`grupo`) ou, na rede guardada (sem `grupo`), o das dez."""
    out = {}
    for per, v in veto.items():
        out[per] = {}
        for st, p in pixel_de.items():
            cel = celula(onde[p]['região'], onde[p]['clima'], v)
            if cel is not None and (grupo is None or st in grupo):
                x = escolha[per][cel]
                out[per][st] = x['dez'] if grupo is None else x['dobras'][grupo[st]]
    return out


def trocar(do_nacional, erros, qual, nacional, periodos):
    """Os erros do método nacional, com os do método da célula nos dias de cada período tratado. `qual`: a saída do metodo_por_estacao."""
    out = dict(do_nacional)
    nada = (np.zeros(0, np.int32), np.zeros(0))
    for per, a, b in periodos:
        d0, d1 = _limites(a, b)
        for st, nome in qual.get(per, {}).items():
            if nome == nacional:
                continue
            d, e = (np.asarray(x) for x in out.get(st, nada))
            dn, en = (np.asarray(x) for x in erros[nome].get(st, nada))
            fica, entra = (d < d0) | (d > d1), (dn >= d0) & (dn <= d1)
            d, e = np.concatenate([d[fica], dn[entra]]), np.concatenate([e[fica], en[entra]])
            o = np.argsort(d, kind='stable')
            out[st] = (d[o], e[o])
    return {st: x for st, x in out.items() if len(x[0])}


def trocas(variavel, escolha, veto, regiao, clima, nacional, candidatos, periodos):
    """[{'variável', 'nome', 'método', 'candidato', 'anos', 'máscara'}]: os pixels da grade em que a célula escolheu outro método, por período."""
    regiao, clima = np.asarray(regiao, object), np.asarray(clima, object)
    grade = np.array([r is not None for r in regiao.ravel()]).reshape(regiao.shape)
    out = []
    for per, a, b in periodos:
        v = veto[per]
        nome = np.full(regiao.shape, None, object)
        if v['Brasil']:
            nome[grade] = escolha[per][('Brasil', 'Brasil')]['dez']
        for tipo, onde in (('clima', clima), ('região', regiao)):                             # a região por último: vale sobre o clima
            for e in v[tipo]:
                nome[grade & (onde == e)] = escolha[per][(tipo, e)]['dez']
        for n in sorted({x for x in nome[grade].tolist() if x not in (None, nacional)}):
            out.append({'variável': variavel, **{k: candidatos[n][k] for k in ('nome', 'método', 'candidato')}, 'anos': (a, b), 'máscara': nome == n})
    return out
