"""Teste sintético da krigagem que cabe na memória (item (4) da fila de código de 23/12/2026): a saída tem de ser igual, número
por número (sem tolerância), à do código do commit 0aff796, copiado abaixo sem mudar nenhuma conta (só os nomes dos módulos). E a
memória tem de caber: o pico medido aqui e a conta para a precipitação inteira. O gabarito é o próprio código de antes, guardado
antes da mudança. Sementes e tamanhos SÓ DESTE TESTE. Sem Earth Engine, sem rede, sem dado real.

Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_krigagem_volume_d39.py   (saída 0 só se tudo passar)
"""
import math
import os
import sys
import tracemalloc
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anomalia_d39 as AN                                                             # noqa: E402
import compacto_d39 as K                                                              # noqa: E402
import cv_volume_d39 as CV                                                            # noqa: E402
import gradiente_d39 as GD                                                            # noqa: E402
import krigagem_d39 as KR                                                             # noqa: E402
import limites_d39 as LIM                                                             # noqa: E402
import regras_producao_d39 as RP                                                      # noqa: E402

P, TX, UR = 'precipitação', 'temperatura máxima do ar', 'umidade relativa do ar'
REGRAS = RP.regras()
D0 = date(1995, 11, 1).toordinal()
FALHAS, OK = [], []


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:500])


# ============================================================ o código do commit 0aff796 (krigagem_d39 e anomalia_d39), copiado
def _padroniza(y, x1, valido, beta):
    """Resíduos do treino padronizados pelo desvio padrão do dia (estação × dia; NaN fora)."""
    r = y - np.einsum('jdp,dp->jd', x1, beta)
    r = np.where(valido & ~np.isnan(r), r, np.nan)
    n = (~np.isnan(r)).sum(axis=0)
    media = np.divide(np.nansum(r, axis=0), n, out=np.zeros(len(n)), where=n > 0)
    var = np.divide(np.nansum((r - media) ** 2, axis=0), n - 1, out=np.zeros(len(n)), where=n > 1)
    sd = np.sqrt(var)
    escala = np.abs(np.where(valido, y, 0.0)).max(axis=0)
    return np.divide(r, sd, out=np.full(r.shape, np.nan), where=(sd > 1e-9 * np.maximum(escala, 1.0)) & ~np.isnan(r))


def _empirico(z, pos, meses, variavel, regras, lote=200):
    """{mês: (centros, semivariância, pares)} dos resíduos padronizados z (estação × dia, NaN = sem)."""
    rk, raio = regras['krigagem'], regras['raio_da_terra_km']
    nc = rk['classes']
    limite = rk['alcance_máximo_em_decaimentos'] * regras['interpolação']['decaimento_km'][variavel]
    largura = limite / nc
    centros = (np.arange(nc) + 0.5) * largura
    i, j, h = KR._pares(pos, limite, raio)
    classe = np.minimum((h / largura).astype(int), nc - 1)
    out = {}
    for m in np.unique(meses).tolist():
        cols = np.flatnonzero(meses == m)
        soma, cont = np.zeros(len(h)), np.zeros(len(h))
        for a in range(0, len(cols), lote):
            zz = z[:, cols[a:a + lote]]
            d = zz[i] - zz[j]
            tem = ~np.isnan(d)
            soma += 0.5 * np.where(tem, d * d, 0.0).sum(axis=1)
            cont += tem.sum(axis=1)
        s = np.bincount(classe, soma, minlength=nc)
        c = np.bincount(classe, cont, minlength=nc)
        if c.sum():
            out[m] = (centros, np.divide(s, c, out=np.zeros(nc), where=c > 0), c)
    return out


