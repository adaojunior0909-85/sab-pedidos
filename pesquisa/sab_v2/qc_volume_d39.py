"""Versão de volume do QC do D39: as mesmas marcas do qc_d39.qc, com as séries em arranjos.

[22/12/2026] Item (25) do "pode" do responsável de 22/12/2026 10:13:33 UTC (R-1 (a)): "quatro versões de volume (duplicatas,
QC, validação cruzada e decisão), aceitas só com a mesma saída das funções de hoje". Escrita depois do teste
pesquisa/sab_v2/teste_qc_volume_d39.py (rodado antes contra a função vazia).

[22/12/2026] dias_sem_status: a contagem do aviso da SB-1, igual à do qc_d39.dias_sem_status.

Nenhuma regra está neste arquivo: as contas são as do qc_d39._nucleo, as mesmas linhas de código que o qc_d39.qc roda. Só muda
onde os dados ficam. Cada dicionário {data: ...} vira um arranjo de dias seguidos, da primeira à última data da série:
  - Valores: {data: valor} em 9 bytes por dia (valor e presença);
  - Linhas: {data: linha do diário} em 5 bytes por dia (presença, status e horas), porque o núcleo só lê isso da linha;
  - Testados: o conjunto dos (série, data) julgados pelo item 8, em 1 byte por dia;
  - Marcas: a lista de marcas, em colunas; .linhas() devolve os mesmos dicionários do qc_d39.qc, na mesma ordem.

Leituras declaradas (⚠):
  ⚠ os valores saem em ordem de data, e não na ordem em que o diário veio; as somas do mês (com correção de arredondamento, no
    Python 3.12 ou mais novo) podem mudar na última casa se o diário não vier em ordem de data. As marcas são as mesmas nos
    casos do teste, que embaralham o diário.
  ⚠ a série com falta longa no meio ocupa também os dias da falta.
Só a biblioteca padrão, numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
from array import array
from datetime import date

import numpy as np

import compacto_d39 as K
import qc_d39 as REF

_dia = date.fromordinal
_ORD_1970 = date(1970, 1, 1).toordinal()              # date.toordinal() → dias desde 1970, para o datetime64


def _denso(s, valores, falta, tipo):
    """Um arranjo com um lugar para cada dia entre a primeira e a última data da série."""
    out = np.full(int(s.dia[-1]) - int(s.dia[0]) + 1, falta, dtype=tipo)
    out[s.dia - s.dia[0]] = valores
    return out


class Valores:
    """{data: valor} de uma série, em ordem de data; aceita tirar um valor (del), e não aceita pôr."""
    __slots__ = ('o', 'n', 'tem', 'v', 'k')

    def __init__(self, s):
        ha = ~np.isnan(s.valor)
        self.o = int(s.dia[0])
        self.tem = bytearray(_denso(s, ha, 0, np.uint8).tobytes())
        self.v = array('d', _denso(s, np.where(ha, s.valor, 0.0), 0.0, np.float64).tobytes())
        self.n = len(self.tem)
        self.k = int(ha.sum())

    def bytes(self):
        return len(self.tem) + len(self.v) * self.v.itemsize

    def __len__(self):
        return self.k

    def __contains__(self, d):
        i = d.toordinal() - self.o
        return 0 <= i < self.n and self.tem[i] == 1

    def __getitem__(self, d):
        i = d.toordinal() - self.o
        if 0 <= i < self.n and self.tem[i]:
            return self.v[i]
        raise KeyError(d)

    def __delitem__(self, d):
        i = d.toordinal() - self.o
        if not (0 <= i < self.n and self.tem[i]):
            raise KeyError(d)
        self.tem[i] = 0
        self.k -= 1

    def _onde(self):
        return np.flatnonzero(np.frombuffer(self.tem, np.uint8).copy())

    def __iter__(self):
        return map(_dia, (self._onde() + self.o).tolist())

    def values(self):
        return np.frombuffer(self.v, np.float64)[self._onde()].tolist()

    def items(self):
        return zip(self, self.values())


class Linhas:
    """{data: linha do diário} de uma série. items() só devolve as linhas com status ou horas, que são as que o núcleo olha."""
    __slots__ = ('o', 'tem', 'status', 'horas')

    def __init__(self, s):
        self.o = int(s.dia[0])
        self.tem = bytearray(_denso(s, 1, 0, np.uint8).tobytes())
        self.status = self._coluna(s, s.status)
        self.horas = self._coluna(s, s.horas)

    @staticmethod
    def _coluna(s, x):
        return None if (x == K.AUSENTE).all() else _denso(s, x, K.AUSENTE, np.int16)

    def bytes(self):
        return len(self.tem) + sum(x.nbytes for x in (self.status, self.horas) if x is not None)

    def __contains__(self, d):
        i = d.toordinal() - self.o
        return 0 <= i < len(self.tem) and self.tem[i] == 1

    def __iter__(self):
        return map(_dia, (np.flatnonzero(np.frombuffer(self.tem, np.uint8)) + self.o).tolist())

    def items(self):
        cols = [x for x in (self.status, self.horas) if x is not None]
        if not cols:
            return
        onde = np.flatnonzero(np.logical_or.reduce([x != K.AUSENTE for x in cols]))
        st, h = ([None] * len(onde) if x is None else [None if v == K.AUSENTE else v for v in x[onde].tolist()]
                 for x in (self.status, self.horas))
        for i, a, b in zip(onde.tolist(), st, h):
            yield _dia(i + self.o), {'status_ana': a, 'horas_com_dado': b}


class Testados:
    """Conjunto dos (série, data) julgados. Um dia fora da série não é guardado: o núcleo só pergunta por dias com valor."""
    __slots__ = ('series',)

    def __init__(self):
        self.series = {}

    def define(self, k, s):
        self.series[k] = (int(s.dia[0]), bytearray(int(s.dia[-1]) - int(s.dia[0]) + 1))

    def add(self, kd):
        o, b = self.series[kd[0]]
        i = kd[1].toordinal() - o
        if 0 <= i < len(b):
            b[i] = 1

    def __contains__(self, kd):
        o, b = self.series[kd[0]]
        i = kd[1].toordinal() - o
        return 0 <= i < len(b) and b[i] == 1


class Marcas:
    """A lista de marcas do QC em colunas (uma marca = um dia), na ordem em que saem."""
    CAMPOS = ('estação', 'variável', 'teste', 'ação', 'código', 'marcado_por')

    def __init__(self):
        self.textos, self.indice = [], {}
        self.cols = {c: array('i') for c in self.CAMPOS}
        self.ini, self.fim = array('i'), array('i')

    def append(self, m):
        for c, col in self.cols.items():
            t = m[c]
            i = self.indice.get(t)
            if i is None:
                i = self.indice[t] = len(self.textos)
                self.textos.append(t)
            col.append(i)
        self.ini.append(m['data_inicial'].toordinal())
        self.fim.append(m['data_final'].toordinal())

    def __len__(self):
        return len(self.ini)

    def linhas(self):
        """Os mesmos dicionários do qc_d39.qc, um de cada vez."""
        t, c = self.textos, self.cols
        for i in range(len(self.ini)):
            yield {'estação': t[c['estação'][i]], 'variável': t[c['variável'][i]], 'data_inicial': _dia(self.ini[i]),
                   'data_final': _dia(self.fim[i]), 'teste': t[c['teste'][i]], 'ação': t[c['ação'][i]],
                   'código': t[c['código'][i]], 'marcado_por': t[c['marcado_por'][i]]}


def qc(series, cadastro, regras):
    """As marcas do qc_d39.qc(diario, cadastro, regras), num objeto Marcas. `series`: compacto_d39.compactar(diario)."""
    if hasattr(cadastro, 'to_dict'):
        cadastro = cadastro.to_dict('records')
    cad = {(str(e['rede']), str(e['estação'])): e for e in cadastro}
    testado = Testados()
    for k, s in series.items():
        testado.define(k, s)
    linhas = {k: Linhas(s) for k, s in series.items()}
    val = {k: Valores(s) for k, s in series.items()}
    return REF._nucleo(cad, linhas, val, regras, Marcas(), testado)


def dias_sem_status(series, regras):
    """[22/12/2026] A mesma lista do qc_d39.dias_sem_status (aviso da SB-1), com as séries em arranjos."""
    sem = regras['status_ana_sem_status']
    if sem not in regras['status_ana_aceitos_no_principal']:
        return []
    por_ano = {}
    for (rede, est, var), s in series.items():
        dias = s.dia[(s.status == sem) & (s.status != K.AUSENTE) & ~np.isnan(s.valor)]
        if len(dias):
            anos = (dias.astype('datetime64[D]') - _ORD_1970).astype('datetime64[Y]').astype(int) + 1970
            for a, n in zip(*(x.tolist() for x in np.unique(anos, return_counts=True))):
                por_ano[(rede, est, var, a)] = n
    return REF.conta_sem_status(por_ano)
