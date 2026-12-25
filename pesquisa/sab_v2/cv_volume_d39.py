"""Versão de volume da validação cruzada do D39: a mesma saída do cv_d39.validacao_cruzada com o limites_d39.interpolar, com as
séries em arranjos e sem medir a distância a todas as estações em cada dia.

[22/12/2026] Item (25) do "pode" do responsável de 22/12/2026 10:13:33 UTC (R-1 (a)): "quatro versões de volume (duplicatas,
QC, validação cruzada e decisão), aceitas só com a mesma saída das funções de hoje". Escrita depois do teste
pesquisa/sab_v2/teste_cv_volume_d39.py (rodado antes contra a função vazia).

Nenhuma regra, número ou margem é novo: as regras são as do cv_d39.py (DB-3, VA-1, RC-1, RB-1, GD-1, escolha (E)) e do
limites_d39.interpolar (CH-1, EV-1, ZD-1, MN-1, IDW, ADW e altitude); o que muda é a ordem das contas:
  1. para cada estação prevista, a fila das outras em ordem de (distância, código) é feita uma vez, e só até onde for preciso;
  2. as vizinhas de todos os dias dela são escolhidas juntas, descendo a fila até cada dia ter as que o `regras` pede;
  3. os pesos são contados uma vez para cada conjunto de vizinhas, com as mesmas contas do interpolar, em Python;
  4. a média ponderada de todos os dias sai em arranjos, com a mesma soma (com correção de arredondamento) do sum() do Python;
  5. na escolha de dentro (VA-1), a previsão da estação é a mesma para todos os candidatos, menos os pesos.

Entrada: `series` do compacto_d39.compactar (só a `variavel` e as estações das dobras são lidas); o resto como no cv_d39. Saída:
{'erros': Erros, 'escolhas', 'candidato_da_grade'}; Erros guarda os erros por estação, e .linhas() devolve os mesmos dicionários,
na mesma ordem.

Leituras declaradas (⚠):
  ⚠ a mesma estação com a mesma variável em duas redes é ValueError (o encadeamento já dá um nome único a cada estação).
  ⚠ só os métodos do limites_d39.interpolar (IDW e ADW, com ou sem altitude); a krigagem e a anomalia ainda não têm código.
  ⚠ memória: 9 bytes por estação e dia do período inteiro, mais 12 por valor previsto.
  ⚠ o código da estação tem de ser texto, como a leitura_d39 entrega: com número inteiro, esta versão não prevê nada.
  ⚠ se todos os pesos do ADW de um dia forem zero, o interpolar dá ZeroDivisionError e esta versão não; com o decaimento do
    protocolo, isso só ocorreria a dezenas de milhares de km.
  ⚠ previsão sem número (altitude NaN na estação ou na vizinha) é descartada, como no cv_d39; altitude None dá TypeError, também
    como lá.
  ⚠ `processos` > 1 divide as estações entre processos (fork); a saída é a mesma.
Só a biblioteca padrão, numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import math
import multiprocessing
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from datetime import date

import numpy as np

import limites_d39 as LIM

SOMA_COMPENSADA = sys.version_info >= (3, 12)                  # o sum() de float do Python corrige o arredondamento desde o 3.12


def _oc1(c):
    return str(c).encode('utf-8')


def soma_como_python(parcelas):
    """sum() do Python, coluna por coluna, sobre a lista de arranjos `parcelas`."""
    s = parcelas[0].copy()
    c = np.zeros_like(s)
    for x in parcelas[1:]:
        t = s + x
        if SOMA_COMPENSADA:
            with np.errstate(invalid='ignore'):
                c += np.where(np.abs(s) >= np.abs(x), (s - t) + x, (x - t) + s)
        s = t
    return s + np.where(np.isfinite(c), c, 0.0)                # o sum() só soma a correção quando ela é um número finito


class Erros:
    """Os erros da validação, por estação, em ordem de (estação, data)."""

    def __init__(self, variavel, nome, cadastro, por_estacao):
        self.variavel, self.nome, self.cad = variavel, nome, cadastro
        self.por_estacao = {st: por_estacao[st] for st in sorted(por_estacao, key=_oc1)}           # st -> (dias, erros)

    def __len__(self):
        return sum(len(d) for d, _e in self.por_estacao.values())

    def linhas(self):
        for st, (dias, erros) in self.por_estacao.items():
            c = self.cad[st]
            for d, e in zip(dias.tolist(), erros.tolist()):
                yield {'variável': self.variavel, 'método': self.nome, 'estação': st, 'latitude': c['latitude'],
                       'longitude': c['longitude'], 'região': c.get('região'), 'data': date.fromordinal(d), 'erro': e}


class _Rede:
    """As estações das dobras, com os valores num quadro (estação × dia), e as previsões de uma estação."""

    def __init__(self, ests, cad, series, grupo, sitio, metodo, candidatos, regras):
        self.ests, self.cad = ests, cad
        self.metodo, self.candidatos, self.regras = metodo, candidatos, regras
        self.ri, self.raio = regras['interpolação'], regras['raio_da_terra_km']
        self.nv = self.ri['vizinhas']
        self.ajuste = None                                          # [23/12/2026] gancho do ajuste pela altitude (GR-1)
        self.com_altitude, self.adw = metodo.endswith('com altitude'), metodo.startswith('ADW')
        pos = {st: i for i, st in enumerate(ests)}
        self.grupo = np.array([grupo[st] for st in ests])
        self.sitio = [np.array(sorted(pos[x] for x in sitio.get(st, set()) | {st} if x in pos)) for st in ests]
        self.codigo = [_oc1(st) for st in ests]
        self.ponto = [(float(cad[st]['latitude']), float(cad[st]['longitude'])) for st in ests]
        casas = self.ri['casas_decimais_da_coordenada']
        self.redondo = np.array([(round(a, casas), round(b, casas)) for a, b in self.ponto]).reshape(-1, 2)
        la, lo = (np.radians(np.array([p[k] for p in self.ponto], float)) for k in (0, 1))
        self.xyz = np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)], axis=1)
        if series:
            d0 = min(int(s.dia[0]) for s in series.values())
            nd = max(int(s.dia[-1]) for s in series.values()) - d0 + 1
        else:
            d0 = nd = 0
        self.d0 = d0
        self.v = np.zeros((len(ests), nd))
        self.tem = np.zeros((len(ests), nd), bool)
        for st, s in series.items():
            ha = ~np.isnan(s.valor)
            self.v[pos[st], s.dia[ha] - d0] = s.valor[ha]
            self.tem[pos[st], s.dia[ha] - d0] = True

    # ---- a fila das vizinhas
    def _corda2(self, i):
        x = self.xyz - self.xyz[i]
        c2 = (x * x).sum(axis=1)
        return c2, np.argsort(c2, kind='stable')

    def _fila(self, i, corda, pode):
        """As estações de `pode` em ordem de (distância haversine, código), como o sorted() do interpolar, aos poucos. A corda só
        dá a ordem aproximada; um bloco só termina onde a corda seguinte é maior do que qualquer erro de conta."""
        c2, ordem = corda
        fila = ordem[pode[ordem]]
        cs = c2[fila]
        a, n = 0, len(fila)
        while a < n:
            b = min(a + 12, n)
            while b < n and cs[b] - cs[b - 1] <= 1e-9 * cs[b] + 1e-14 * math.sqrt(cs[b]) + 1e-28:
                b += 1
            yield from sorted((LIM._haversine(self.ponto[i], self.ponto[j], self.raio), self.codigo[j], j)
                              for j in fila[a:b].tolist())
            a = b

    def _pesos(self, i, viz, cand):
        """As contas de peso do interpolar para as vizinhas `viz` = [(distância, estação)], em ordem."""
        ri = self.ri
        if not self.adw:
            return [1.0 / d ** ri['potência_do_idw'] for d, _j in viz]
        var = cand['variável']
        dec, m = ri['decaimento_km'][var], ri['expoente_m'][var]
        w0 = [math.exp(-m * d / dec) for d, _j in viz]
        az = [LIM._azimute(self.ponto[i], self.ponto[j]) for _d, j in viz]
        w = []
        for k in range(len(viz)):
            num = sum(w0[l] * (1 - math.cos(az[k] - az[l])) for l in range(len(viz)) if l != k)
            den = sum(w0[l] for l in range(len(viz)) if l != k)
            w.append(w0[k] * (1 + (num / den if den > 0 else 0.0)))
        return w

    def erros(self, i, corda, fora, cands):
        """Erros (estimado − medido) da estação i, prevista pelas que não são do sítio dela nem dos grupos `fora`:
        (dias previstos, [um arranjo de erros para cada candidato de `cands`])."""
        dias = np.flatnonzero(self.tem[i])
        pode = ~np.isin(self.grupo, fora) if fora else np.ones(len(self.ests), bool)
        pode[self.sitio[i]] = False
        nv, nd = self.nv, len(dias)
        idx = np.full((nv, nd), -1, np.int64)
        cnt = np.zeros(nd, np.int64)
        falta = np.arange(nd)
        fila = []
        for d, _c, j in self._fila(i, corda, pode):
            if not len(falta):
                break
            tem = falta[self.tem[j, dias[falta]]]
            if len(tem):
                idx[cnt[tem], tem] = len(fila)
                fila.append((d, j))
                cnt[tem] += 1
                falta = falta[cnt[falta] < nv]
        previsto = cnt > 0
        dias, idx = dias[previsto], idx[:, previsto]
        if not len(dias):
            return dias, [np.zeros(0) for _ in cands]
        base = len(fila) + 1
        if base ** nv < 2 ** 62:                                       # um número para cada conjunto de vizinhas
            chave = np.zeros(len(dias), np.int64)
            for linha in idx:
                chave = chave * base + linha + 1
            _u, um, inv = np.unique(chave, return_index=True, return_inverse=True)
        else:
            _u, um, inv = np.unique(idx.T, axis=0, return_index=True, return_inverse=True)
        inv = inv.reshape(-1)
        conjuntos = [[r for r in idx[:, u].tolist() if r >= 0] for u in um]
        quem = np.array([j for _d, j in fila])
        z = np.where(idx >= 0, self.v[quem[idx], dias], 0.0)
        cad, eu = self.cad, self.ests[i]
        if self.com_altitude:                                          # IN-7 (i): a mesma soma do interpolar
            alt = np.array([(float(cad[self.ests[j]]['altitude']) - float(cad[eu]['altitude'])) * self.ri['gradiente_C_por_m']
                            for j in quem])
            z = np.where(idx >= 0, z + alt[idx], 0.0)
        # ZD-1: vizinha na mesma coordenada (só acontece com sítios que não a tiram do treino)
        zero = np.flatnonzero((self.redondo == self.redondo[i]).all(axis=1) & pode)
        com_zero = np.flatnonzero(self.tem[np.ix_(zero, dias)].any(axis=0)) if len(zero) else ()
        medido = self.v[i, dias]
        out = []
        for cand in cands:
            zc = z
            if self.ajuste is not None:                              # [23/12/2026] GR-1: vizinha levada à altitude do alvo
                ad = self.ajuste(i, quem, dias, fora, cand)
                zc = np.where(idx >= 0, z + ad[np.where(idx >= 0, idx, 0), np.arange(len(dias))], 0.0)
            w = np.zeros((nv, len(um)))
            total = np.zeros(len(um))
            for u, rs in enumerate(conjuntos):
                if any(fila[r][0] == 0 for r in rs):                   # distância zero: é dia da ZD-1, refeito abaixo
                    total[u] = 1.0
                    continue
                ws = self._pesos(i, [fila[r] for r in rs], cand)
                w[:len(ws), u] = ws
                total[u] = sum(ws)
            v = soma_como_python([w[m][inv] * zc[m] for m in range(nv)]) / total[inv]
            for t in com_zero:
                valores = [{'estação': self.ests[j], 'latitude': cad[self.ests[j]]['latitude'],
                            'longitude': cad[self.ests[j]]['longitude'], 'altitude': cad[self.ests[j]].get('altitude'),
                            'valor': float(self.v[j, dias[t]])}
                           for j in sorted(zero.tolist(), key=lambda j: self.codigo[j]) if self.tem[j, dias[t]]]
                if self.ajuste is not None:
                    js = np.array([self.ests.index(x['estação']) for x in valores])
                    mais = self.ajuste(i, js, dias[t:t + 1], fora, cand)[:, 0]
                    valores = [dict(x, valor=x['valor'] + float(a)) for x, a in zip(valores, mais)]
                p = {'ponto': eu, 'latitude': cad[eu]['latitude'], 'longitude': cad[eu]['longitude'],
                     'altitude': cad[eu].get('altitude')}
                v[t] = LIM.interpolar(valores, [p], self.metodo, dict(cand), self.regras)[0]['valor']
            if self.ajuste is not None:
                v = self.ajuste.limita(v)
            out.append(v - medido)
        return dias, out


def _rmse(es):
    es = es[~np.isnan(es)]                                       # o cv_d39 descarta a previsão sem número (NaN)
    return math.sqrt(math.fsum((es * es).tolist()) / len(es)) if len(es) else None


_REDE = None


def _de_dentro(i):
    """RMSE da estação i, por candidato, na escolha de dentro de cada dobra de fora que não é a dela, e na da grade (None)."""
    r = _REDE
    corda, h = r._corda2(i), int(r.grupo[i])
    out = {}
    for g in [None] + [g for g in sorted(set(r.grupo.tolist())) if g != h]:
        _d, es = r.erros(i, corda, [h] if g is None else [h, g], r.candidatos)
        out[g] = [_rmse(e) for e in es]
    return out


def _de_fora(tarefa):
    i, fora, k = tarefa
    dias, (e,) = _REDE.erros(i, _REDE._corda2(i), fora, [_REDE.candidatos[k]])
    ha = ~np.isnan(e)                                            # o cv_d39 descarta a previsão sem número (NaN)
    return (dias[ha] + _REDE.d0).astype(np.int32), e[ha]


def _roda(funcao, tarefas, processos):
    if processos <= 1:
        return [funcao(t) for t in tarefas]
    # ProcessPoolExecutor: se um processo morrer (falta de memória), sai erro na hora; o Pool esperava para sempre
    with ProcessPoolExecutor(processos, mp_context=multiprocessing.get_context('fork')) as p:
        return list(p.map(funcao, tarefas, chunksize=max(1, len(tarefas) // (processos * 16))))


def escolhe(dentro, n_cand, grupos):
    """VA-1, RC-1 e RB-1: {'escolhas': [{'dobra', 'candidato'}], 'candidato_da_grade'}, pela mediana dos RMSE das estações na validação de dentro
    (`dentro`: a saída do _de_dentro de cada estação). [23/12/2026] Não usa o modo da validação de fora: a mesma escolha serve aos dois."""
    def de(g):
        melhor = None
        for k in range(n_cand):
            rmses = [x[g][k] for x in dentro if g in x and x[g][k] is not None]
            if not rmses:
                raise ValueError(f'candidato {k} sem estação prevista na validação de dentro')
            med = statistics.median(rmses)
            if melhor is None or med < melhor[1]:
                melhor = (k, med)
        return melhor[0]
    return {'escolhas': [{'dobra': g, 'candidato': de(g)} for g in grupos], 'candidato_da_grade': de(None)}


def escolha_dada(escolha, n_cand, grupos):
    """A escolha pronta, depois de conferida com as dobras e os candidatos daqui."""
    if [x['dobra'] for x in escolha['escolhas']] != list(grupos):
        raise ValueError('a escolha dos candidatos não é destas dobras')
    ks = [x['candidato'] for x in escolha['escolhas']] + [escolha['candidato_da_grade']]
    if not all(0 <= k < n_cand for k in ks):
        raise ValueError(f'a escolha tem candidato que não existe aqui: {ks}, de {n_cand}')
    return {'escolhas': [dict(x) for x in escolha['escolhas']], 'candidato_da_grade': escolha['candidato_da_grade']}


def validacao_cruzada(series, cadastro, dobras, variavel, nome, metodo, candidatos, regras, modo='blocos', processos=1,
                      ajuste=None, classe=None, alvos=None):
    """A mesma saída de cv_d39.validacao_cruzada(diario, ..., prever=None), com 'erros' num objeto Erros. `ajuste` (GR-1,
    [23/12/2026]): função que recebe a rede e devolve o que somar ao valor de cada vizinha; sem ela, nada muda. `classe` (PO-1,
    [23/12/2026]): a classe da rede, se a previsão for outra; sem ela, a _Rede. `alvos` ([23/12/2026], ponto_d39): só estas
    estações são previstas na dobra de fora; sem ele, todas."""
    global _REDE
    if not candidatos:
        raise ValueError('nenhum candidato')
    grupo = dict(dobras['grupo'])
    cad = {c['estação']: c for c in cadastro if c['estação'] in grupo}
    faltam = sorted(set(grupo) - set(cad), key=_oc1)
    if faltam:
        raise ValueError(f'estações de dobras sem cadastro: {faltam}')
    if modo not in ('blocos', 'uma estação'):
        raise ValueError(f'modo desconhecido: {modo!r}')
    sitio = {}
    for s in dobras.get('sítios', []):                                                             # GD-1
        for x in s:
            sitio[x] = set(s)
    minhas = {}
    for (_rede, est, var), s in series.items():
        if var == variavel and est in grupo:
            if est in minhas:
                raise ValueError(f'a estação {est} tem {var} em duas redes')
            minhas[est] = s
    ests = sorted(grupo, key=_oc1)
    grupos = sorted(set(grupo.values()))
    _REDE = (classe or _Rede)(ests, cad, minhas, grupo, sitio, metodo, candidatos, regras)
    try:
        if ajuste is not None:
            _REDE.ajuste = ajuste(_REDE)
        escolhas, k_dobra, grade = [], {g: 0 for g in grupos}, 0
        if len(candidatos) > 1:                                                                    # VA-1, RC-1 e RB-1
            e = escolhe(_roda(_de_dentro, range(len(ests)), processos), len(candidatos), grupos)
            escolhas, grade = e['escolhas'], e['candidato_da_grade']
            k_dobra = {x['dobra']: x['candidato'] for x in escolhas}
        tarefas = [(i, [grupo[st]] if modo == 'blocos' else [], k_dobra[grupo[st]]) for i, st in enumerate(ests)
                   if alvos is None or st in alvos]
        res = _roda(_de_fora, tarefas, processos)
    finally:
        _REDE = None
    erros = Erros(variavel, nome, cad, {st: r for st, r in zip([ests[t[0]] for t in tarefas], res) if len(r[0])})
    return {'erros': erros, 'escolhas': escolhas, 'candidato_da_grade': grade}