class RedeDeHoje:
    _valido = ()                                               # não estava lá: o de hoje prepara as dobras antes

    def prepara(self, quais, processos=1):
        pass

    def __init__(self, series, cad, dobras, variavel, candidatos, covariaveis, regras):
        grupo = dobras['grupo']
        self.variavel, self.cands, self.regras = variavel, candidatos, regras
        self.ests = sorted(grupo, key=CV._oc1)
        pos = {st: i for i, st in enumerate(self.ests)}
        self.grupo = np.array([grupo[st] for st in self.ests])
        sitio = {}
        for s in dobras.get('sítios', []):
            for x in s:
                sitio[x] = set(s)
        self.sitio = [sorted(pos[x] for x in sitio.get(st, set()) | {st} if x in pos) for st in self.ests]
        self.ponto = [(float(cad[st]['latitude']), float(cad[st]['longitude'])) for st in self.ests]
        self.xyz = KR._xyz(self.ponto)
        minhas = {}
        for (_r, st, var), s in series.items():
            if var == variavel and st in grupo:
                if st in minhas:
                    raise ValueError(f'a estação {st} tem {var} em duas redes')
                minhas[st] = s
        self.d0 = min((int(s.dia[0]) for s in minhas.values()), default=0)
        nd = max((int(s.dia[-1]) for s in minhas.values()), default=-1) - self.d0 + 1
        self.dias = np.arange(self.d0, self.d0 + nd)
        self.mes = KR._meses(self.dias) if nd else np.zeros(0, int)

        def quadro(s):
            v = np.full(nd, np.nan)
            dentro = (s.dia >= self.d0) & (s.dia < self.d0 + nd)
            v[s.dia[dentro] - self.d0] = s.valor[dentro]
            return v
        self.y = np.array([quadro(minhas[st]) if st in minhas else np.full(nd, np.nan) for st in self.ests])
        cov = {n: {st: quadro(s) for st, s in (covariaveis or {}).get(n, {}).items() if st in pos}
               for n in {c for cand in candidatos for c in cand['covariáveis'] if c != 'altitude'}}
        alt = {st: cad[st].get('altitude') for st in self.ests}
        self.x = {c: KR._monta(self.ests, alt, cov, c, nd) for c in {cand['covariáveis'] for cand in candidatos}}
        self.valido = {c: ~np.isnan(self.y) & ~np.isnan(x).any(axis=2) for c, x in self.x.items()}
        self._reg, self._vg, self._fit = {}, {}, {}

    def regressoes(self, fora, covs):
        """(XtX, Xty, contagem, β) por dia do treino sem os grupos `fora`."""
        k = (fora, covs)
        if k not in self._reg:
            m = ~np.isin(self.grupo, list(fora))
            x1 = np.where(self.valido[covs][m][..., None], self.x[covs][m], 0.0)
            y = np.where(self.valido[covs][m], self.y[m], 0.0)
            xtx, xty = np.einsum('jdp,jdq->dpq', x1, x1), np.einsum('jdp,jd->dp', x1, y)
            conta = self.valido[covs][m].sum(axis=0)
            self._reg[k] = (xtx, xty, conta, KR._resolve(xtx, xty, conta, x1.shape[2]))
        return self._reg[k]

    def variograma(self, fora, covs, modelo, mes):
        k = (fora, covs)
        if k not in self._vg:
            m = ~np.isin(self.grupo, list(fora))
            beta = self.regressoes(fora, covs)[3]
            val = self.valido[covs][m]
            z = _padroniza(np.where(val, self.y[m], 0.0), np.where(val[..., None], self.x[covs][m], 0.0), val, beta)
            self._vg[k] = _empirico(z, [self.ponto[i] for i in np.flatnonzero(m)], self.mes, self.variavel, self.regras)
        chave = (fora, covs, modelo, mes)
        if chave not in self._fit:
            if mes not in self._vg[k]:
                raise ValueError(f'sem par para o variograma do mês {mes} da {self.variavel} nesta dobra')
            h, g, n = self._vg[k][mes]
            self._fit[chave] = (modelo,) + KR.ajusta(h, g, n, modelo, h[0], h[-1])
        return self._fit[chave]

    def erros(self, i, fora_treino, fora_vg, cands):
        """[(dias, erros)] da estação i para cada candidato, treinado sem os grupos `fora_treino` e sem o sítio dela, com o
        variograma da dobra sem os grupos `fora_vg`."""
        m = ~np.isin(self.grupo, list(fora_treino))
        m[self.sitio[i]] = False
        no_treino = ~np.isin(self.grupo, list(fora_treino))
        tira = [j for j in self.sitio[i] if no_treino[j]]                       # GD-1: saem da regressão do dia
        d2 = ((self.xyz - self.xyz[i]) ** 2).sum(axis=1)
        raio = self.regras['raio_da_terra_km']
        perto = np.flatnonzero(m)
        perto = perto[np.argsort(d2[perto], kind='stable')]
        ordem = sorted(perto.tolist(), key=lambda j: (LIM._haversine(self.ponto[i], self.ponto[j], raio), CV._oc1(self.ests[j])))
        kmax = max(c['vizinhas'] for c in cands)
        por_cov, out = {}, []
        for cand in cands:
            covs = cand['covariáveis']
            if covs not in por_cov:
                xtx, xty, conta, beta = self.regressoes(frozenset(fora_treino), covs)
                if tira:
                    v = self.valido[covs][tira]
                    x1 = np.where(v[..., None], self.x[covs][tira], 0.0)
                    xtx = xtx - np.einsum('jdp,jdq->dpq', x1, x1)
                    xty = xty - np.einsum('jdp,jd->dp', x1, np.where(v, self.y[tira], 0.0))
                    beta = KR._resolve(xtx, xty, conta - v.sum(axis=0), x1.shape[2])
                dias = np.flatnonzero(self.valido[covs][i] & ~np.isnan(beta).any(axis=1))
                idx = np.full((kmax, len(dias)), -1)
                cnt = np.zeros(len(dias), int)
                falta = np.arange(len(dias))
                for j in ordem:
                    if not len(falta):
                        break
                    tem = falta[self.valido[covs][j, dias[falta]]]
                    idx[cnt[tem], tem] = j
                    cnt[tem] += 1
                    falta = falta[cnt[falta] < kmax]
                por_cov[covs] = (dias[cnt > 0], idx[:, cnt > 0], beta)
            dias, idx, beta = por_cov[covs]
            out.append(self._um(i, dias, idx[:cand['vizinhas']], beta, cand, frozenset(fora_vg)))
        return out

    def _um(self, i, dias, idx, beta, cand, fora_vg):
        if not len(dias):
            return np.zeros(0, np.int32), np.zeros(0)
        covs = cand['covariáveis']
        x, y = self.x[covs], self.y
        mes = self.mes[dias]
        chave = np.vstack([idx, mes[None, :]])
        u, inv = np.unique(chave, axis=1, return_inverse=True)
        inv = np.asarray(inv).reshape(-1)
        raio = self.regras['raio_da_terra_km']
        pred = np.empty(len(dias))
        for g in range(u.shape[1]):
            quem = [j for j in u[:-1, g].tolist() if j >= 0]
            vg = self.variograma(fora_vg, covs, cand['modelo'], int(u[-1, g]))
            w = KR._pesos([self.ponto[j] for j in quem], self.ponto[i], vg, raio)
            ds = dias[inv == g]
            yv = w @ y[np.ix_(quem, ds)]
            xv = np.einsum('j,jdp->dp', w, x[np.ix_(quem, ds)])
            pred[inv == g] = yv + np.einsum('dp,dp->d', x[i, ds] - xv, beta[ds])
        if self.variavel in KR.NAO_NEGATIVAS:
            pred = np.maximum(pred, 0.0)
        elif self.variavel == KR.UMIDADE:
            pred = np.clip(pred, 0.0, 100.0)
        return (dias + self.d0).astype(np.int32), pred - y[i, dias]


