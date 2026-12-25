"""Controle de qualidade da radiação solar estimada das convencionais (D39; OQ-1, passo 4).

[23/12/2026] Escolha OQ-1 do responsável (23/12/2026, 04:33:25 UTC): "(4) a estimada passa pelos testes que a Emenda 3 já fixa
para a radiação solar, na ordem da OT-1: faixas do item 5, linha reta do item 7, vizinhas do item 8 e homogeneidade do item 9. As
vizinhas seguem a CV-1, sem mudança: primeiro as da mesma rede e, com menos de 3, completam os piranômetros aprovados. O valor
marcado para verificação segue a VV-1. Os piranômetros não são julgados de novo, e a calibração não é refeita. A guardada segue a
RG-11 e a HG-1: não é vizinha de ninguém e não passa pela homogeneidade." Código pela exceção de 23/12/2026 04:55:37 UTC. Escrito
depois do teste pesquisa/sab_v2/teste_qc_rs_estimada_d39.py (rodado antes contra o módulo vazio).

Como, sem mudar o qc_d39 (lista da QV-4):
  - itens 5, 7 e 8: as contas do qc_d39._nucleo, com as séries dos piranômetros num arranjo que não deixa tirar valor e a
    homogeneidade desligada (nenhum nível de segmentação); as marcas dos piranômetros não saem daqui;
  - item 9: o mesmo laço do qc_d39, só com as estimadas como alvo: referência pela mediana das vizinhas (CV-1,
    XC-1), ln da razão, sem o ciclo do ano, Pettitt e SNHT do qc_d39._quebras, confirmação pela outra combinação ou pela troca de
    metadado, exclusão das estimadas com quebra pelo qc_d39._laco_homogeneidade (LA-3, [23/12/2026]); o piranômetro nunca é
    excluído. O teste confere que, sem
    piranômetro, sai o mesmo que o qc_d39.

Leituras declaradas (⚠), "decidido pela recomendação" (exceção de 23/12), para o responsável rever:
  (1) o piranômetro com quebra, que já saiu antes dela no passo 1, entra como referência com o que restou;
  (2) código de estação igual entre uma estimada e um piranômetro é erro (as marcas do qc_d39 não dizem a rede).
[23/12/2026, nota datada] LA-3: a lista que alterna não passa mais calada; ver qc_d39._laco_homogeneidade e o caso
t_alterna do teste. [25/12/2026] As séries entram no _nucleo em arranjos (classes do qc_volume_d39.py), que são o caminho rápido do
qc_d39 e dão as mesmas marcas; antes eram dicionários por dia. O tamanho mínimo do item 10 é contado depois, fora deste módulo.
Só a biblioteca padrão, numpy e módulos do D39. Não lê arquivo, não grava nada; a entrada não muda.
"""
import math
import statistics
from datetime import date

import numpy as np

import compacto_d39 as K
import leitura_volume_d39 as LV
import qc_d39 as QC
import qc_volume_d39 as VOL

RS = QC.RADIACAO


class _SemTirar(VOL.Valores):
    """Série de piranômetro: o _nucleo não tira valor dela."""
    __slots__ = ()

    def __delitem__(self, d):
        pass


def _monta(estimada, piranometros):
    """(linhas, valores, julgados) em arranjos, como no qc_volume_d39.qc; a série sem nenhum valor fica num dicionário vazio."""
    linhas, val, testado = {}, {}, VOL.Testados()
    for grupo, tipo in ((estimada, VOL.Valores), (piranometros, _SemTirar)):
        for (rede, est), s in sorted(grupo.items(), key=lambda kv: (kv[0][0], str(kv[0][1]))):
            k = (rede, str(est), RS)
            dia, v = np.asarray(s.dia, np.int64), np.asarray(s.valor, float)
            fica = np.flatnonzero(~np.isnan(v))
            fica = fica[np.argsort(dia[fica], kind='stable')]
            fica = fica[np.append(np.diff(dia[fica]) != 0, True)] if len(fica) else fica          # data repetida: vale a última, como antes
            if not len(fica):
                linhas[k], val[k] = {}, {}
                continue
            nada = np.full(len(fica), K.AUSENTE, np.int16)
            s = K.Serie(dia[fica], v[fica], nada, nada)
            linhas[k], val[k] = VOL.Linhas(s), tipo(s)
            testado.define(k, s)
    return linhas, val, testado


