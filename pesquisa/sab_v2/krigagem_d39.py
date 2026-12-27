"""Concorrente "krigagem com covariáveis" do D39: regressão das covariáveis em cada dia e krigagem ordinária dos resíduos,
com o variograma ajustado por variável × mês do calendário × dobra, na validação cruzada da VA-1.

[23/12/2026] "Pode" do responsável de 23/12/2026 04:44:35 UTC ("Código da krigagem"): "escrever o concorrente de krigagem
com covariáveis pela LC-1 (v) e pelo VG-1 (D39 l.604 e rascunho l.532: resíduos da regressão das covariáveis em cada dia,
por variável, mês e dobra, 20 classes, mínimos quadrados com peso pelo número de pares e os limites gravados), com o teste
de um campo de variograma conhecido, e o satélite como covariável só na precipitação (IN-8)." Escrito depois do teste
pesquisa/sab_v2/teste_krigagem_d39.py (rodado antes contra o módulo vazio).

Protocolo (PROTOCOLO_D39_GRADE_PROPRIA.md e RASCUNHO_LIMITES_S3_D39.md):
  - LC-1 (v) (D39 l.603): variograma {exponencial; esférico}, vizinhas {8; 16}, covariáveis {altitude; altitude e ERA5-Land
    do mesmo dia e da mesma variável}, o satélite só na precipitação (IN-8, l.601); os três números do variograma ajustados
    em cada dobra, sem lista;
  - VG-1 (D39 l.604; rascunho l.532): um variograma por variável × mês do calendário × dobra, com os resíduos diários
    padronizados pelo desvio padrão do dia; 20 classes iguais de 0 até o dobro do decaimento do autor; mínimos quadrados com
    peso pelo número de pares; pepita e patamar ≥ 0, alcance entre o menor e o maior centro das classes;
  - VA-1, RC-1, RB-1, DB-3, GD-1 e a escolha (E) como no cv_volume_d39 (validação de dentro por blocos, mediana dos RMSE).

As covariáveis chegam prontas, na data do dia D da estação (JD-1 e LP-1 são do leitor, não deste módulo):
covariaveis = {'ERA5-Land': {estação: compacto_d39.Serie}, 'CHIRPS': {estação: Serie}}. A altitude é a do cadastro (a decidida).

Leituras declaradas (⚠; onde for escolha, "decidido pela recomendação" pela exceção de 23/12; para a revisão):
  ⚠ satélite: é um concorrente à parte (emenda 1, item 2, l.177-184), com as mesmas listas e o CHIRPS somado às
    covariáveis: {altitude; altitude e ERA5-Land} com CHIRPS [decidido pela recomendação];
  ⚠ modelos: exponencial γ = c0 + c·(1 − e^(−h/a)) e esférico γ = c0 + c·(1,5·h/a − 0,5·(h/a)³) até a, depois c0 + c;
    γ(0) = 0; o "alcance" é o a, como no gstat (o alcance prático da exponencial é 3a) [decidido pela recomendação];
  ⚠ regressão de cada dia: mínimos quadrados com intercepto, sem pesos, nas estações do treino com valor e covariáveis no
    dia; com menos estações que coeficientes, o dia não é previsto;
  ⚠ resíduo padronizado pelo desvio padrão amostral (n − 1) dos resíduos do dia; dia com desvio 0 fica fora do variograma;
  ⚠ empate da soma dos quadrados no ajuste (tolerância relativa 1e-9): vale o maior alcance [decidido pela recomendação];
  ⚠ variograma empírico: os pares de todos os dias do mês juntos (semivariância média e número de pares por classe), nos
    pares a até o dobro do decaimento do autor; a classe é ⌊h ÷ largura⌋, com o extremo na última;
  ⚠ distância haversine com o raio do projeto; vizinhas: as K mais próximas com valor e covariáveis no dia, o empate pelo
    código (como no interpolar); krigagem ordinária dos resíduos; sistema singular resolvido pelos mínimos quadrados;
  ⚠ GD-1: as estações do sítio do alvo saem da regressão e das vizinhas; o variograma é o da dobra (não é refeito por alvo);
    em "uma estação de fora", o variograma é o da dobra de blocos da estação;
  ⚠ a previsão fica nos limites físicos: precipitação, velocidade do vento e radiação solar ≥ 0; umidade relativa do ar de 0
    a 100 [decidido pela recomendação];
  ⚠ menos de 3 classes com pares, ou estação prevista sem nenhum candidato: ValueError (não fixado).

[23/12/2026] Item (4) da fila de código do responsável (23/12/2026, 16h18 de Brasília): "Krigagem que caiba na memória, com a
mesma saída da de hoje nos testes." Só a memória muda (teste_krigagem_volume_d39.py compara com o código de antes, número por
número): cada variável fica uma vez só, do primeiro ao último dia de cada estação; a regressão e a padronização são feitas em
blocos de DIAS_POR_BLOCO dias, e o variograma em blocos de PARES_POR_BLOCO pares, sem mudar a ordem de nenhuma soma. As
regressões e os variogramas das dobras são preparados antes de dividir as estações entre os processos.
[27/12/2026, nº 519] O variograma só percorre os pares em que as duas estações têm valor: os outros somavam zero (o grupo das dobras tem as
estações de todas as variáveis). A saída é a mesma; só o tempo muda.
Só numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import itertools
import math
from datetime import date

import numpy as np

import cv_volume_d39 as CV
import limites_d39 as LIM

P = 'precipitação'
NAO_NEGATIVAS = (P, 'velocidade do vento a 2 m', 'radiação solar')
UMIDADE = 'umidade relativa do ar'
EPOCA = date(1970, 1, 1).toordinal()
DIAS_POR_BLOCO = 256                          # só o tamanho do pedaço de cada conta; não muda nenhum resultado
PARES_POR_BLOCO = 5000


def candidatos(regras, variavel, satélite=False):
    """As combinações da LC-1 (v), na ordem da lista (a que desempata na RB-1)."""
    rk = regras['krigagem']
    if satélite and variavel != P:
        raise ValueError('o satélite só vale como covariável na precipitação (IN-8)')
    covs = [tuple(c) + (('CHIRPS',) if satélite else ()) for c in rk['covariáveis']]
    return [{'variável': variavel, 'modelo': m, 'vizinhas': n, 'covariáveis': c}
            for m, n, c in itertools.product(rk['modelos'], rk['vizinhas'], covs)]


# ------------------------------------------------------------------------------------------------ variograma
def _forma(h, a, modelo):
    x = h / a
    if modelo == 'exponencial':
        return -np.expm1(-x)
    if modelo == 'esférico':
        return np.where(x < 1, 1.5 * x - 0.5 * x ** 3, 1.0)
    raise ValueError(f'modelo de variograma desconhecido: {modelo!r}')


def _nnls2(f, g, w):
    """(c0, c, soma dos quadrados com peso) de g ≈ c0 + c·f, com c0, c ≥ 0."""
    sw, swf, swff = w.sum(), (w * f).sum(), (w * f * f).sum()
    swg, swfg = (w * g).sum(), (w * f * g).sum()
    opcoes = [(0.0, 0.0), (max(swg / sw, 0.0), 0.0), (0.0, max(swfg / swff, 0.0) if swff > 0 else 0.0)]
    det = sw * swff - swf * swf
    if det > 1e-12 * sw * swff:
        c0, c = (swff * swg - swf * swfg) / det, (sw * swfg - swf * swg) / det
        if c0 >= 0 and c >= 0:
            opcoes.append((c0, c))
    return min(((c0, c, float((w * (g - c0 - c * f) ** 2).sum())) for c0, c in opcoes), key=lambda x: x[2])


def ajusta(h, g, n, modelo, a_min, a_max):
    """(c0, c, a) por mínimos quadrados com peso n: para cada alcance a, c0 e c são lineares (com c0, c ≥ 0); o a sai de uma
    grade fina em escala logarítmica entre a_min e a_max, refinada pela seção áurea."""
    tem = n > 0
    if tem.sum() < 3:
        raise ValueError('variograma com menos de 3 classes com pares')
    h, g, w = h[tem], g[tem], n[tem].astype(float)

    def sse(a):
        return _nnls2(_forma(h, a, modelo), g, w)[2]
    grade = np.exp(np.linspace(math.log(a_min), math.log(a_max), 400))
    s = np.array([sse(a) for a in grade])
    k = int(np.flatnonzero(s <= s.min() * (1 + 1e-9))[-1])                       # empate: o maior alcance
    lo, hi = grade[max(k - 1, 0)], grade[min(k + 1, len(grade) - 1)]
    r = (math.sqrt(5) - 1) / 2
    for _ in range(60):
        x1, x2 = hi - r * (hi - lo), lo + r * (hi - lo)
        lo, hi = (lo, x2) if sse(x1) <= sse(x2) else (x1, hi)
    a = (lo + hi) / 2
    a = a if sse(a) < s[k] * (1 - 1e-9) else grade[k]
    c0, c, _ = _nnls2(_forma(h, a, modelo), g, w)
    return float(c0), float(c), float(a)


def _xyz(pos):
    la, lo = np.radians(np.asarray(pos, float)).T
    return np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)], axis=1)


def _pares(pos, limite, raio):
    """(i, j, h) de todos os pares i < j com distância haversine ≤ limite."""
    x = _xyz(pos)
    corda2 = (2 * math.sin(min(limite / raio, math.pi) / 2)) ** 2 * (1 + 1e-9)
    ii, jj = [], []
    for i in range(len(x) - 1):
        d2 = ((x[i + 1:] - x[i]) ** 2).sum(axis=1)
        j = np.flatnonzero(d2 <= corda2) + i + 1
        ii.append(np.full(len(j), i))
        jj.append(j)
    i = np.concatenate(ii) if ii else np.zeros(0, int)
    j = np.concatenate(jj) if jj else np.zeros(0, int)
    h = 2 * raio * np.arcsin(np.minimum(1.0, np.linalg.norm(x[i] - x[j], axis=1) / 2)) if len(i) else np.zeros(0)
    fica = h <= limite
    return i[fica], j[fica], h[fica]


def _meses(dias):
    return (np.asarray(dias, np.int64) - EPOCA).astype('datetime64[D]').astype('datetime64[M]').astype(int) % 12 + 1


def _empirico(z, pos, meses, variavel, regras, lote=200):
    """{mês: (centros, semivariância, pares)} dos resíduos padronizados z (estação × dia, NaN = sem; ou a função que dá as
    colunas pedidas)."""
    colunas = z if callable(z) else (lambda quais: z[:, quais])
    rk, raio = regras['krigagem'], regras['raio_da_terra_km']
    nc = rk['classes']
    limite = rk['alcance_máximo_em_decaimentos'] * regras['interpolação']['decaimento_km'][variavel]
    largura = limite / nc
    centros = (np.arange(nc) + 0.5) * largura
    i, j, h = _pares(pos, limite, raio)
    classe = np.minimum((h / largura).astype(int), nc - 1)
    out = {}
    for m in np.unique(meses).tolist():
        cols = np.flatnonzero(meses == m)
        soma, cont = np.zeros(len(h)), np.zeros(len(h))
        for a in range(0, len(cols), lote):
            zz = colunas(cols[a:a + lote])
            # [27/12/2026] só os pares em que as duas estações têm algum valor nestes dias: os outros somavam zero
            com = ~np.isnan(zz).all(axis=1)
            usa = np.flatnonzero(com[i] & com[j])
            for b in range(0, len(usa), PARES_POR_BLOCO):
                f = usa[b:b + PARES_POR_BLOCO]
                d = zz[i[f]] - zz[j[f]]
                tem = ~np.isnan(d)
                soma[f] += 0.5 * np.where(tem, d * d, 0.0).sum(axis=1)
                cont[f] += tem.sum(axis=1)
        s = np.bincount(classe, soma, minlength=nc)
        c = np.bincount(classe, cont, minlength=nc)
        if c.sum():
            out[m] = (centros, np.divide(s, c, out=np.zeros(nc), where=c > 0), c)
    return out


# ------------------------------------------------------------------------------------------------ regressão e krigagem
def _resolve(xtx, xty, conta, p):
    """β de cada dia (dias × p); NaN no dia com menos estações que coeficientes."""
    beta = np.full(xty.shape, np.nan)
    ok = conta >= p
    if ok.any():
        beta[ok] = np.einsum('dpq,dq->dp', np.linalg.pinv(xtx[ok]), xty[ok])
    return beta


def _residuo(y, x1, valido, beta):
    """Resíduos do treino (estação × dia; NaN fora)."""
    r = y - np.einsum('jdp,dp->jd', x1, beta)
    return np.where(valido & ~np.isnan(r), r, np.nan)


def _desvio(r, y, valido):
    """O desvio padrão dos resíduos de cada dia; NaN no dia que fica fora do variograma."""
    n = (~np.isnan(r)).sum(axis=0)
    media = np.divide(np.nansum(r, axis=0), n, out=np.zeros(len(n)), where=n > 0)
    var = np.divide(np.nansum((r - media) ** 2, axis=0), n - 1, out=np.zeros(len(n)), where=n > 1)
    sd = np.sqrt(var)
    escala = np.abs(np.where(valido, y, 0.0)).max(axis=0)
    return np.where(sd > 1e-9 * np.maximum(escala, 1.0), sd, np.nan)


def _padroniza(y, x1, valido, beta):
    """Resíduos do treino padronizados pelo desvio padrão do dia (estação × dia; NaN fora)."""
    r = _residuo(y, x1, valido, beta)
    return r / _desvio(r, y, valido)


def regressao(y, x):
    """β (intercepto e covariáveis) por mínimos quadrados."""
    x1 = np.column_stack([np.ones(len(y)), x])
    return np.linalg.pinv(x1.T @ x1) @ (x1.T @ y)


def _pesos(pontos_viz, ponto, variograma, raio):
    """Pesos da krigagem ordinária (somam 1)."""
    modelo, c0, c, a = variograma
    k = len(pontos_viz)
    todos = list(pontos_viz) + [ponto]
    d = np.array([[LIM._haversine(u, v, raio) for v in todos] for u in todos])
    g = np.where(d > 0, c0 + c * _forma(d, a, modelo), 0.0)
    m = np.ones((k + 1, k + 1))
    m[:k, :k] = g[:k, :k]
    m[k, k] = 0.0
    b = np.append(g[:k, k], 1.0)
    return np.linalg.lstsq(m, b, rcond=None)[0][:k]


def preve(vizinhas, ponto, x_ponto, beta, variograma, regras):
    """Um ponto, um dia: vizinhas [(posição, valor, [covariáveis])], beta da regressão do dia."""
    w = _pesos([v[0] for v in vizinhas], ponto, variograma, regras['raio_da_terra_km'])
    y = np.array([v[1] for v in vizinhas])
    x = np.array([[1.0] + list(v[2]) for v in vizinhas])
    x0 = np.array([1.0] + list(x_ponto))
    return float(w @ y + (x0 - w @ x) @ beta)


def variograma_empirico(valores, posições, altitudes, covariaveis, covs, dias, variavel, regras):
    """{mês: (centros, semivariância, pares)} das estações dadas: regressão das covariáveis `covs` em cada dia e resíduos
    padronizados. valores {estação: arranjo na ordem de `dias`, NaN = sem}; covariaveis {nome: {estação: arranjo}}."""
    ests = sorted(valores, key=lambda c: str(c).encode('utf-8'))
    y = np.array([valores[st] for st in ests], float)
    x = _monta(ests, altitudes, covariaveis, covs, len(dias))
    valido = ~np.isnan(y) & ~np.isnan(x).any(axis=2)
    x1 = np.where(valido[..., None], x, 0.0)
    beta = _resolve(np.einsum('jdp,jdq->dpq', x1, x1), np.einsum('jdp,jd->dp', x1, np.where(valido, y, 0.0)),
                    valido.sum(axis=0), x.shape[2])
    z = _padroniza(np.where(valido, y, 0.0), x1, valido, beta)
    return _empirico(z, [posições[st] for st in ests], _meses(dias), variavel, regras)


def _monta(ests, altitudes, covariaveis, covs, nd):
    """(estação, dia, p): intercepto e covariáveis; NaN onde falta."""
    x = np.empty((len(ests), nd, len(covs) + 1))
    x[:, :, 0] = 1.0
    for k, c in enumerate(covs):
        for j, st in enumerate(ests):
            if c == 'altitude':
                z = altitudes.get(st)
                x[j, :, k + 1] = np.nan if z is None else float(z)
            else:
                a = covariaveis.get(c, {}).get(st)
                x[j, :, k + 1] = np.nan if a is None else a
    return x


# ------------------------------------------------------------------------------------------------ validação cruzada
class _Rede:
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
        self.xyz = _xyz(self.ponto)
        minhas = {}
        for (_r, st, var), s in series.items():
            if var == variavel and st in grupo:
                if st in minhas:
                    raise ValueError(f'a estação {st} tem {var} em duas redes')
                minhas[st] = s
        self.d0 = min((int(s.dia[0]) for s in minhas.values()), default=0)
        nd = max((int(s.dia[-1]) for s in minhas.values()), default=-1) - self.d0 + 1
        self.dias = np.arange(self.d0, self.d0 + nd)
        self.mes = _meses(self.dias) if nd else np.zeros(0, int)

        # cada estação ocupa um trecho seguido, do primeiro ao último dia dela; o lugar 0 é o "sem valor"
        n = len(self.ests)
        self.ini, self.fim = np.zeros(n, np.int64), np.zeros(n, np.int64)
        for st, s in minhas.items():
            if len(s.dia):
                self.ini[pos[st]], self.fim[pos[st]] = int(s.dia[0]) - self.d0, int(s.dia[-1]) - self.d0 + 1
        self.base = 1 + np.concatenate([[0], np.cumsum(self.fim - self.ini)[:-1]]).astype(np.int64) - self.ini if n else self.ini
        total = 1 + int((self.fim - self.ini).sum())

        def junta(series_):
            v = np.full(total, np.nan)
            for st, s in series_.items():
                i = pos.get(st)
                if i is not None:
                    dia = s.dia.astype(np.int64) - self.d0
                    dentro = (dia >= self.ini[i]) & (dia < self.fim[i])
                    v[self.base[i] + dia[dentro]] = s.valor[dentro]
            return v
        self._y = junta(minhas)
        self._cov = {c: junta((covariaveis or {}).get(c, {}))
                     for c in sorted({c for cand in candidatos for c in cand['covariáveis'] if c != 'altitude'})}
        z = [cad[st].get('altitude') for st in self.ests]
        self.alt = np.array([np.nan if a is None else float(a) for a in z], float)
        self._valido = {}
        for covs in {tuple(cand['covariáveis']) for cand in candidatos}:
            v = ~np.isnan(self._y)
            for c in covs:
                if c == 'altitude':
                    for i in np.flatnonzero(np.isnan(self.alt)).tolist():
                        v[self.base[i] + self.ini[i]:self.base[i] + self.fim[i]] = False
                else:
                    v &= ~np.isnan(self._cov[c])
            self._valido[covs] = v
        self._reg, self._vg, self._fit = {}, {}, {}

    # ---- os valores: js × ds (lista de estações e lista de dias)
    def _onde(self, js, ds):
        js, ds = np.asarray(js, np.int64)[:, None], np.asarray(ds, np.int64)[None, :]
        return np.where((ds >= self.ini[js]) & (ds < self.fim[js]), self.base[js] + ds, 0)

    def y(self, js, ds):
        return self._y[self._onde(js, ds)]

    def valido(self, covs, js, ds):
        return self._valido[covs][self._onde(js, ds)]

    def x(self, covs, js, ds):
        """(estação, dia, p): intercepto e covariáveis; NaN onde falta (e fora do trecho da estação)."""
        onde = self._onde(js, ds)
        out = np.empty(onde.shape + (len(covs) + 1,))
        out[..., 0] = 1.0
        for k, c in enumerate(covs):
            out[..., k + 1] = self.alt[np.asarray(js, np.int64)][:, None] if c == 'altitude' else self._cov[c][onde]
        return out

    def _bloco(self, covs, js, ds):
        """(y, x1, válido) com zero onde não vale."""
        v = self.valido(covs, js, ds)
        return np.where(v, self.y(js, ds), 0.0), np.where(v[..., None], self.x(covs, js, ds), 0.0), v

    def _pedacos(self):
        """Os dias em pedaços; nunca um dia sozinho, porque o numpy soma um vetor em outra ordem."""
        nd = len(self.dias)
        k = max(1, min(math.ceil(nd / max(DIAS_POR_BLOCO, 2)), nd // 2))
        cortes = [round(a * nd / k) for a in range(k + 1)]
        return [np.arange(a, b) for a, b in zip(cortes, cortes[1:])] if nd else []

    def _treino(self, fora):
        return np.flatnonzero(~np.isin(self.grupo, list(fora)))

    def regressoes(self, fora, covs):
        """(XtX, Xty, contagem, β) por dia do treino sem os grupos `fora`."""
        k = (fora, covs)
        if k not in self._reg:
            js, nd, p = self._treino(fora), len(self.dias), len(covs) + 1
            xtx, xty, conta = np.zeros((nd, p, p)), np.zeros((nd, p)), np.zeros(nd, int)
            for ds in self._pedacos():
                y, x1, v = self._bloco(covs, js, ds)
                xtx[ds], xty[ds] = np.einsum('jdp,jdq->dpq', x1, x1), np.einsum('jdp,jd->dp', x1, y)
                conta[ds] = v.sum(axis=0)
            self._reg[k] = (xtx, xty, conta, _resolve(xtx, xty, conta, p))
        return self._reg[k]

    def _empirico(self, fora, covs):
        """O variograma empírico de cada mês, com o treino sem os grupos `fora`."""
        js, beta = self._treino(fora), self.regressoes(fora, covs)[3]
        # [27/12/2026] o grupo das dobras tem as estações de todas as variáveis; as que não têm esta nunca formam par
        js = js[self.fim[js] > self.ini[js]]
        if not len(js):
            return {}
        sd = np.full(len(self.dias), np.nan)
        for ds in self._pedacos():
            y, x1, v = self._bloco(covs, js, ds)
            sd[ds] = _desvio(_residuo(y, x1, v, beta[ds]), y, v)

        def colunas(ds):
            y, x1, v = self._bloco(covs, js, ds)
            return _residuo(y, x1, v, beta[ds]) / sd[ds]
        return _empirico(colunas, [self.ponto[i] for i in js.tolist()], self.mes, self.variavel, self.regras)

    def variograma(self, fora, covs, modelo, mes):
        k = (fora, covs)
        if k not in self._vg:
            self._vg[k] = self._empirico(fora, covs)
        chave = (fora, covs, modelo, mes)
        if chave not in self._fit:
            if mes not in self._vg[k]:
                raise ValueError(f'sem par para o variograma do mês {mes} da {self.variavel} nesta dobra')
            h, g, n = self._vg[k][mes]
            self._fit[chave] = (modelo,) + ajusta(h, g, n, modelo, h[0], h[-1])
        return self._fit[chave]

    def sem(self, tira, xtx, xty, conta, covs):
        """GD-1: o β de cada dia sem as estações `tira`."""
        y, x1, v = self._bloco(covs, tira, np.arange(len(self.dias)))
        xtx = xtx - np.einsum('jdp,jdq->dpq', x1, x1)
        xty = xty - np.einsum('jdp,jd->dp', x1, y)
        return _resolve(xtx, xty, conta - v.sum(axis=0), x1.shape[2])

    def prepara(self, quais, processos=1):
        """Regressões e variogramas empíricos de cada (grupos de fora, covariáveis), antes de dividir as estações entre os
        processos: cada um é feito uma vez só. O que faltar é feito na hora, com o mesmo resultado."""
        global _PREPARA
        ks = [k for k in dict.fromkeys(quais) if k not in self._vg]
        _PREPARA = self
        try:
            for k, (reg, vg) in zip(ks, CV._roda(_uma_dobra, ks, processos)):
                self._reg[k], self._vg[k] = reg, vg
        finally:
            _PREPARA = None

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
                    beta = self.sem(tira, xtx, xty, conta, covs)
                dias = np.flatnonzero(self.valido(covs, [i], np.arange(len(self.dias)))[0] & ~np.isnan(beta).any(axis=1))
                idx = np.full((kmax, len(dias)), -1)
                cnt = np.zeros(len(dias), int)
                falta = np.arange(len(dias))
                for j in ordem:
                    if not len(falta):
                        break
                    tem = falta[self.valido(covs, [j], dias[falta])[0]]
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
        mes = self.mes[dias]
        xi, yi = self.x(covs, [i], dias)[0], self.y([i], dias)[0]
        chave = np.vstack([idx, mes[None, :]])
        u, inv = np.unique(chave, axis=1, return_inverse=True)
        inv = np.asarray(inv).reshape(-1)
        raio = self.regras['raio_da_terra_km']
        pred = np.empty(len(dias))
        for g in range(u.shape[1]):
            quem = [j for j in u[:-1, g].tolist() if j >= 0]
            vg = self.variograma(fora_vg, covs, cand['modelo'], int(u[-1, g]))
            w = _pesos([self.ponto[j] for j in quem], self.ponto[i], vg, raio)
            quais = np.flatnonzero(inv == g)
            ds = dias[quais]
            yv = w @ self.y(quem, ds)
            xv = np.einsum('j,jdp->dp', w, self.x(covs, quem, ds))
            pred[quais] = yv + np.einsum('dp,dp->d', xi[quais] - xv, beta[ds])
        if self.variavel in NAO_NEGATIVAS:
            pred = np.maximum(pred, 0.0)
        elif self.variavel == UMIDADE:
            pred = np.clip(pred, 0.0, 100.0)
        return (dias + self.d0).astype(np.int32), pred - yi


_REDE = None
_PREPARA = None


def _uma_dobra(k):
    vg = _PREPARA._empirico(*k)
    return _PREPARA._reg[k], vg


def _de_dentro(i):
    """RMSE da estação i, por candidato, na escolha de dentro de cada dobra de fora que não é a dela, e na da grade (None)."""
    r = _REDE
    h = int(r.grupo[i])
    out = {}
    for g in [None] + [g for g in sorted(set(r.grupo.tolist())) if g != h]:
        fora = [h] if g is None else [h, g]
        out[g] = [CV._rmse(e) for _d, e in r.erros(i, fora, fora, r.cands)]
    return out


def _de_fora(tarefa):
    i, fora_treino, fora_vg, k = tarefa
    ((dias, e),) = _REDE.erros(i, fora_treino, fora_vg, [_REDE.cands[k]])
    ha = ~np.isnan(e)
    return dias[ha], e[ha]


def validacao_cruzada(series, cadastro, dobras, variavel, nome, candidatos, regras, covariaveis=None, modo='blocos',
                      processos=1, alvos=None, so_dentro=False, escolha=None):
    """Como a cv_volume_d39.validacao_cruzada ({'erros': Erros, 'escolhas', 'candidato_da_grade'}), para a krigagem; `alvos` como lá.
    [23/12/2026] A escolha dos candidatos não usa o modo, e pode ser feita uma vez só: com so_dentro=True, sai só ela ({'escolhas',
    'candidato_da_grade'}); com escolha=ela, a validação de dentro não é refeita. so_dentro com `alvos` (pedacos_d39): só os RMSE
    de dentro dessas estações, {'dentro': {estação: {dobra de fora ou None: [RMSE por candidato]}}}."""
    global _REDE
    if not candidatos:
        raise ValueError('nenhum candidato')
    if modo not in ('blocos', 'uma estação'):
        raise ValueError(f'modo desconhecido: {modo!r}')
    grupo = dobras['grupo']
    cad = {c['estação']: c for c in cadastro if c['estação'] in grupo}
    faltam = sorted(set(grupo) - set(cad), key=CV._oc1)
    if faltam:
        raise ValueError(f'estações de dobras sem cadastro: {faltam}')
    _REDE = _Rede(series, cad, dobras, variavel, candidatos, covariaveis, regras)
    try:
        grupos = sorted(set(grupo.values()))
        e = {'escolhas': [], 'candidato_da_grade': 0}
        escolher = len(candidatos) > 1 and escolha is None
        if escolha is not None:
            e = CV.escolha_dada(escolha, len(candidatos), grupos)
        k_dobra = {**{g: 0 for g in grupos}, **{x['dobra']: x['candidato'] for x in e['escolhas']}}
        usados = grupos if alvos is None or (escolher and not so_dentro) else sorted({grupo[st] for st in alvos if st in grupo})
        covs_de = {g: list(_REDE._valido) if escolher else [candidatos[k_dobra[g]]['covariáveis']] for g in usados}
        if modo == 'uma estação' and not so_dentro:
            for covs in dict.fromkeys(c for g in usados for c in covs_de[g]):
                _REDE.regressoes(frozenset(), covs)
        pares = [(frozenset([h, g]), covs) for h in usados for g in grupos if g != h for covs in _REDE._valido] if escolher else []
        _REDE.prepara([(frozenset([g]), covs) for g in usados for covs in covs_de[g]] + pares, processos)
        if escolher:                                                                    # VA-1, RC-1 e RB-1
            quem = [i for i, st in enumerate(_REDE.ests) if not so_dentro or alvos is None or st in alvos]
            dentro = CV._roda(_de_dentro, quem, processos)
            if so_dentro and alvos is not None:
                return {'dentro': {_REDE.ests[i]: x for i, x in zip(quem, dentro)}}
            e = CV.escolhe(dentro, len(candidatos), grupos)
            k_dobra = {x['dobra']: x['candidato'] for x in e['escolhas']}
        if so_dentro:
            return e
        tarefas = [(i, [grupo[st]] if modo == 'blocos' else [], [grupo[st]], k_dobra[grupo[st]])
                   for i, st in enumerate(_REDE.ests) if alvos is None or st in alvos]
        res = CV._roda(_de_fora, tarefas, processos)
        ests = [_REDE.ests[t[0]] for t in tarefas]
    finally:
        _REDE = None
    erros = CV.Erros(variavel, nome, cad, {st: r for st, r in zip(ests, res) if len(r[0])})
    return {'erros': erros, **e}