class AnomaliaDeHoje(AN._Rede):
    def _krig(self, cand):
        return RedeDeHoje(self.series_desvio, self.cad, self.dobras, self.variavel, [cand], self.cov, self.regras)

    def prepara(self, *_a):                                                    # nada adiantado: cada conta na hora, como antes
        pass

    prepara_de_fora = prepara

    def desvio_krigado(self, i, cols, fora_treino, fora_vg, cand):
        """A anomalia (ou razão) krigada no ponto i nas colunas `cols` de self.medida (NaN sem previsão)."""
        r = self._krig(cand)
        covs = tuple(cand['covariáveis'])
        dias = cols + self.d0 - r.d0
        fora = frozenset(fora_treino)
        xtx, xty, conta, beta = r.regressoes(fora, covs)
        tira = [j for j in self.sitio[i].tolist() if self.grupo[j] not in fora]                   # GD-1
        if tira:
            v = r.valido[covs][tira]
            x1 = np.where(v[..., None], r.x[covs][tira], 0.0)
            xtx = xtx - np.einsum('jdp,jdq->dpq', x1, x1)
            xty = xty - np.einsum('jdp,jd->dp', x1, np.where(v, r.y[tira], 0.0))
            beta = KR._resolve(xtx, xty, conta - v.sum(axis=0), x1.shape[2])
        x, y = r.x[covs], r.y
        out = np.full(len(cols), np.nan)
        ok = np.flatnonzero(~np.isnan(x[i, dias]).any(axis=1) & ~np.isnan(beta[dias]).any(axis=1))
        if not len(ok):
            return out
        d = dias[ok]
        idx = np.full((cand['vizinhas'], len(d)), -1)
        cnt = np.zeros(len(d), int)
        falta = np.arange(len(d))
        for j in self._fila(i, fora):
            if not len(falta):
                break
            tem = falta[r.valido[covs][j, d[falta]]]
            idx[cnt[tem], tem] = j
            cnt[tem] += 1
            falta = falta[cnt[falta] < cand['vizinhas']]
        chave = np.vstack([idx, r.mes[d][None, :]])
        u, inv = np.unique(chave, axis=1, return_inverse=True)
        inv = np.asarray(inv).reshape(-1)
        for g in range(u.shape[1]):
            quem = [j for j in u[:-1, g].tolist() if j >= 0]
            if not quem:
                continue
            quais = np.flatnonzero(inv == g)
            ds = d[quais]
            vg = r.variograma(frozenset(fora_vg), covs, cand['modelo'], int(u[-1, g]))
            w = KR._pesos([self.ponto[j] for j in quem], self.ponto[i], vg, self.regras['raio_da_terra_km'])
            yv = w @ y[np.ix_(quem, ds)]
            xv = np.einsum('j,jdp->dp', w, x[np.ix_(quem, ds)])
            out[ok[quais]] = yv + np.einsum('dp,dp->d', x[i, ds] - xv, beta[ds])
        return out


