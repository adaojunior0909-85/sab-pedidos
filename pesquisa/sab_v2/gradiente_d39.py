"""Concorrente do D39 com ajuste pela altitude (LC-1 (ii) e GR-1), na validação cruzada e na grade.

[23/12/2026] Escolha GR-1 do responsável (23/12/2026, 04:33:25 UTC): "há um coeficiente por variável e por estrato da LC-1
(ii), o mesmo em todos os dias do estrato. Ele sai de uma regressão por mínimos quadrados, sem pesos, com todos os dias e todas
as estações do treino da dobra (VA-1): o valor do dia contra a altitude, a latitude e a longitude, cada um menos a média das
estações do estrato com dado naquele dia. Só o coeficiente da altitude é usado: o valor de cada vizinha é levado à altitude do
ponto com o coeficiente do estrato do ponto e depois interpolado com o método do autor na variável. O mesmo coeficiente serve à
normal da NG-1. Vale na temperatura máxima do ar, na temperatura mínima do ar, na umidade relativa do ar, na velocidade do vento
a 2 m e na radiação solar; na precipitação, não. Se a regressão do estrato não tiver solução, usa-se o coeficiente do Brasil.
Depois do ajuste, a umidade relativa do ar fica entre 0 e 100%, e a velocidade do vento a 2 m e a radiação solar não ficam
abaixo de zero." Código pela exceção de 23/12/2026 04:55:37 UTC ("o código das escolhas que colei hoje"). Escrito depois do
teste pesquisa/sab_v2/teste_gradiente_d39.py (rodado antes contra o módulo vazio).

Candidatos (LC-1 (ii), l.603): um coeficiente para o Brasil; por região; por região × estação do ano (DJF, MAM, JJA, SON).
A escolha entre os três é a de dentro da VA-1 (mediana dos RMSE, empate pela ordem da lista), pelo cv_volume_d39.

Leituras declaradas (⚠; "decidido pela recomendação" onde for escolha; para a revisão):
  ⚠ "o método do autor na variável" é o dele sem o gradiente fixo de 0,0060 °C/m (o coeficiente da regressão o substitui):
    IDW nas temperaturas, ADW nas outras [decidido pela recomendação];
  ⚠ o limite (umidade 0 a 100; vento e radiação solar não negativos) vale no valor final, e não em cada vizinha [decidido
    pela recomendação];
  ⚠ a estação do ano é a do mês do dia; a região do alvo é a da estação (ou a do pixel, que vem de quem chama);
  ⚠ GD-1: as estações do sítio do alvo saem também da regressão;
  ⚠ a regressão "sem solução" é a de coluna sem variação ou de colunas dependentes no estrato; o "coeficiente do Brasil" é o
    de um para o Brasil com os mesmos dias do treino, sem separar a estação do ano.
Só a biblioteca padrão, numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
from datetime import date

import numpy as np

import cv_volume_d39 as CV

P, TX, TN = 'precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar'
UR, VT, RS = 'umidade relativa do ar', 'velocidade do vento a 2 m', 'radiação solar'
VARIÁVEIS = (TX, TN, UR, VT, RS)
ESTRATOS = ('Brasil', 'região', 'região × estação do ano')
ESTAÇÕES = ('DJF', 'MAM', 'JJA', 'SON')
BRASIL = ('Brasil',)
EPOCA = date(1970, 1, 1).toordinal()


def candidatos(regras, variavel):
    if variavel not in VARIÁVEIS:
        raise ValueError(f'o ajuste pela altitude não vale na {variavel} (GR-1)')
    return [{'variável': variavel, 'estrato': e} for e in ESTRATOS]


def método_do_autor(regras, variavel):
    return regras['interpolação']['método_da_referência'][variavel].replace(' com altitude', '')


def _estação_do_ano(dias):
    """Índice em ESTAÇÕES de cada dia (ordinal)."""
    mes = (np.asarray(dias, np.int64) - EPOCA).astype('datetime64[D]').astype('datetime64[M]').astype(int) % 12 + 1
    return (mes % 12) // 3


def chave_do_estrato(estrato, regiao, data):
    if estrato == 'Brasil':
        return BRASIL
    if estrato == 'região':
        return (regiao,)
    return (regiao, ESTAÇÕES[(data.month % 12) // 3])


def limita(variavel, v):
    if variavel == UR:
        return np.clip(v, 0.0, 100.0)
    if variavel in (VT, RS):
        return np.where(v < 0, 0.0, v)
    return v


def _termos(n, sx, sy, sxx, sxy):
    """(A, b) de cada dia, já com as médias do dia tiradas (zero no dia sem estação)."""
    d = np.where(n > 0, n, 1.0)
    return sxx - sx[..., :, None] * sx[..., None, :] / d[..., None, None], sxy - sx * (sy / d)[..., None]


def _resolve(a, b, bruto):
    """Coeficiente da altitude, ou None se a regressão não tem solução."""
    diag = np.diag(a)
    if (diag <= 1e-12 * np.maximum(bruto, 1e-300)).any():
        return None
    escala = np.sqrt(diag)
    if np.linalg.eigvalsh(a / np.outer(escala, escala)).min() < 1e-10:
        return None
    return float(np.linalg.solve(a, b)[0])


class _Regressao:
    """As somas por (região, dia) das estações do treino, e os coeficientes de cada estrato."""

    def __init__(self, y, tem, x, região, dias, grupo):
        self.y, self.tem, self.x = np.where(tem, y, 0.0), tem, x
        self.regiões = sorted(set(região), key=lambda r: str(r))
        self.reg = np.array([self.regiões.index(r) for r in região])
        self.estacao = _estação_do_ano(dias)
        self.grupo = grupo
        self._cache = {}

    def _somas(self, quais):
        """(n, sx, sy, sxx, sxy) por (região, dia) das estações `quais` (índices)."""
        R, D = len(self.regiões), self.tem.shape[1]
        n, sx, sy = np.zeros((R, D)), np.zeros((R, D, 3)), np.zeros((R, D))
        sxx, sxy = np.zeros((R, D, 3, 3)), np.zeros((R, D, 3))
        for j in quais:
            r, t = self.reg[j], np.flatnonzero(self.tem[j])
            x, v = self.x[j], self.y[j, t]
            n[r, t] += 1
            sx[r, t] += x
            sy[r, t] += v
            sxx[r, t] += np.outer(x, x)
            sxy[r, t] += x * v[:, None]
        return n, sx, sy, sxx, sxy

    def _treino(self, fora):
        if fora not in self._cache:
            quais = np.flatnonzero(~np.isin(self.grupo, list(fora)))
            somas = self._somas(quais)
            a, b = _termos(*somas)
            an, bn = _termos(*(s.sum(axis=0) for s in somas))                       # o Brasil junta as regiões no dia
            self._cache[fora] = (somas, a, b, an, bn, set(quais.tolist()))
        return self._cache[fora]

    def coeficientes(self, fora, tira, estrato):
        """{chave do estrato: β} do treino sem os grupos `fora` e sem as estações `tira`; sem solução, o do Brasil."""
        somas, a, b, an, bn, treino = self._treino(frozenset(fora))
        tira = [j for j in tira if j in treino]
        if tira:                                                                    # só os dias que mudam são refeitos
            menos = self._somas(tira)
            dias = np.flatnonzero(menos[0].any(axis=0))
            novas = [s[:, dias] - m[:, dias] for s, m in zip(somas, menos)]
            a, b, an, bn = a.copy(), b.copy(), an.copy(), bn.copy()
            a[:, dias], b[:, dias] = _termos(*novas)
            an[dias], bn[dias] = _termos(*(s.sum(axis=0) for s in novas))
        sxx = somas[3]
        bruto_br = np.diagonal(sxx.sum(axis=(0, 1)))
        brasil = _resolve(an.sum(axis=0), bn.sum(axis=0), bruto_br)

        def pega(x, y, bruto, nome):
            c = _resolve(x, y, bruto)
            if c is None:
                c = brasil
            if c is None:
                raise ValueError(f'a regressão da altitude não tem solução nem para o Brasil ({nome})')
            return c
        if estrato == 'Brasil':
            return {BRASIL: pega(an.sum(axis=0), bn.sum(axis=0), bruto_br, 'Brasil')}
        out = {}
        for r, nome in enumerate(self.regiões):
            bruto = np.diagonal(sxx[r].sum(axis=0))
            if estrato == 'região':
                out[(nome,)] = pega(a[r].sum(axis=0), b[r].sum(axis=0), bruto, nome)
                continue
            for e, estacao in enumerate(ESTAÇÕES):
                m = self.estacao == e
                out[(nome, estacao)] = pega(a[r][m].sum(axis=0), b[r][m].sum(axis=0), bruto, f'{nome}, {estacao}')
        return out


def _covariaveis(ests, cad):
    for st in ests:
        if cad[st].get('altitude') is None:
            raise ValueError(f'estação sem altitude: {st}')
        if cad[st].get('região') is None:
            raise ValueError(f'estação sem região: {st}')
    x = np.array([[float(cad[st]['altitude']), float(cad[st]['latitude']), float(cad[st]['longitude'])] for st in ests])
    return x, [cad[st]['região'] for st in ests]


class _Ajuste:
    """O gancho do cv_volume_d39: leva o valor de cada vizinha à altitude do alvo com o coeficiente do estrato do alvo."""

    def __init__(self, rede, variavel):
        self.rede, self.variavel = rede, variavel
        x, região = _covariaveis(rede.ests, rede.cad)
        self.alt, self.região = x[:, 0], região
        self.dias = np.arange(rede.d0, rede.d0 + rede.v.shape[1])
        self.reg = _Regressao(rede.v, rede.tem, x, região, self.dias, rede.grupo)
        self.estacao = self.reg.estacao
        self._beta, self._de = {}, None                         # só a estação da vez fica guardada

    def _por_dia(self, i, fora, estrato):
        if self._de != i:
            self._beta, self._de = {}, i
        k = (i, tuple(fora), estrato)
        if k not in self._beta:
            co = self.reg.coeficientes(fora, self.rede.sitio[i].tolist(), estrato)
            r = self.região[i]
            if estrato == 'região × estação do ano':
                por_estacao = np.array([co[(r, e)] for e in ESTAÇÕES])
                self._beta[k] = por_estacao[self.estacao]
            else:
                c = co[BRASIL] if estrato == 'Brasil' else co[(r,)]
                self._beta[k] = np.full(len(self.dias), c)
        return self._beta[k]

    def __call__(self, i, quem, dias, fora, cand):
        """(vizinhas × dias) a somar ao valor de cada vizinha."""
        beta = self._por_dia(i, fora, cand['estrato'])[dias]
        return (self.alt[i] - self.alt[quem])[:, None] * beta[None, :]

    def limita(self, v):
        return limita(self.variavel, v)


def validacao_cruzada(series, cadastro, dobras, variavel, nome, candidatos, regras, modo='blocos', processos=1, alvos=None):
    """A saída do cv_volume_d39.validacao_cruzada, com o ajuste pela altitude."""
    if variavel not in VARIÁVEIS:
        raise ValueError(f'o ajuste pela altitude não vale na {variavel} (GR-1)')
    def ajuste(rede):
        a = _Ajuste(rede, variavel)
        if processos > 1:                    # [27/12/2026] as somas de cada treino, uma vez só na memória, e não uma em cada processo
            hs = sorted(set(dobras['grupo'].values()))
            for fora in ([[]] if modo == 'uma estação' else []) + [[h] for h in hs] + \
                    ([[h, g] for h in hs for g in hs if h < g] if len(candidatos) > 1 else []):
                a.reg._treino(frozenset(fora))
        return a
    return CV.validacao_cruzada(series, cadastro, dobras, variavel, nome, método_do_autor(regras, variavel), candidatos, regras,
                                modo, processos, ajuste=ajuste, alvos=alvos)


def coeficientes_da_grade(series, cadastro, variavel, candidato, regras):
    """{chave do estrato: β} com todas as estações da grade (o que vai para a grade, VA-1)."""
    cad = {c['estação']: c for c in cadastro}
    minhas = {}
    for (_r, st, var), s in series.items():
        if var == variavel:
            if st in minhas:
                raise ValueError(f'a estação {st} tem {var} em duas redes')
            minhas[st] = s
    ests = sorted(minhas, key=CV._oc1)
    x, região = _covariaveis(ests, cad)
    d0 = min(int(s.dia[0]) for s in minhas.values() if len(s.dia))
    nd = max(int(s.dia[-1]) for s in minhas.values() if len(s.dia)) - d0 + 1
    y, tem = np.zeros((len(ests), nd)), np.zeros((len(ests), nd), bool)
    for j, st in enumerate(ests):
        s = minhas[st]
        ha = ~np.isnan(s.valor)
        y[j, s.dia[ha] - d0], tem[j, s.dia[ha] - d0] = s.valor[ha], True
    reg = _Regressao(y, tem, x, região, np.arange(d0, d0 + nd), np.zeros(len(ests)))
    return reg.coeficientes((), [], candidato['estrato'])
