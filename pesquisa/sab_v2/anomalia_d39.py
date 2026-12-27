"""Concorrente do D39 "interpolação da anomalia sobre a normal" (D39 l.114): as contas e a validação cruzada.

[23/12/2026] Autorização do responsável de 23/12/2026 (ES-1, KN-1, AL-1 e LF-1, nota datada no fim do protocolo). Escrito depois
do teste pesquisa/sab_v2/teste_anomalia_d39.py (rodado antes contra o módulo vazio). A grade está no grade_d39.

Regras: normal mensal por estação de 1991–2020 (NA-1, MD-1, FA-1: normais_d39); a normal do ponto sai do mesmo interpolador da
anomalia (NG-1, l.613), com o gradiente de altitude da GR-1 nas variáveis do ar; anomalia somada nas variáveis do ar e razão
sobre a normal da quantidade na precipitação, só onde há ocorrência (FA-1, PO-1); os dois candidatos da LC-1 (iii), o método do
autor e a krigagem. ES-1: estrato do gradiente, combinação da krigagem e limiar são os que os outros concorrentes escolheram por
dentro na mesma dobra. KN-1: na krigagem, a normal é levada à altitude do ponto e interpolada por krigagem ordinária, sem
covariável, com variograma próprio. AL-1: estação sem normal não é vizinha, mas é prevista; a normal dela nunca é usada. LF-1:
os limites valem no valor final e são contados.

VN-1 e OA-1 (23/12/2026, nota datada no fim do protocolo): o variograma da normal é um só por variável, mês do calendário e
dobra, com as normais das estações do treino da dobra niveladas pelo coeficiente único do Brasil da GR-1 naquela dobra, sem
refazer por estação prevista; as normais das vizinhas vão à altitude do ponto com o coeficiente do estrato do ponto. A
ocorrência é a da PO-1, com todas as vizinhas com valor no dia, tenham normal ou não (a AL-1 vale na normal e na anomalia).

Leituras declaradas (⚠, sem artigo conferido; para a revisão):
  ⚠ o método do autor nas temperaturas, aqui, é o IDW sem o gradiente fixo de 0,0060 °C/m (a altitude entra só na normal);
    o valor do dia não recebe outro ajuste de altitude;
  ⚠ o coeficiente da GR-1 do mês é o do estrato do mês da normal, ajustado com os dias do treino da dobra;
  ⚠ anomalia e razão: as 5 mais próximas entre as que têm normal e valor no dia; ocorrência: entre todas com valor no dia;
  ⚠ [24/12/2026] S-1 (nota datada no fim do protocolo): onde falta a normal ou a anomalia (na precipitação, no dia com ocorrência, a
    normal ou a razão), entra o valor da referência no ponto, com o mesmo treino, contado ('da_referência'); sem ocorrência: 0 mm.
    Nas temperaturas a referência tem o gradiente fixo dela. Só fica sem previsão o dia em que a referência também não prevê;
  ⚠ na krigagem, a covariável ERA5-Land é o valor bruto do dia, também sobre a anomalia e a razão;
  ⚠ a ocorrência usa os pesos do método do autor também no candidato da krigagem (PO-1);
  ⚠ no variograma da normal, o "dia" da VG-1 é o conjunto das normais do mês nas estações do treino;
  ⚠ a estação do mesmo sítio (GD-1) que cai em outra dobra não é vizinha nem entra nas regressões da estação prevista, mas
    entra nos variogramas, como na krigagem (krigagem_d39).
Só a biblioteca padrão, numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import copy
import math
from datetime import date

import numpy as np

import cv_volume_d39 as CV
import gradiente_d39 as GD
import krigagem_d39 as KR
import limites_d39 as LIM
import normais_d39 as NA

P = 'precipitação'
NOME = 'anomalia'
INTERPOLADORES = ('autor', 'krigagem')                    # LC-1 (iii), na ordem da lista (a que desempata, RB-1)
CHUVOSO_ACIMA_MM = 0.5                                    # D39 l.119
FOLGA = 1e-12                                             # a mesma do duas_etapas_d39


def candidatos(regras, variavel):
    GD.método_do_autor(regras, variavel)
    return [{'variável': variavel, 'interpolador': x} for x in INTERPOLADORES]


def parametros(dobras, variavel, krigagem, gradiente=None, etapas=None):
    """ES-1: {dobra: {...}, None (grade): {...}} a partir de (candidatos, saída da validação cruzada) dos outros concorrentes."""
    usa = {'krigagem': krigagem, 'gradiente': None if variavel == P else gradiente, 'duas etapas': etapas if variavel == P else None}
    precisa = ('krigagem', 'duas etapas') if variavel == P else ('krigagem', 'gradiente')
    for nome in precisa:
        if usa[nome] is None:
            raise ValueError(f'{variavel}: a anomalia precisa das escolhas do concorrente {nome} (ES-1)')
    out = {}
    for g in [None] + sorted(set(dobras['grupo'].values())):
        um = {}
        for nome in precisa:
            cands, saida = usa[nome]
            if g is None:
                k = saida['candidato_da_grade']
            elif len(cands) == 1:
                k = 0
            else:
                k = next(x['candidato'] for x in saida['escolhas'] if x['dobra'] == g)
            if nome == 'krigagem':
                um['krigagem'] = cands[k]
            elif nome == 'gradiente':
                um['estrato'] = cands[k]['estrato']
            else:
                um['limiar'] = cands[k]['limiar']
        out[g] = um
    return out


def limita(variavel, v):
    """LF-1: (valores dentro dos limites físicos, quantos mudaram)."""
    if variavel == KR.UMIDADE:
        out = np.clip(v, 0.0, 100.0)
    elif variavel in KR.NAO_NEGATIVAS:
        out = np.where(v < 0, 0.0, v)
    else:
        return v, 0
    return out, int((out != v).sum() - np.isnan(v).sum())


def normais_das_estacoes(ests, minhas, variavel, regras):
    """(estação × 12 meses) das normais (NA-1, MD-1, FA-1); NaN onde a estação fica fora."""
    out = np.full((len(ests), 12), np.nan)
    for i, st in enumerate(ests):
        s = minhas.get(st)
        if s is None:
            continue
        linhas = [{'estação': st, 'variável': variavel, 'data': date.fromordinal(d), 'valor': v}
                  for d, v in zip(s.dia.tolist(), s.valor.tolist())]
        for r in NA.normais(linhas, variavel, regras)['normais']:
            out[i, r['mês'] - 1] = r['normal']
    return out


def anomalia_das_series(variavel, s, normal12):
    """A série com a anomalia (ar) ou a razão dos dias chuvosos (precipitação); NaN sem normal."""
    n = normal12[KR._meses(s.dia) - 1] if len(s.dia) else np.zeros(0)
    if variavel == P:
        with np.errstate(invalid='ignore', divide='ignore'):
            v = np.where((s.valor > CHUVOSO_ACIMA_MM) & (n > 0), s.valor / n, np.nan)
    else:
        v = s.valor - n
    return s._replace(valor=v)


def variograma_da_normal(pontos, valores, variavel, modelo, regras):
    """(modelo, pepita, patamar, alcance) das normais de um mês (KN-1, pela conta da VG-1)."""
    v = np.asarray(valores, float)
    sd = v.std(ddof=1) if len(v) > 1 else 0.0
    if not sd > 1e-9 * max(float(np.abs(v).max(initial=0.0)), 1.0):
        raise ValueError(f'{variavel}: normais sem variação para o variograma')
    emp = KR._empirico(((v - v.mean()) / sd)[:, None], list(pontos), np.array([1]), variavel, regras)
    if 1 not in emp:
        raise ValueError(f'{variavel}: sem par para o variograma da normal')
    h, g, n = emp[1]
    return (modelo,) + KR.ajusta(h, g, n, modelo, h[0], h[-1])


class _Nivela:
    """O gancho do CV._Rede para a normal (NG-1 e GR-1): leva a normal da vizinha à altitude do ponto, mês a mês."""

    def __init__(self, alt, beta12):
        self.alt, self.beta = alt, beta12

    def __call__(self, i, quem, dias, fora, cand):
        return (self.alt[i] - self.alt[quem])[:, None] * self.beta[dias][None, :]

    def limita(self, v):
        return v


class _Rede:
    def __init__(self, series, cad, dobras, variavel, regras, params, covariaveis):
        grupo = dict(dobras['grupo'])
        self.variavel, self.regras, self.params = variavel, regras, params
        self.ests = sorted(grupo, key=CV._oc1)
        self.grupo = np.array([grupo[st] for st in self.ests])
        sitio = {}
        for s in dobras.get('sítios', []):                                                     # GD-1
            for x in s:
                sitio[x] = set(s)
        minhas = {}
        for (_r, st, var), s in series.items():
            if var == variavel and st in grupo:
                if st in minhas:
                    raise ValueError(f'a estação {st} tem {var} em duas redes')
                minhas[st] = s
        self.minhas = minhas
        self.normal = normais_das_estacoes(self.ests, minhas, variavel, regras)
        pos = {st: i for i, st in enumerate(self.ests)}
        desvio = {st: anomalia_das_series(variavel, s, self.normal[pos[st]]) for st, s in minhas.items()}
        metodo = GD.método_do_autor(regras, variavel)

        def rede(series_):
            return CV._Rede(self.ests, cad, series_, grupo, sitio, metodo, None, regras)
        self.medida = rede(minhas)                                       # os valores e os dias de cada estação
        self.desvio = rede(desvio)                                       # anomalia ou razão, do método do autor
        self.d0 = self.medida.d0
        self.referencia = copy.copy(self.medida)                         # S-1: os mesmos valores, com o método da referência
        self.referencia.metodo = regras['interpolação']['método_da_referência'][variavel]
        self.referencia.com_altitude = self.referencia.metodo.endswith('com altitude')
        self.sitio, self.ponto, self.codigo = self.medida.sitio, self.medida.ponto, self.medida.codigo
        nd = self.medida.v.shape[1]
        self.mes = KR._meses(np.arange(self.d0, self.d0 + nd)) if nd else np.zeros(0, int)
        self.nrm = rede({})                                              # as normais: uma "coluna" por mês
        self.nrm.v = np.where(np.isnan(self.normal), 0.0, self.normal)
        self.nrm.tem = ~np.isnan(self.normal)
        if variavel == P:
            self.ocorre = copy.copy(self.medida)                         # [27/12/2026] os mesmos dias; 0 ou 1 cabe em 1 byte
            self.ocorre.v = (self.medida.tem & (self.medida.v > CHUVOSO_ACIMA_MM)).astype(np.int8)
            self.alt = self.reg = None
        else:
            x, regiao = GD._covariaveis(self.ests, cad)
            self.alt, self.regiao = x[:, 0], regiao
            self.dias = np.arange(self.d0, self.d0 + nd)
            self.reg = GD._Regressao(self.medida.v, self.medida.tem, x, regiao, self.dias, self.medida.grupo)
        self.kr, self.cov = None, covariaveis
        self.series_desvio = {('anomalia', st, variavel): s for st, s in desvio.items()}
        self.cad, self.dobras = cad, dobras
        self._beta, self._vgn, self._brasil = {}, {}, {}

    # ---- o coeficiente da altitude (GR-1) de cada mês, para o ponto i
    def beta(self, i, fora, estrato):
        if self.variavel == P:
            return np.zeros(12)
        k = (i, tuple(fora), estrato)
        if k not in self._beta:
            co = self.reg.coeficientes(fora, self.sitio[i].tolist(), estrato)
            r = self.regiao[i]
            self._beta[k] = np.array([co[GD.chave_do_estrato(estrato, r, date(2001, m, 1))] for m in range(1, 13)])
        return self._beta[k]

    def brasil(self, fora):
        """VN-1: o coeficiente do Brasil com o treino da dobra, sem tirar a estação prevista."""
        if self.variavel == P:
            return 0.0
        k = tuple(fora)
        if k not in self._brasil:
            self._brasil[k] = self.reg.coeficientes(fora, [], 'Brasil')[GD.BRASIL]
        return self._brasil[k]

    def _no_ponto(self, rede, i, tem_i, fora):
        """A estimativa da rede no ponto i, nas colunas tem_i (NaN sem vizinha). A i não é vizinha dela mesma."""
        out = np.full(len(tem_i), np.nan)
        linha, valor = rede.tem[i].copy(), rede.v[i].copy()
        rede.tem[i], rede.v[i] = tem_i, 0.0
        try:
            cols, (e,) = rede.erros(i, rede._corda2(i), list(fora), [{'variável': self.variavel}])
            out[cols] = e
        finally:
            rede.tem[i], rede.v[i] = linha, valor
        return out

    # ---- krigagem
    def _krig(self, cand):
        """Uma rede só, com as covariáveis de todos os candidatos da krigagem (memória, item (4) da fila de 23/12/2026)."""
        covs = tuple(cand['covariáveis'])
        if self.kr is None or covs not in self.kr._valido:
            cands = [p['krigagem'] for p in self.params.values() if p.get('krigagem') is not None] + [cand]
            self.kr = KR._Rede(self.series_desvio, self.cad, self.dobras, self.variavel, cands, self.cov, self.regras)
        return self.kr

    def adianta(self, foras):
        """[27/12/2026] As somas da regressão da altitude de cada treino, antes de dividir as estações entre os processos: ficam uma vez só na
        memória, em vez de uma em cada processo. O que faltar é feito na hora, com o mesmo resultado."""
        for fora in foras if self.reg is not None else ():
            self.reg._treino(frozenset(fora))

    def prepara(self, processos, usados=None):
        """A rede da krigagem, as regressões e os variogramas das dobras, antes de dividir as estações entre os processos."""
        grupos = sorted(set(self.grupo.tolist()))
        covs = {g: tuple(p['krigagem']['covariáveis']) for g, p in self.params.items()}
        usados = grupos if usados is None else usados                               # [23/12/2026] pedacos_d39: só as dobras do pedaço
        quais = [(frozenset([h]), covs[None]) for h in usados]
        quais += [(frozenset([h, g]), covs[g]) for h in usados for g in grupos if g != h]
        self.adianta(fora for fora, _covs in quais)
        self._krig(self.params[None]['krigagem']).prepara(quais, processos)

    def prepara_de_fora(self, grupos, modo, processos):
        """[23/12/2026] O mesmo para a validação de fora: em cada dobra, as covariáveis dela, que podem não ser as da grade. O que não for
        adiantado aqui, cada processo faz sozinho, com o mesmo resultado."""
        por_cov = {}
        for g in grupos:
            por_cov.setdefault(tuple(self.params[g]['krigagem']['covariáveis']), []).append(g)
        for covs, gs in por_cov.items():
            kr = self._krig(self.params[gs[0]]['krigagem'])
            if modo == 'uma estação':
                kr.regressoes(frozenset(), covs)
            kr.prepara([(frozenset([g]), covs) for g in gs], processos)

    def _fila(self, i, fora):
        pode = ~np.isin(self.grupo, list(fora))
        pode[self.sitio[i]] = False
        return sorted(np.flatnonzero(pode).tolist(),
                      key=lambda j: (LIM._haversine(self.ponto[i], self.ponto[j], self.regras['raio_da_terra_km']),
                                     self.codigo[j]))

    def normal_krigada(self, i, meses, fora_treino, fora_vg, cand, estrato):
        """KN-1 e VN-1: {mês: normal no ponto i}."""
        beta = self.beta(i, fora_treino, estrato) if self.variavel != P else np.zeros(12)
        alt = np.zeros(len(self.ests)) if self.variavel == P else self.alt
        fila = self._fila(i, fora_treino)
        out = {}
        for m in meses:
            nivel = self.normal[:, m - 1] - beta[m - 1] * alt
            viz = [j for j in fila if not math.isnan(nivel[j])][:cand['vizinhas']]
            if not viz:
                continue
            k = (tuple(fora_vg), m, cand['modelo'])
            if k not in self._vgn:                              # VN-1: um só, sem refazer por estação prevista
                do_vg = self.normal[:, m - 1] - self.brasil(fora_vg) * alt
                quem = [j for j in np.flatnonzero(~np.isin(self.grupo, list(fora_vg))).tolist() if not math.isnan(do_vg[j])]
                self._vgn[k] = variograma_da_normal([self.ponto[j] for j in quem], do_vg[quem], self.variavel,
                                                    cand['modelo'], self.regras)
            w = KR._pesos([self.ponto[j] for j in viz], self.ponto[i], self._vgn[k], self.regras['raio_da_terra_km'])
            out[m] = float(w @ nivel[viz]) + beta[m - 1] * alt[i]
        return out

    def desvio_krigado(self, i, cols, fora_treino, fora_vg, cand):
        """A anomalia (ou razão) krigada no ponto i nas colunas `cols` de self.medida (NaN sem previsão)."""
        r = self._krig(cand)
        covs = tuple(cand['covariáveis'])
        dias = cols + self.d0 - r.d0
        fora = frozenset(fora_treino)
        xtx, xty, conta, beta = r.regressoes(fora, covs)
        tira = [j for j in self.sitio[i].tolist() if self.grupo[j] not in fora]                   # GD-1
        if tira:
            beta = r.sem(tira, xtx, xty, conta, covs)
        xi = r.x(covs, [i], dias)[0]
        out = np.full(len(cols), np.nan)
        ok = np.flatnonzero(~np.isnan(xi).any(axis=1) & ~np.isnan(beta[dias]).any(axis=1))
        if not len(ok):
            return out
        d = dias[ok]
        idx = np.full((cand['vizinhas'], len(d)), -1)
        cnt = np.zeros(len(d), int)
        falta = np.arange(len(d))
        for j in self._fila(i, fora):
            if not len(falta):
                break
            tem = falta[r.valido(covs, [j], d[falta])[0]]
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
            yv = w @ r.y(quem, ds)
            xv = np.einsum('j,jdp->dp', w, r.x(covs, quem, ds))
            out[ok[quais]] = yv + np.einsum('dp,dp->d', xi[ok[quais]] - xv, beta[ds])
        return out

    # ---- a previsão de uma estação
    def erros(self, i, fora_treino, fora_vg, par, interpolador):
        """(dias, erros, contagens) da estação i, prevista sem os grupos `fora_treino` e sem o sítio dela."""
        cols = np.flatnonzero(self.medida.tem[i])
        conta = {'limitados': 0, 'sem_previsão': 0, 'da_referência': 0}
        if not len(cols):
            return np.zeros(0, np.int32), np.zeros(0), conta
        tem_i = self.medida.tem[i].copy()
        estrato = par.get('estrato')
        meses = sorted(set(self.mes[cols].tolist()))
        normal12 = np.full(12, np.nan)
        if interpolador == 'autor':
            self.nrm.ajuste = None if self.variavel == P else _Nivela(self.alt, self.beta(i, fora_treino, estrato))
            tem_m = np.zeros(12, bool)
            tem_m[np.array(meses) - 1] = True
            normal12 = self._no_ponto(self.nrm, i, tem_m, fora_treino)
            self.nrm.ajuste = None
            desvio = self._no_ponto(self.desvio, i, tem_i, fora_treino)[cols]
        elif interpolador == 'krigagem':
            cand = par['krigagem']
            for m, v in self.normal_krigada(i, meses, fora_treino, fora_vg, cand, estrato).items():
                normal12[m - 1] = v
            desvio = self.desvio_krigado(i, cols, fora_treino, fora_vg, cand)
        else:
            raise ValueError(f'interpolador desconhecido: {interpolador!r}')
        normal = normal12[self.mes[cols] - 1]
        if self.variavel == P:
            prob = self._no_ponto(self.ocorre, i, tem_i, fora_treino)[cols]
            pred = np.where(prob >= par['limiar'] - FOLGA, normal * desvio, 0.0)
            pred = np.where(np.isnan(prob), np.nan, pred)
        else:
            pred = normal + desvio
        falta = np.isnan(pred)                                           # S-1
        if falta.any():
            dias_f = np.zeros(len(tem_i), bool)
            dias_f[cols[falta]] = True
            pred[falta] = self._no_ponto(self.referencia, i, dias_f, fora_treino)[cols[falta]]
        ha = ~np.isnan(pred)
        conta['da_referência'] = int((falta & ha).sum())
        conta['sem_previsão'] = int((~ha).sum())
        pred, conta['limitados'] = limita(self.variavel, pred[ha])
        cols = cols[ha]
        return (cols + self.d0).astype(np.int32), pred - self.medida.v[i, cols], conta


_REDE = None
_K = None


def _de_dentro(i):
    """RMSE da estação i, por candidato, na escolha de dentro de cada dobra de fora que não é a dela, e na da grade (None)."""
    r = _REDE
    h = int(r.grupo[i])
    out = {}
    for g in [None] + [g for g in sorted(set(r.grupo.tolist())) if g != h]:
        fora = [h] if g is None else [h, g]
        out[g] = [CV._rmse(r.erros(i, fora, fora, r.params[g], c['interpolador'])[1]) for c in _K]
    return out


def _de_fora(tarefa):
    i, fora_treino, fora_vg, g, interpolador = tarefa
    return _REDE.erros(i, fora_treino, fora_vg, _REDE.params[g], interpolador)


def validacao_cruzada(series, cadastro, dobras, variavel, nome, candidatos, regras, params, covariaveis=None, modo='blocos',
                      processos=1, alvos=None, so_dentro=False, escolha=None):
    """{'erros': CV.Erros, 'escolhas', 'candidato_da_grade', 'contagens'} da interpolação da anomalia; `alvos` como no cv_volume_d39,
    so_dentro e escolha ([23/12/2026]) como no krigagem_d39."""
    global _REDE, _K
    if not candidatos:
        raise ValueError('nenhum candidato')
    if modo not in ('blocos', 'uma estação'):
        raise ValueError(f'modo desconhecido: {modo!r}')
    grupo = dobras['grupo']
    cad = {c['estação']: c for c in cadastro if c['estação'] in grupo}
    faltam = sorted(set(grupo) - set(cad), key=CV._oc1)
    if faltam:
        raise ValueError(f'estações de dobras sem cadastro: {faltam}')
    _REDE, _K = _Rede(series, cad, dobras, variavel, regras, params, covariaveis), candidatos
    try:
        grupos = sorted(set(grupo.values()))
        e = {'escolhas': [], 'candidato_da_grade': 0}
        if escolha is not None:
            e = CV.escolha_dada(escolha, len(candidatos), grupos)
        elif len(candidatos) > 1:                                                       # VA-1, RC-1 e RB-1
            quem = [i for i, st in enumerate(_REDE.ests) if not so_dentro or alvos is None or st in alvos]
            if any(c['interpolador'] == 'krigagem' for c in candidatos):
                _REDE.prepara(processos, sorted({grupo[_REDE.ests[i]] for i in quem}))
            dentro = CV._roda(_de_dentro, quem, processos)
            if so_dentro and alvos is not None:
                return {'dentro': {_REDE.ests[i]: x for i, x in zip(quem, dentro)}}
            e = CV.escolhe(dentro, len(candidatos), grupos)
        if so_dentro:
            return e
        k_dobra = {**{g: 0 for g in grupos}, **{x['dobra']: x['candidato'] for x in e['escolhas']}}
        com_kr = [g for g in (grupos if alvos is None else sorted({grupo[st] for st in alvos if st in grupo}))
                  if candidatos[k_dobra[g]]['interpolador'] == 'krigagem']
        _REDE.adianta([[g] for g in (grupos if alvos is None else sorted({grupo[st] for st in alvos if st in grupo}))]
                      + ([[]] if modo == 'uma estação' else []))
        _REDE.prepara_de_fora(com_kr, modo, processos)
        tarefas = [(i, [grupo[st]] if modo == 'blocos' else [], [grupo[st]], grupo[st],
                    candidatos[k_dobra[grupo[st]]]['interpolador']) for i, st in enumerate(_REDE.ests)
                   if alvos is None or st in alvos]
        res = CV._roda(_de_fora, tarefas, processos)
        ests = [_REDE.ests[t[0]] for t in tarefas]
    finally:
        _REDE = _K = None
    erros = CV.Erros(variavel, nome, cad, {st: (d, e) for st, (d, e, _c) in zip(ests, res) if len(d)})
    contagens = {k: sum(c[k] for _d, _e, c in res) for k in ('limitados', 'sem_previsão', 'da_referência')}
    return {'erros': erros, **e, 'contagens': contagens}