# ============================================================ a rede sintética
def serie(dias, valores):
    d, v = np.array(dias, np.int32), np.array(valores, float)
    return K.Serie(d, v, np.full(len(d), K.AUSENTE, np.int16), np.full(len(d), K.AUSENTE, np.int16))


def rede(var, n=20, nd=230, semente=11, anos=False):
    """Trechos diferentes por estação, furos, dias sem covariável, uma sem altitude, uma sem série, um sítio com duas."""
    rng = np.random.default_rng(semente)
    la, lo = -25 + 5 * rng.random(n), -55 + 5 * rng.random(n)
    la[1], lo[1] = la[0] + 0.001, lo[0]
    alt = np.round(rng.uniform(0, 900, n), 1)
    ests = [f'E{i:02d}' for i in range(n)]
    cad = [{'estação': st, 'rede': 'R', 'latitude': float(la[i]), 'longitude': float(lo[i]), 'região': 'Sul',
            'altitude': None if i == 7 and not anos else float(alt[i])} for i, st in enumerate(ests)]
    if anos:                                                                   # a anomalia precisa das normais de 1991-2020
        dias = np.array([d for a in range(1991, 2021) for m in (1, 7)
                         for d in range(date(a, m, 1).toordinal(), date(a, m, 31).toordinal() + 1)])
    else:
        dias = np.arange(D0, D0 + nd)
    fundo = rng.normal(0, 3, (len(dias), 1)) + rng.normal(0, 1.5, (len(dias), n))
    series, era, sat = {}, {}, {}
    for i, st in enumerate(ests):
        v = 24 - 0.006 * alt[i] + fundo[:, i] + rng.normal(0, 1, len(dias))
        if var == P:
            v = np.maximum(0.0, 3 * fundo[:, i] + rng.normal(0, 2, len(dias)))
        elif var == UR:
            v = np.clip(75 + 6 * fundo[:, i], 0, 100)
        v = np.round(v, 1)
        fica = np.ones(len(dias), bool)
        if not anos:
            a = int(rng.integers(1, nd // 2)) if i % 5 == 2 else 0
            b = int(rng.integers(nd // 2 + 1, nd)) if i % 5 == 4 else nd
            fica[:a] = fica[b:] = False
            fica &= np.repeat(rng.random(nd // 20 + 1) > 0.15, 20)[:nd]
            fica[200:203] = i < 2                                              # três dias com 2 estações: sem regressão
            v[rng.random(nd) < 0.005] = np.nan
        if i != 9 or anos:
            series[('R', st, var)] = serie(dias[fica], v[fica])
        tem = rng.random(len(dias)) > 0.004
        era[st] = serie(dias[tem], (fundo[:, i] * 0.8)[tem])
        sat[st] = serie(dias[tem][5:], np.maximum(0, fundo[:, i])[tem][5:])
    dob = {'grupo': {st: i % 4 for i, st in enumerate(ests)}, 'sítios': [{'E00', 'E01'}]}
    return series, cad, dob, {'ERA5-Land': era, 'CHIRPS': sat}


def roda(modulo, classe, *a, **k):
    guarda = modulo._Rede
    modulo._Rede = classe
    try:
        return modulo.validacao_cruzada(*a, **k)
    finally:
        modulo._Rede = guarda


def iguais(a, b):
    ea, eb = a['erros'].por_estacao, b['erros'].por_estacao
    return ({k: v for k, v in a.items() if k != 'erros'} == {k: v for k, v in b.items() if k != 'erros'} and list(ea) == list(eb)
            and all(np.array_equal(ea[s][0], eb[s][0]) and np.array_equal(ea[s][1], eb[s][1])
                    and ea[s][0].dtype == eb[s][0].dtype for s in ea))


# ============================================================ a mesma saída
def t_mesma_saida():
    for var, sat in ((TX, False), (P, False), (P, True), (UR, False)):
        series, cad, dob, cov = rede(var)
        cands = KR.candidatos(REGRAS, var, satélite=sat)[1 if var == P else 0::3]       # os dois modelos, vizinhas e covariáveis
        for modo in ('blocos', 'uma estação'):
            antes = roda(KR, RedeDeHoje, series, cad, dob, var, 'k', cands, REGRAS, cov, modo)
            nome = f'{var}{" com satélite" if sat else ""}, {modo}'
            confere(f'{nome}: há o que comparar', len(antes['erros']) > 1500, len(antes['erros']))
            agora = KR.validacao_cruzada(series, cad, dob, var, 'k', cands, REGRAS, cov, modo)
            confere(f'{nome}: igual, número por número', iguais(antes, agora))
            guarda = KR.DIAS_POR_BLOCO, KR.PARES_POR_BLOCO
            for dias, pares in ((2, 1), (3, 7), (37, 100)):
                if var == TX and modo == 'blocos':
                    KR.DIAS_POR_BLOCO, KR.PARES_POR_BLOCO = dias, pares
                    try:
                        confere(f'{nome}: blocos de {dias} dias e {pares} pares, igual',
                                iguais(antes, KR.validacao_cruzada(series, cad, dob, var, 'k', cands, REGRAS, cov, modo)))
                    finally:
                        KR.DIAS_POR_BLOCO, KR.PARES_POR_BLOCO = guarda
        if var == TX:
            confere('com 3 processos, igual', iguais(antes, KR.validacao_cruzada(series, cad, dob, var, 'k', cands, REGRAS, cov,
                                                                               modo, processos=3)))


def t_variogramas():
    series, cad, dob, cov = rede(P)
    cad = {c['estação']: c for c in cad}
    cands = KR.candidatos(REGRAS, P, satélite=True)
    a, b = RedeDeHoje(series, cad, dob, P, cands, cov, REGRAS), KR._Rede(series, cad, dob, P, cands, cov, REGRAS)
    for fora in (frozenset(), frozenset([1]), frozenset([0, 3])):
        for covs in a.x:
            confere(f'{sorted(fora)} {covs}: regressões iguais',
                    all(np.array_equal(x, y, equal_nan=True) for x, y in zip(a.regressoes(fora, covs), b.regressoes(fora, covs))))
            for modelo in ('exponencial', 'esférico'):
                confere(f'{sorted(fora)} {covs} {modelo}: variogramas iguais',
                        a.variograma(fora, covs, modelo, 1) == b.variograma(fora, covs, modelo, 1))
            confere(f'{sorted(fora)} {covs}: variogramas empíricos iguais', all(
                np.array_equal(x, y) for m in a._vg[(fora, covs)] for x, y in zip(a._vg[(fora, covs)][m], b._vg[(fora, covs)][m])))


def com_as_outras(cad, dob, n=60):
    """[27/12/2026] O grupo das dobras como na rodada: com as estações que não têm a variável, no meio das outras na ordem de código."""
    rng = np.random.default_rng(21)
    mais = [{'estação': f'E{i % 20:02d}x{i}', 'rede': 'R', 'latitude': float(-25 + 5 * rng.random()), 'longitude': float(-55 + 5 * rng.random()),
             'região': 'Sul', 'altitude': float(rng.uniform(0, 900))} for i in range(n)]
    return cad + mais, dict(dob, grupo={**dob['grupo'], **{c['estação']: i % 4 for i, c in enumerate(mais)}})


def t_grupo_inteiro():
    series, cad, dob, cov = rede(TX)
    cad2, dob2 = com_as_outras(cad, dob)
    cands = KR.candidatos(REGRAS, TX)[0::3]
    vistos, pares = [], KR._pares

    def olha(pos, limite, raio):
        vistos.append(len(pos))
        return pares(pos, limite, raio)
    for modo in ('blocos', 'uma estação'):
        antes = roda(KR, RedeDeHoje, series, cad2, dob2, TX, 'k', cands, REGRAS, cov, modo)
        vistos.clear()
        KR._pares = olha
        try:
            agora = KR.validacao_cruzada(series, cad2, dob2, TX, 'k', cands, REGRAS, cov, modo)
        finally:
            KR._pares = pares
        confere(f'grupo com {len(cad2)} estações, {modo}: igual, número por número', iguais(antes, agora) and len(antes['erros']) > 1500)
        confere(f'grupo com {len(cad2)} estações, {modo}: o variograma só olha as que têm a variável', vistos and max(vistos) <= len(cad), vistos)
        confere(f'grupo com {len(cad2)} estações, {modo}: igual à conta só com as que têm a variável',
                iguais(agora, KR.validacao_cruzada(series, cad, dob, TX, 'k', cands, REGRAS, cov, modo)))
    series, cad, dob, cov = rede(TX, n=12, anos=True)
    cad2, dob2 = com_as_outras(cad, dob)
    params = {g: {'estrato': 'Brasil', 'krigagem': KR.candidatos(REGRAS, TX)[k]} for g, k in ((None, 0), (0, 1), (1, 2), (2, 5), (3, 7))}
    a, b = (AN.validacao_cruzada(series, c, d, TX, 'a', AN.candidatos(REGRAS, TX), REGRAS, params, cov, 'blocos') for c, d in ((cad, dob), (cad2, dob2)))
    confere('anomalia: igual com e sem as estações das outras variáveis', iguais(a, b))


def t_anomalia():
    for var in (TX, P):
        series, cad, dob, cov = rede(var, n=12, anos=True)
        ks = KR.candidatos(REGRAS, var)
        extra = {'limiar': 0.5} if var == P else {'estrato': 'Brasil'}
        params = {g: dict(extra, krigagem=ks[k]) for g, k in ((None, 0), (0, 1), (1, 2), (2, 5), (3, 7))}
        cands = AN.candidatos(REGRAS, var)
        for modo in ('blocos', 'uma estação'):
            a = roda(AN, AnomaliaDeHoje, series, cad, dob, var, 'a', cands[1:], REGRAS, params, cov, modo)
            b = AN.validacao_cruzada(series, cad, dob, var, 'a', cands[1:], REGRAS, params, cov, modo)
            confere(f'anomalia, {var}, {modo}: há o que comparar', len(a['erros']) > 3000, len(a['erros']))
            confere(f'anomalia, {var}, {modo}: igual, número por número', iguais(a, b))
        a = roda(AN, AnomaliaDeHoje, series, cad, dob, var, 'a', cands, REGRAS, params, cov, 'blocos')
        b = AN.validacao_cruzada(series, cad, dob, var, 'a', cands, REGRAS, params, cov, 'blocos', processos=2)
        confere(f'anomalia, {var}: a escolha entre os dois interpoladores, igual', iguais(a, b))


def t_uma_vez_so():
    """[27/12/2026] As somas da regressão da altitude feitas antes de dividir as estações entre os processos: a mesma saída, e nada refeito neles."""
    for var in (TX, P):
        series, cad, dob, cov = rede(var, n=12, anos=True)
        extra = {'limiar': 0.5} if var == P else {'estrato': 'região'}
        params = {g: dict(extra, krigagem=KR.candidatos(REGRAS, var)[3]) for g in (None, 0, 1, 2, 3)}
        guarda, treino, novos = AN._Rede.adianta, GD._Regressao._treino, []

        def conta(self, fora):
            if fora not in self._cache:
                novos.append((os.getpid(), fora))
            return treino(self, fora)
        for modo in ('blocos', 'uma estação'):
            a = (series, cad, dob, var, 'a', AN.candidatos(REGRAS, var), REGRAS, params, cov, modo)
            AN._Rede.adianta = lambda *_x: None
            try:
                antes = AN.validacao_cruzada(*a)
            finally:
                AN._Rede.adianta = guarda
            GD._Regressao._treino = conta
            novos.clear()
            try:
                agora = AN.validacao_cruzada(*a)
            finally:
                GD._Regressao._treino = treino
            confere(f'anomalia, {var}, {modo}: igual com e sem as somas adiantadas', iguais(antes, agora))
            confere(f'anomalia, {var}, {modo}: com 3 processos, igual', iguais(antes, AN.validacao_cruzada(*a, processos=3)))
            confere(f'anomalia, {var}, {modo}: cada treino é feito uma vez', len(set(novos)) == len(novos) and bool(novos) == (var == TX), novos[:3])
            if var == TX:
                g = (series, cad, dob, var, 'g', GD.candidatos(REGRAS, var), REGRAS, modo)
                confere(f'gradiente, {modo}: com 1 e com 3 processos, igual', iguais(GD.validacao_cruzada(*g), GD.validacao_cruzada(*g, processos=3)))
        r = AN._Rede(series, {c['estação']: c for c in cad}, dob, var, REGRAS, params, cov)
        if var == P:
            confere('a ocorrência ocupa 1 byte por dia, com 0 e 1', r.ocorre.v.itemsize == 1 and set(np.unique(r.ocorre.v)) == {0, 1})
            confere('a ocorrência é a dos dias acima do limiar', np.array_equal(r.ocorre.v > 0, r.medida.tem & (r.medida.v > AN.CHUVOSO_ACIMA_MM)))


# ============================================================ a memória
def t_memoria():
    """Pico da rede, de uma regressão e de um variograma, com 400 estações em 8 anos, medido com o tracemalloc."""
    n, nd = 400, 2922
    rng = np.random.default_rng(3)
    ests = [f'M{i:03d}' for i in range(n)]
    cad = {st: {'estação': st, 'latitude': float(-30 + 20 * rng.random()), 'longitude': float(-60 + 20 * rng.random()),
                'altitude': float(rng.uniform(0, 900))} for st in ests}
    dias = np.arange(D0, D0 + nd)
    series = {('R', st, P): serie(dias, rng.gamma(0.5, 8, nd)) for st in ests}
    cov = {c: {st: serie(dias, rng.gamma(0.5, 8, nd)) for st in ests} for c in ('ERA5-Land', 'CHIRPS')}
    dob = {'grupo': {st: i % 4 for i, st in enumerate(ests)}, 'sítios': []}
    cands = KR.candidatos(REGRAS, P, satélite=True)
    covs = ('altitude', 'ERA5-Land', 'CHIRPS')
    pico = {}
    for nome, classe in (('antes', RedeDeHoje), ('agora', KR._Rede)):
        tracemalloc.start()
        r = classe(series, cad, dob, P, cands, cov, REGRAS)
        fica = tracemalloc.get_traced_memory()[0]
        r.variograma(frozenset([0]), covs, 'exponencial', 1)
        pico[nome] = (fica, tracemalloc.get_traced_memory()[1])
        tracemalloc.stop()
        del r
    um = n * nd * 8                                                            # uma variável, em bytes
    print(f'memória, em variáveis de {n} estações × {nd} dias: antes {pico["antes"][0] / um:.1f} guardadas e pico '
          f'{pico["antes"][1] / um:.1f}; agora {pico["agora"][0] / um:.1f} e {pico["agora"][1] / um:.1f}')
    confere('guardadas: o valor, as duas covariáveis e as marcas (3 e 1/4 de variável)', pico['agora'][0] < 3.6 * um, pico)

    def pedaco(n, npares, p=4):
        """O que cada processo usa a mais, no pior momento: um bloco de dias (no ajuste ou no variograma) e um de pares."""
        return n * KR.DIAS_POR_BLOCO * 8 * (4 * p + 6) + min(KR.PARES_POR_BLOCO, npares) * 200 * 8 * 6 + npares * 8 * 12
    raio, limite = REGRAS['raio_da_terra_km'], 2 * REGRAS['interpolação']['decaimento_km'][P]
    pos = [(c['latitude'], c['longitude']) for c in cad.values()]
    npares = len(KR._pares(pos, limite, raio)[0])
    extra = pico['agora'][1] - pico['agora'][0]
    confere('o pico a mais cabe na conta de um pedaço', extra < pedaco(n, npares), (extra, pedaco(n, npares)))
    # a mesma conta com a precipitação inteira: 9 mil estações com trechos cheios de 1961 a 2025; os pares até 400 km crescem
    # com o quadrado do número de estações (as deste teste estão numa área de 20° × 20°, menor que o Brasil)
    N, ND = 9000, 23741
    fixo, um_processo = N * ND * (8 * 3 + 2), pedaco(N, int(npares * (N / n) ** 2))
    print(f'precipitação inteira com satélite, pela conta: {fixo / 2 ** 30:.1f} GiB divididos entre os processos e '
          f'{um_processo / 2 ** 30:.2f} GiB em cada um; antes, só guardados: {pico["antes"][0] / um * N * ND * 8 / 2 ** 30:.0f} GiB')
    confere('precipitação inteira: 4 processos em menos de 12 GiB', fixo + 4 * um_processo < 12 * 2 ** 30)


def main():
    for t in (t_mesma_saida, t_variogramas, t_grupo_inteiro, t_anomalia, t_uma_vez_so, t_memoria):
        try:
            t()
        except Exception as e:                                                        # noqa: BLE001
            import traceback
            FALHAS.append(t.__name__)
            print('ERRO:', t.__name__, type(e).__name__, str(e)[:300])
            traceback.print_exc(limit=4)
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)


if __name__ == '__main__':
    main()
