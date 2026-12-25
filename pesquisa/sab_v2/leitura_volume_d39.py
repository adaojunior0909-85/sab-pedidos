"""Leitura por partes da lista congelada do D39, com as linhas em arranjos: o que o leitura_d39.montar entrega, sem as listas.

[22/12/2026] Item (29) do "pode" do responsável de 22/12/2026 11:16:35 UTC: "ligar as quatro versões de volume no encadeamento,
com a leitura por partes, aceito só com a mesma saída do encadeamento de hoje em dados sintéticos". Escrito depois do teste
pesquisa/sab_v2/teste_leitura_volume_d39.py (rodado antes contra a função vazia).

Nenhuma regra de leitura está neste arquivo: cada parte é lida pelo próprio leitura_d39.montar, com a Tabela daqui no lugar dos
dicionários (parâmetro `tabela`). O que muda:
  1. dividir(): a lista congelada vira partes que não dividem nenhuma estação: Hidroweb e GHCN-Daily, um grupo de postos por
     parte (o mesmo posto em dois arquivos fica na mesma); INMET convencionais, automáticas (a janela do dia, as horas repetidas e
     as trocas de metadado juntam os ZIPs dos anos) e telemétricas (o cadastro é um arquivo só), uma parte para cada rede, que não
     ganha com mais processos (as 27 partes das automáticas e as 26 do BDMEP do roteiro viram uma de cada);
  2. ler(): confere o SHA-256 e lê cada parte, com um ou mais processos;
  3. juntar(): soma as partes, na ordem do montar() (rede, estação, variável, data), e refaz só o que depende do cadastro
     inteiro, a região (RE-1), pela mesma função do leitura_d39.py. A mesma estação em duas partes é ValueError.

[22/12/2026, nota datada] OM-1 e COD-1 (estações repetidas do GHCN-Daily), pelo "pode" do responsável de 22/12/2026 23:14:11 UTC;
casos R1 a R5 do teste, escritos antes. A estação do GHCN-Daily e a que fica (INMET ou ANA) caem em partes diferentes: ler() calcula
uma vez, com a lista inteira, quais são (REF.repetidas_do_ghcnd) e passa a todas as partes, e juntar() soma a tabela
'repetidas_do_ghcnd' e preenche a distância com o cadastro de todas as redes, pela mesma função do leitura_d39.py.

[23/12/2026, nota datada] Coordenadas corrigidas (LAT-4 e LON-1), pelo "pode" do responsável de 23/12/2026 04:25:30 UTC; casos
K1 a K4 do teste, escritos antes. Cada parte já vem com a coordenada corrigida pelo leitura_d39.montar; juntar() só soma a
tabela 'coordenadas_corrigidas'.

[23/12/2026, nota datada] AI-1 (postos da ANA operados pelo INMET, nº 323), pelo comando do responsável de 23/12/2026 10:33:19
UTC; casos M1 a M5 do teste, escritos antes. A retirada é em juntar(), com o cadastro e as séries de todas as partes, pelas
mesmas funções do leitura_d39.py.

Tabela: as linhas de uma estação e variável, em blocos de um ano: a presença (1 byte), o valor (8), o status (2) e as horas (2),
com lugar para os 366 dias; uma série sem faltas ocupa cerca de 14 bytes por linha, contra 640 da leitura em listas (medida do
ROTEIRO_FASE1_D39.md, §2).

Saída de ler() e de juntar(): 'séries' e 'janela_das_automáticas' (compacto_d39.Serie), 'vento' (compacto_d39.Vento),
'insolação' {(rede, estação): Insolacao}, e as outras chaves do montar(), iguais.
Leituras declaradas (⚠): a ordem dos avisos e dos pontos que dependem de escolha é a das partes, e não a do montar(); com
ao_divergir='parar', a parte para antes de ler os arquivos dela, mas outra parte pode já ter sido lida (nada sai, do mesmo jeito);
gravar cada parte em disco e retomar (P0 do roteiro) é do programa da rodada, que ainda não existe.
Só a biblioteca padrão, numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import multiprocessing
import os
from array import array
from collections import namedtuple
from concurrent.futures import ProcessPoolExecutor
from datetime import date

import numpy as np

import compacto_d39 as K
import leitura_d39 as REF

Insolacao = namedtuple('Insolacao', 'dia valor')
_AUSENTE = {'d': float('nan'), 'h': K.AUSENTE}
_TIPO = {'d': np.float64, 'h': np.int16}


class Tabela:
    """O papel do dicionário {(estação, rede, data[, variável]): valor ou tupla} do leitor."""

    def __init__(self):
        self.blocos = {}                                   # (rede, estação[, variável]) -> {ano: (1º dia, presença, colunas)}
        self.tipos = None                                  # um tipo por coluna; None na tupla vira ausente
        self.simples = False
        self.n = 0

    def _acha(self, k, cria=False):
        d = k[2]
        s = (k[1], k[0]) + tuple(k[3:])
        anos = self.blocos.get(s)
        if anos is None:
            if not cria:
                return None, 0
            anos = self.blocos[s] = {}
        b = anos.get(d.year)
        if b is None:
            if not cria:
                return None, 0
            b = anos[d.year] = (date(d.year, 1, 1).toordinal(), bytearray(366), [array(t, [_AUSENTE[t]]) * 366 for t in self.tipos])
        return b, d.toordinal() - b[0]

    def _define(self, v):
        self.simples = not isinstance(v, tuple)
        n = 1 if self.simples else len(v)
        self.tipos = 'd' if n == 1 else 'dd' if n == 2 else 'dhh'           # valor; velocidade e altura; valor, status e horas

    def __contains__(self, k):
        b, i = self._acha(k)
        return b is not None and b[1][i] == 1

    def __len__(self):
        return self.n

    def __setitem__(self, k, v):
        if self.tipos is None:
            self._define(v)
        b, i = self._acha(k, cria=True)
        for t, col, x in zip(self.tipos, b[2], (v,) if self.simples else v):
            if t == 'h':
                x = K._inteiro(x, 'status ou horas')
            col[i] = _AUSENTE[t] if x is None else x
        self.n += 1 - b[1][i]
        b[1][i] = 1

    def __delitem__(self, k):
        b, i = self._acha(k)
        if b is None or not b[1][i]:
            raise KeyError(k)
        b[1][i] = 0
        self.n -= 1

    def _valor(self, b, i):
        if self.simples:
            return b[2][0][i]
        v = [col[i] for col in b[2]]
        if len(v) == 2:
            return v[0], None if v[1] != v[1] else v[1]                       # altura do anemômetro sem valor
        return v[0], None if v[1] == K.AUSENTE else v[1], None if v[2] == K.AUSENTE else v[2]

    def get(self, k, falta=None):
        b, i = self._acha(k)
        return self._valor(b, i) if b is not None and b[1][i] else falta

    def __getitem__(self, k):
        b, i = self._acha(k)
        if b is None or not b[1][i]:
            raise KeyError(k)
        return self._valor(b, i)

    def items(self):
        for s, anos in self.blocos.items():
            for b in anos.values():
                for i in range(366):
                    if b[1][i]:
                        yield (s[1], s[0], date.fromordinal(b[0] + i)) + s[2:], self._valor(b, i)

    def __iter__(self):
        return (k for k, _v in self.items())

    def chaves(self):
        """As séries (rede, estação[, variável]) com alguma linha."""
        return [s for s, anos in self.blocos.items() if any(1 in b[1] for b in anos.values())]

    def series(self, tipo):
        """{série: tipo(dia, colunas...)}, em ordem de série e de data. Cada série sai da Tabela quando fica pronta."""
        out = {}
        for s in sorted(self.chaves(), key=REF._ordem):
            anos = self.blocos.pop(s)
            quais = [(b, np.flatnonzero(np.frombuffer(b[1], np.uint8))) for _a, b in sorted(anos.items())]
            dia = np.concatenate([b[0] + q for b, q in quais]).astype(np.int32)
            cols = [np.concatenate([np.frombuffer(b[2][c], _TIPO[t])[q] for b, q in quais]) for c, t in enumerate(self.tipos)]
            out[s] = tipo(dia, *cols)
        self.blocos, self.n = {}, 0
        return out


def dividir(lista, arquivos_por_parte=300):
    """As partes da lista: cada arquivo numa só, e cada estação inteira numa parte."""
    inteiras, postos, resto = {}, {}, []
    for linha in lista:
        leitor = REF.LEITORES.get(linha['rede'])
        if leitor is None:
            resto.append(linha)
        elif leitor in ('ana_convencional', 'ghcn_daily'):
            postos.setdefault(leitor, {}).setdefault(os.path.basename(linha['arquivo']), []).append(linha)
        else:
            inteiras.setdefault(leitor, []).append(linha)
    partes = [p for p in [resto] + list(inteiras.values()) if p]
    for grupos in postos.values():
        nomes = list(grupos)
        for i in range(0, len(nomes), arquivos_por_parte):
            partes.append([linha for x in nomes[i:i + arquivos_por_parte] for linha in grupos[x]])
    return partes


def _le_parte(tarefa):
    lista, raiz, regras_leitura, regras, ao_divergir, repetidas = tarefa
    s = REF.montar(lista, raiz, regras_leitura, regras=regras, ao_divergir=ao_divergir, tabela=Tabela, repetidas=repetidas)
    s['séries'] = s.pop('diario').series(K.Serie)
    s['janela_das_automáticas'] = s['janela_das_automáticas'].series(K.Serie)
    s['vento'] = s.pop('vento_medido').series(K.Vento)
    s['insolação'] = s['insolação'].series(Insolacao)
    return s


class _Rastro:
    """Os avisos e os pontos que dependem de escolha, sem repetir (como o acumulador do leitor)."""

    def __init__(self, partes):
        self.avisos = list(dict.fromkeys(a for p in partes for a in p['avisos']))
        self.dependem = []
        for x in (x for p in partes for x in p['dependem_de_escolha']):
            if x not in self.dependem:
                self.dependem.append(x)

    def aviso(self, texto):
        if texto not in self.avisos:
            self.avisos.append(texto)

    def depende(self, item, rede='', onde=''):
        x = {'item': item, 'rede': rede or '', 'onde': onde}
        if x not in self.dependem:
            self.dependem.append(x)


def _tira_dos_postos_do_inmet(séries, cadastro, regras_leitura, raio, rastro):
    """[23/12/2026] AI-1 na leitura por partes: o posto e a convencional caem em partes diferentes; tira das séries já juntas,
    pelas mesmas funções de par e de linha do leitura_d39.py, e refaz os dias por ano do posto."""
    nomes = (regras_leitura or {}).get('nome_da_rede') or {}
    ana, inmet = nomes.get('ANA Hidroweb (pluviômetros)'), nomes.get('INMET convencionais')
    pares = REF.postos_do_inmet(cadastro, nomes, regras_leitura, raio, rastro)
    if not pares:
        return []
    do_cadastro = {(c['rede'], c['estação']): c for c in cadastro}
    for est, linha in pares.items():
        chave = (ana, est, REF.P)
        x, conv = séries.get(chave), séries.get((inmet, linha['convencional'], REF.P))
        dias = {} if x is None else {date.fromordinal(d): not np.isnan(v) for d, v in zip(x.dia.tolist(), x.valor.tolist())}
        da_conv = set() if conv is None else {date.fromordinal(d) for d, v in zip(conv.dia.tolist(), conv.valor.tolist())
                                              if not np.isnan(v)}
        fora = REF.fecha_linha_do_posto(linha, dias, da_conv)
        if not fora:
            continue
        fica = ~np.isin(x.dia, [d.toordinal() for d in fora])
        anos = {}
        for d in x.dia[fica].tolist():
            a = date.fromordinal(d).year
            anos[a] = anos.get(a, 0) + 1
        por_ano = dict(do_cadastro[(ana, est)]['dias_com_valor_por_ano'])
        if fica.any():
            séries[chave], por_ano[REF.P] = K.Serie(*(a[fica] for a in x)), anos
        else:
            del séries[chave]
            por_ano.pop(REF.P, None)
        do_cadastro[(ana, est)]['dias_com_valor_por_ano'] = por_ano
    linhas = [pares[e] for e in sorted(pares, key=REF._ordem)]
    REF.avisa_postos_do_inmet(linhas, rastro)
    return linhas


def juntar(partes, regras=None, regras_leitura=None):
    """As saídas de várias partes numa só. [23/12/2026] regras_leitura: para a AI-1, que só se faz com tudo junto."""
    out = {}
    for c in ('séries', 'janela_das_automáticas', 'vento', 'insolação'):
        todas = {}
        for p in partes:
            for k, s in p[c].items():
                if k in todas:
                    raise ValueError(f'{c}: {":".join(k)} está em duas partes')
                todas[k] = s
        out[c] = {k: todas[k] for k in sorted(todas, key=REF._ordem)}
    cadastro = sorted((dict(c) for p in partes for c in p['cadastro']), key=lambda c: REF._ordem((c['rede'], c['estação'])))
    for a, b in zip(cadastro, cadastro[1:]):
        if (a['rede'], a['estação']) == (b['rede'], b['estação']):
            raise ValueError(f"cadastro: {a['rede']}:{a['estação']} está em duas partes")
    rastro = _Rastro(partes)
    REF._regiao_do_cadastro(cadastro, regras, rastro)                         # RE-1, com o cadastro de todas as redes
    repetidas = [dict(x) for p in partes for x in p['repetidas_do_ghcnd']]    # [22/12/2026] OM-1 e COD-1
    repetidas.sort(key=lambda x: REF._ordem((x['rede'], x['estação'], list(REF.REGRAS_DAS_REPETIDAS).index(x['regra']))))
    for a, b in zip(repetidas, repetidas[1:]):
        if (a['rede'], a['estação'], a['regra']) == (b['rede'], b['estação'], b['regra']):
            raise ValueError(f"repetidas_do_ghcnd: {a['rede']}:{a['estação']} está em duas partes")
    REF._distancia_das_repetidas(repetidas, cadastro, (regras or {}).get('raio_da_terra_km'), rastro)
    corrigidas = [dict(x) for p in partes for x in p['coordenadas_corrigidas']]      # [23/12/2026] LAT-4 e LON-1
    corrigidas.sort(key=lambda x: REF._ordem((x['rede'], x['estação'])))
    for a, b in zip(corrigidas, corrigidas[1:]):
        if (a['rede'], a['estação']) == (b['rede'], b['estação']):
            raise ValueError(f"coordenadas_corrigidas: {a['rede']}:{a['estação']} está em duas partes")
    do_inmet = _tira_dos_postos_do_inmet(out['séries'], cadastro, regras_leitura, (regras or {}).get('raio_da_terra_km'), rastro)
    com_serie = {(rede, var) for rede, _est, var in out['séries']}
    fichas = {(f['rede'], f['variável']): f for p in partes for f in p['fichas'] if (f['rede'], f['variável']) in com_serie}
    out.update({'cadastro': cadastro, 'repetidas_do_ghcnd': repetidas, 'coordenadas_corrigidas': corrigidas,
                'postos_da_ANA_do_INMET': do_inmet, 'fichas': [fichas[k] for k in sorted(fichas, key=REF._ordem)],
                'avisos': rastro.avisos, 'dependem_de_escolha': rastro.dependem})
    out['lidos'], out['não_lidos'] = ([x for p in partes for x in p[c]] for c in ('lidos', 'não_lidos'))
    out['recusados'] = []
    for x in (x for p in partes for x in p['recusados']):
        if x not in out['recusados']:                                         # o cadastro fora da lista é conferido em cada parte
            out['recusados'].append(x)
    return out


def ler(lista, raiz, regras_leitura, regras=None, ao_divergir='parar', arquivos_por_parte=300, processos=1):
    """O leitura_d39.montar por partes; ver o cabeçalho."""
    repetidas = REF.repetidas_do_ghcnd(lista, raiz, regras_leitura)           # [22/12/2026] OM-1 e COD-1
    tarefas = [(p, raiz, regras_leitura, regras, ao_divergir, repetidas) for p in dividir(lista, arquivos_por_parte) or [[]]]
    if processos <= 1:
        partes = [_le_parte(t) for t in tarefas]
    else:
        # ProcessPoolExecutor: se um processo morrer (falta de memória), sai erro na hora; o Pool esperava para sempre
        with ProcessPoolExecutor(processos, mp_context=multiprocessing.get_context('fork')) as p:
            partes = list(p.map(_le_parte, tarefas, chunksize=1))
    out = juntar(partes, regras, regras_leitura)
    lugar = {}
    for i, linha in enumerate(lista):
        lugar.setdefault((linha['rede'], linha['arquivo']), i)
    nomes = (regras_leitura or {}).get('nome_da_rede') or {}
    for c in ('lidos', 'recusados', 'não_lidos'):                             # na ordem do montar(): a da lista, e nos não lidos
        out[c].sort(key=lambda x: (c == 'não_lidos' and x['rede'] in REF.LEITORES and x['rede'] in nomes,     # antes os sem leitor
                                   lugar.get((x['rede'], x['arquivo']), len(lista))))                         # ou sem nome
    return out