def _homogeneidade(cad, linhas, val, alvos, regras):
    """O item 9 do qc_d39 só com as estimadas como alvo, com o mesmo laço (LA-3); devolve ({série: primeiro dia que
    fica}, [séries com o aviso "homogeneidade não concluída"])."""
    hr, rv, raio_terra = regras['homogeneidade'], regras['vizinhas'], regras['raio_da_terra_km']

    def guardada(st):
        g = cad.get(st, {}).get('guardada')
        return not QC._vazio(g) and bool(g)

    def marcada(st):                                     # [23/12/2026] E4-A: a marca do item 2, como no qc_d39
        m = cad.get(st, {}).get('não_é_vizinha')
        return not QC._vazio(m) and bool(m)

    def coord(st):
        return float(cad[st]['latitude']), float(cad[st]['longitude'])

    estacoes = sorted({(k[0], k[1]) for k in linhas if (k[0], k[1]) in cad})
    mesma_rede, outra_rede = QC._indice_vizinhas(estacoes, [coord(s) for s in estacoes], [guardada(s) or marcada(s) for s in estacoes],
                                                 rv['raio_km'], rv['distância_mínima_km'], raio_terra)
    mínimo_dias = regras['mês_válido_dias_mínimos_variáveis_do_ar']
    tot = {}
    for k in val:
        pm = {}
        for d, v in val[k].items():
            pm.setdefault(QC._mes(d), []).append(v)
        for t, vs in pm.items():
            if len(vs) >= mínimo_dias:
                tot.setdefault(k, {})[t] = sum(vs) / len(vs)
    ks = [k for k in sorted(alvos) if k in tot and not guardada((k[0], k[1]))]

    def vizinhas(st, máximo, mínimo, tem, sem):
        mesma = [o for _d, o in mesma_rede[st] if o not in sem and tem(o)][:máximo]
        if len(mesma) < mínimo:
            mesma += [o for _d, o in outra_rede[st] if o not in sem and tem(o)][:máximo - len(mesma)]
        return mesma

    cache = {}

    def serie_ref(k, excl, combinacao):
        st = (k[0], k[1])
        dist = {o: d for d, o in mesma_rede[st] + outra_rede[st]}
        s = {}
        for t, v in tot[k].items():
            def tem(o, t=t):
                return t in tot.get((o[0], o[1], RS), {})
            nb = vizinhas(st, hr['vizinhas_máximo'], rv['mínimo'], tem, excl)
            if combinacao == 2 and nb:
                perto = min(nb, key=lambda o: (dist[o], o))
                nb = vizinhas(st, hr['vizinhas_máximo'], rv['mínimo'], tem, QC._Mais(excl, perto))
            if len(nb) < rv['mínimo']:
                continue
            ref = statistics.median([tot[(o[0], o[1], RS)][t] for o in nb])
            if v <= 0 or ref <= 0:                                                     # ZR-1
                continue
            s[t] = math.log(v / ref)
        por_mes = {}
        for t, x in s.items():
            por_mes.setdefault(t % 12, []).append(x)
        media = {m: sum(xs) / len(xs) for m, xs in por_mes.items()}
        return {t: x - media[t % 12] for t, x in s.items()}

    def confirmadas(k, excl):
        q1 = QC._quebras(serie_ref(k, excl, 1), hr, regras['semente'], cache)
        if not q1:
            return []
        q2 = QC._quebras(serie_ref(k, excl, 2), hr, regras['semente'], cache)
        tm = cad[(k[0], k[1])].get('trocas_de_metadado')
        trocas = [QC._mes(QC._data(x[0] if isinstance(x, (tuple, list)) else x))
                  for x in ([] if QC._vazio(tm) else tm or [])]
        w = hr['confirmação_meses']
        return [q for q in q1 if any(abs(q - o) <= w for o in q2) or any(abs(q - o) <= w for o in trocas)]

    reprova, avisa = QC._laco_homogeneidade(ks, confirmadas, hr['voltas_finais'])
    return {k: QC._dias_do_mes(q)[0] for k, q in reprova.items()}, avisa


def controla(estimada, piranometros, cadastro, regras):
    """{'aprovada': {(rede, estação): Insolacao(dia, valor)}, 'marcas': marcas do qc_d39 só das estimadas}.

    `estimada` e `piranometros`: {(rede, estação): (dia ordinal, valor)}; os piranômetros já aprovados no passo 1."""
    alvos = {str(e) for _r, e in estimada}
    repetidos = sorted(alvos & {str(e) for _r, e in piranometros})
    if repetidos:
        raise ValueError(f'código igual numa estimada e num piranômetro: {", ".join(repetidos)}')
    cad = {(str(c['rede']), str(c['estação'])): c for c in cadastro}
    linhas, val, testado = _monta(estimada, piranometros)
    sem_hom = dict(regras, homogeneidade=dict(regras['homogeneidade'], níveis_da_segmentação=0))
    marcas = [m for m in QC._nucleo(cad, linhas, val, sem_hom, [], testado) if m['estação'] in alvos]
    ks = [(r, str(e), RS) for r, e in estimada]
    reprova, avisa = _homogeneidade(cad, linhas, val, ks, regras)
    for k, ini in sorted(reprova.items()):
        for d in sorted(val[k]):
            if d < ini:
                del val[k][d]
                marcas.append({'estação': k[1], 'variável': RS, 'data_inicial': d, 'data_final': d, 'teste': 'homogeneidade',
                               'ação': QC.REPROVADO, 'código': 'homogeneidade', 'marcado_por': ''})
    for k in avisa:                                       # [23/12/2026] LA-3: aviso sobre a série, sem tirar dia
        if val.get(k):
            marcas.append({'estação': k[1], 'variável': RS, 'data_inicial': min(val[k]), 'data_final': max(val[k]),
                           'teste': 'homogeneidade', 'ação': QC.AVISO, 'código': QC.AVISO_HOMOGENEIDADE, 'marcado_por': ''})
    aprovada = {}
    for r, e in estimada:
        v = val[(r, str(e), RS)]
        dias = sorted(v)
        aprovada[(r, e)] = LV.Insolacao(np.array([d.toordinal() for d in dias], np.int32),
                                        np.array([v[d] for d in dias], float))
    return {'aprovada': aprovada, 'marcas': marcas}
