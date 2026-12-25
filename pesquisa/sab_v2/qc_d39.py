"""Controle de qualidade das estações da grade própria do SAB (D39, emenda 3).

[20/12/2026] Código escrito pelo "pode" do responsável de 20/12/2026 11:42:32 UTC ("Escrever e rodar o QC", em resposta
ao texto pronto recomendado): escrever este módulo a partir da função vazia do HEAD (SHA-256 90381660…1026, l.559 do
pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md), pelo item 12 da Emenda 3 (IT-1) e pelos itens da Emenda 3 e da Emenda dos
limites que o teste cobre, com cada número vindo do `regras`, nada embutido; rodar uma vez só o teste
pesquisa/sab_v2/teste_qc_d39.py de SHA-256 f3519d13…917a (52 casos, l.672). O commit pede "pode" próprio.

Regras seguidas (PROTOCOLO_D39, Emenda 3; linhas do protocolo):
  - item 4, OT-1 e VV-1 (l.443-450): estação por estação, (1) faixas físicas, (2) consistência interna, (3) status da
    ANA, linha reta e acumulados, (4) QC com vizinhas (precipitação diária, variáveis do ar diárias, unidades trocadas,
    precipitação mensal, zeros falsos), (5) homogeneidade; o valor reprovado (ou "sem dado") não entra em nenhum teste
    seguinte; o marcado segue até a verificação; nos acumulados, "sem dado" é só a ausência no arquivo. A verificação
    pelas vizinhas é o teste do item 8 da mesma variável: o que ele reprova sai com o código "vizinhas" e a coluna
    "marcado por"; o que não pode ser testado fica, com o aviso "não verificado".
  - item 5 (l.451-461): faixas da tabela, com RQ-1 (Rso = (0,75 + 2×10⁻⁵·z)·Ra) e VB-1 (valor > 300 mm vai para
    verificação, inclusive entre 1.310,68 e 1.828,8 mm). Ra pela FAO-56 (eq. 21, com a eq. 23 a 25).
  - item 6 (l.462-474): IG-1 (as duas iguais a 0 °C no dia; ≥ 10 dias no mês com a máxima igual à mínima); M-igual
    (a igualdade que sobra vai para verificação, fora do teste iterativo); teste iterativo M-3, 4a-2 e V-1 (em cada
    volta, todos os valores com o maior número de inconsistências, empates incluídos); amplitude defasada 4b-1 e AD-1,
    com AF-1 (só os dias presentes; o valor do dia e pelo menos um dos três do outro lado); radiação solar > Ra já sai
    na faixa.
  - item 7 (l.475-494): LR-A e escolha 6 (20 valores iguais seguidos; falta e reprovado pulados; na precipitação os zeros
    pulados; no vento os zeros contam); escolha 7 (só o status 1 da ANA no principal; os outros viram "sem dado"),
    mudada em 22/12/2026 pela SB-1 (emenda no fim do protocolo): o dia sem status (0) entra junto com o status 1, passa pelo
    controle inteiro e leva o aviso contado por dias_sem_status(); os aceitos vêm do `regras` ([0, 1] no principal, [1] na
    conta de comparação e [0, 1, 2] na sensibilidade);
    PC-1 (valor depois de ≥ 2 dias ausentes no arquivo e acima do percentil 99, interpolação linear, dos dias com
    precipitação > 0,5 mm, sem os reprovados; com < 100 desses dias, o teste não se aplica); MZ-1 (zeros falsos: mês
    todo em 0 mm, média do mês do calendário ≥ 100 mm em ≥ 5 anos válidos, ≥ 3 vizinhas a ≤ 150 km com ≥ 50 mm cada:
    o mês vira "sem dado"); BU-1 (unidades trocadas: razão dentro de um fator 1,5 de 10, 1/10 ou 1/25,4, bordas dentro,
    em ≥ 12 meses consecutivos válidos na mesma faixa: o trecho vai para verificação).
  - item 8 (l.495-525): CV-1 (mesma rede primeiro, da mais próxima à mais distante, até o máximo; com menos de 3,
    completam as de outras redes; a ≤ 1 km não entram; com menos de 3, não julgada; iterativo, um valor por vez, o de
    maior desvio); 4c-1 com DZ-1, DB-1, RK-1, VS-1, GL-1 e NV-1; AA-1 (variáveis do ar diárias); AM-1 (mensal).
  - item 9 (l.526-542): Pettitt e SNHT com α do `regras`, n efetivo pela autocorrelação de ordem 1 (EF-1), candidata
    quando os dois concordam a ± 12 meses (MQ-1, data = média arredondada); série mensal contra a mediana das vizinhas
    do item 8 (diferença nas temperaturas e na umidade; ln da razão na precipitação, na radiação solar e no vento;
    ZR-1); ≥ 72 meses válidos de cada lado e segmentação binária até 3 níveis (VQ-1); vizinhas com quebra confirmada
    saem da referência; confirmada = aparece também com a outra combinação (XC-1) ou coincide com troca do metadado;
    sai o trecho anterior à última quebra confirmada; SNHT pelo valor crítico de 1.000 séries de ruído branco com o n
    efetivo arredondado (SN-1), semente do `regras`. Leitura do código do D10 (pesquisa/d10/d10_etapa2.py), como o
    protocolo declara.
  - Emenda dos limites: RG-11 (l.634: a estação guardada não serve de vizinha de nenhuma estação, nem no QC, nem na
    homogeneidade; o QC da própria guardada usa as vizinhas da grade), HG-1 (l.638: a guardada não é homogeneizada) e
    GQ-1 (l.644: chave `guardada` no cadastro).

[24/12/2026, nota datada no fim do protocolo] No Pettitt, o expoente do n efetivo é 2 e o r1 sai da série sem os degraus candidatos
(muda a EF-1); o SNHT fica com a EF-1. Ver _sem_degraus.
[24/12/2026, nota datada no fim do protocolo] B1, mês seco da precipitação (muda a AM-1 e a ZR-1): com a mediana das vizinhas abaixo de
30 mm, o mês só é julgado com 100 mm ou mais acima dela, e não entra na série da homogeneidade.
[24/12/2026, nota datada no fim do protocolo] C1 (muda a LA-3): se as 10 voltas do item 9 acabam, decide-se estação por estação pelas
4 últimas voltas. Ver _laco_homogeneidade.
[24/12/2026, nota datada no fim do protocolo] K1, muda a AM-1: o mês de precipitação completo que perdeu dias no 4c-1 é comparado
com as vizinhas nos dias que sobraram; se passar do limite, eles também são reprovados.

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ estação = (rede, código); a saída traz o código na coluna 'estação' (como a IT-1 fixa).
  ⚠ códigos fora da lista da D39 l.92 (faixa, linha reta, acumulado, vizinhas, homogeneidade, metadado, duplicata,
    defasagem): "consistência interna" (item 6), "horas do dia" (MH-1), "status da ANA" (escolha 7) e "zeros falsos"
    (MZ-1); nas verificações, o código é o nome do teste que marcou.
  ⚠ MH-1: o dia horário com < 22 horas vira "sem dado" antes das faixas (é da agregação do dia).
  ⚠ status da ANA: a linha com status preenchido e fora dos aceitos vira "sem dado" no passo (3); status vazio não muda.
  ⚠ [21/12/2026] ausente (status, valor, horas, guardada, trocas de metadado) = None, float NaN ou o texto '' ou 'nan'
    (_vazio), como o None; o status '1' em texto não é tratado (o contrato da IT-1 é inteiro).
  ⚠ PC-1: só conta a falta que vem depois de uma linha presente da série (o começo da série não é "depois de ausentes").
  ⚠ rank (RK-1): janela de 29 dias centrada na mesma data do calendário em todos os anos da estação; o rank do valor
    entra com ele no conjunto; o total 0 não tem rank (alvo de 0 mm vai ao limite de 269,24 mm; vizinha com 0 mm não
    conta como vizinha com rank). Pela VS-1 (l.294), o Δrank só é calculado com o alvo com rank e com o mínimo do
    `regras` (3) de vizinhas com rank em cada um dos dias −1, 0 e +1; senão, o limite é 269,24 mm. O Δrank é a
    distância do rank do alvo ao intervalo [menor, maior] dos ranks das vizinhas (DZ-1), e vale 1 abaixo de 1 (DB-1).
    Quando a grandeza não passa do limite com Δrank = 100 (o maior possível), o rank não é calculado.
  ⚠ 4c-1: o "maior desvio" que sai primeiro é o maior excesso da diferença sobre o limite.
  ⚠ IG-1: os dias com a máxima e a mínima as duas a 0 °C saem antes da contagem dos 10 dias iguais do mês.
  ⚠ AA-1: desvio = |d − mediana de d| ÷ (1,4826 × MAD); o maior desvio sai primeiro.
  ⚠ AM-1, BU-1, MZ-1 e homogeneidade: vizinhas da CV-1 com o mês válido; o mês de 0 mm (na estação ou na mediana) não
    entra na razão.
  ⚠ verificação (VV-1): um valor marcado conta como testado quando um teste do item 8 da mesma variável o julgou (na
    precipitação, o diário ou o mensal; nas variáveis do ar, o AA-1).
  ⚠ homogeneidade: a concordância e a média das datas usam o mês (MQ-1); o lado mínimo conta meses válidos (VQ-1);
    a busca segue o d10_etapa2.py; a série de cada combinação perde o ciclo do ano (a média de cada mês do calendário é
    tirada antes do Pettitt e do SNHT, como o d10_etapa2.py l.184; E3 l.187); na XC-1 (E3 l.546), a outra combinação
    tira das candidatas, em cada mês, a vizinha mais próxima da combinação principal, e a seguinte da fila entra, até 5;
    a exclusão das vizinhas com quebra é feita por rodadas até não mudar (no máximo 10).

SEM Earth Engine, sem rede, sem gravar nada. A função não muda a entrada.

[21/12/2026] Versão escalável, escrita pelo "pode" do responsável de 21/12/2026 05:13:09 UTC, item 3, palavras dele:
"escrever e rodar, sem commit, a versão do qc_d39.py que aguente cerca de 22 mil estações, com teste antes, e trazer
a revisão do decisor-sab." Parte da versão do commit 213de8e (SHA-256 51cac0a5…de8c9). Regra 5: nenhum critério,
margem, número, ordem ou leitura ⚠ acima muda; muda só o caminho das contas, e a saída tem de ser a mesma lista de
marcas, na mesma ordem (teste pesquisa/sab_v2/teste_qc_d39_escala.py, escrito antes, que compara com a do 213de8e).
O que muda no caminho:
  - vizinhas: em vez das distâncias de todos os pares (22 mil estações dão 242 milhões de pares), um índice de células
    em 3D (`_indice_vizinhas`) acha só os pares até o maior raio do `regras`; a distância de cada par continua a mesma
    conta (_haversine, com o par (a, b) em a < b) e as candidatas saem na mesma ordem (distância, estação), separadas
    em mesma rede e outras redes; a escolha da CV-1 lê a fila só até completar o máximo (mesmo resultado de escolhe);
  - voltas iterativas (4c-1, AA-1, AM-1): em vez de refazer o país inteiro depois de cada valor reprovado, refaz só o
    que aquele valor pode mudar (a própria série e as estações que a têm como candidata, nos dias, meses do
    calendário ou janelas do rank que ele toca); o maior desvio sai de uma fila de prioridade com o mesmo desempate;
  - rank (RK-1): a janela de 29 dias é montada com numpy (mesma regra de datas, inclusive o 29/2 → 28/2), com cache
    que se apaga a cada mudança da série;
  - zeros falsos: a média dos outros anos do mesmo mês do calendário soma os mesmos valores na mesma ordem;
  - homogeneidade: o resultado de cada estação é guardado entre as rodadas da exclusão e só é refeito quando muda o
    conjunto das suas candidatas excluídas.
[25/12/2026] Mesmas marcas, na mesma ordem, em menos tempo: com as séries em arranjos (qc_volume_d39), a primeira passada do
4c-1 e os grupos do AA-1 são calculados em matrizes; faixas, linha reta, acumulado e totais mensais só percorrem o que precisa.
Com dicionários (qc_d39.qc) o 4c-1 e o AA-1 seguem no laço dia a dia. Nenhuma regra, conta, margem ou classe mudou.
"""
import functools
import heapq
import math
import statistics
from datetime import date, timedelta

import numpy as np

PRECIPITACAO = 'precipitação'
TMAX = 'temperatura máxima do ar'
TMIN = 'temperatura mínima do ar'
UMIDADE = 'umidade relativa do ar'
VENTO = 'velocidade do vento a 2 m'
RADIACAO = 'radiação solar'
EM_RAZAO = (PRECIPITACAO, RADIACAO, VENTO)          # escolha 14: ln da razão; as outras, em diferença

REPROVADO, VERIFICACAO, SEM_DADO, AVISO = 'reprovado', 'verificação', 'sem dado', 'aviso'
AVISO_HOMOGENEIDADE = 'homogeneidade não concluída'                       # [23/12/2026] LA-3


def _vazio(v):
    """[21/12/2026] Ausente: None, float NaN (o vazio de uma tabela do pandas) e o texto '' ou 'nan' (de um CSV lido como
    texto ou de um .astype(str)), sem diferença de maiúsculas e de espaços nas pontas. Só a grafia do ausente; nenhuma
    regra muda (risco do "nan", etapa 5 da varredura de 21/12/2026)."""
    if v is None:
        return True
    if isinstance(v, float):
        return math.isnan(v)
    return isinstance(v, str) and v.strip().lower() in ('', 'nan')


def _data(x):
    return x if isinstance(x, date) else date.fromisoformat(str(x)[:10])


def _mes(d):
    return d.year * 12 + d.month - 1


@functools.lru_cache(maxsize=None)
def _dias_do_mes(t):
    a, m = divmod(t, 12)
    ini = date(a, m + 1, 1)
    fim = date(a + (m + 1) // 12, (m + 1) % 12 + 1, 1)
    return [ini + timedelta(days=i) for i in range((fim - ini).days)]


def _ra(lat, d, gsc):
    """Radiação no topo da atmosfera, FAO-56 eq. 21 (com as eq. 23, 24 e 25), MJ m⁻² d⁻¹."""
    j = d.timetuple().tm_yday
    phi = math.radians(lat)
    dr = 1 + 0.033 * math.cos(2 * math.pi * j / 365)
    dec = 0.409 * math.sin(2 * math.pi * j / 365 - 1.39)
    ws = math.acos(max(-1.0, min(1.0, -math.tan(phi) * math.tan(dec))))
    return 24 * 60 / math.pi * gsc * dr * (ws * math.sin(phi) * math.sin(dec)
                                           + math.cos(phi) * math.cos(dec) * math.sin(ws))


def _haversine(a, b, raio):
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp, dl = p2 - p1, math.radians(b[1] - a[1])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * raio * math.asin(min(1.0, math.sqrt(h)))


class _Desc:
    """Item da fila de prioridade em ordem decrescente de t: o maior t sai primeiro (o max() da versão 213de8e)."""
    __slots__ = ('t', 'x')

    def __init__(self, t, x=None):
        self.t, self.x = t, x

    def __lt__(self, o):
        return self.t > o.t


class _Mais:
    """Conjunto `base` com mais um elemento, sem copiar `base` (para a XC-1)."""
    __slots__ = ('base', 'um')

    def __init__(self, base, um):
        self.base, self.um = base, um

    def __contains__(self, o):
        return o == self.um or o in self.base


_ORD_2000 = date(2000, 1, 1).toordinal()


def _pos_cal(d):
    """Posição do dia no calendário de um ano bissexto (0 a 365); só para achar os dias que uma janela pode tocar."""
    return date(2000, d.month, d.day).toordinal() - _ORD_2000


def _dist_cal(a, b):
    x = abs(a - b)
    return min(x, 366 - x)


def _indice_vizinhas(estacoes, coords, guardadas, raio_max, dist_min, raio_terra):
    """Candidatas de cada estação até raio_max: as mesmas da versão 213de8e (todos os pares), sem a conta de todos os
    pares. Devolve dois dicionários estação -> lista de (distância, estação), em ordem (distância, estação): um só com
    a mesma rede, outro com as outras. Entram as estações a mais de dist_min e até raio_max, fora as guardadas
    (RG-11). `estacoes` tem de vir em ordem (a distância do par é sempre _haversine(a, b) com a < b, como antes)."""
    n = len(estacoes)
    mesma = {s: [] for s in estacoes}
    outra = {s: [] for s in estacoes}
    if n == 0:
        return mesma, outra
    lat = np.radians(np.array([c[0] for c in coords], float))
    lon = np.radians(np.array([c[1] for c in coords], float))
    xyz = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], axis=1)
    ang = min(raio_max / raio_terra, math.pi)
    lado = 2.0 * math.sin(ang / 2.0) * (1.0 + 1e-6) + 1e-9       # corda do raio, com folga (o filtro é o haversine)
    cel = np.floor(xyz / lado).astype(np.int64)
    grupos = {}
    for i in range(n):
        grupos.setdefault((int(cel[i, 0]), int(cel[i, 1]), int(cel[i, 2])), []).append(i)
    grupos = {c: np.array(v, np.int64) for c, v in grupos.items()}
    lado2 = lado * lado
    for (cx, cy, cz), membros in grupos.items():
        perto = [grupos[(cx + a, cy + b, cz + c)] for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1)
                 if (cx + a, cy + b, cz + c) in grupos]
        perto = np.concatenate(perto)
        for i in membros:
            js = perto[perto > i]
            if len(js) == 0:
                continue
            dif = xyz[js] - xyz[i]
            js = js[(dif * dif).sum(axis=1) <= lado2]
            a = estacoes[i]
            for j in js:
                j = int(j)
                b = estacoes[j]
                d = _haversine(coords[i], coords[j], raio_terra)           # i < j  ⇔  a < b
                if dist_min < d <= raio_max:
                    if not guardadas[j]:
                        (mesma if b[0] == a[0] else outra)[a].append((d, b))
                    if not guardadas[i]:
                        (mesma if a[0] == b[0] else outra)[b].append((d, a))
    for s in estacoes:
        mesma[s].sort()
        outra[s].sort()
    return mesma, outra


def _percentil_linear(vs, p):
    vs = sorted(vs)
    h = (len(vs) - 1) * p / 100.0
    lo = int(math.floor(h))
    hi = min(lo + 1, len(vs) - 1)
    return vs[lo] + (h - lo) * (vs[hi] - vs[lo])


# ---------------------------------------------------------------- homogeneidade (leitura do d10_etapa2.py)
def _n_efetivo(y, r1_min, r1_max, ne_min):
    y = np.asarray(y, float)
    if len(y) < 3:
        return float(len(y))
    r1 = np.corrcoef(y[:-1], y[1:])[0, 1]
    r1 = r1_min if not np.isfinite(r1) else min(max(r1, r1_min), r1_max)
    return max(len(y) * (1 - r1) / (1 + r1), float(ne_min))


def _ponto_do_pettitt(y):
    """O ponto candidato: (tamanho do primeiro lado, |U| nele)."""
    s = np.sign(y[:, None] - y[None, :])
    u = np.cumsum(s.sum(axis=1))[:-1]          # = s[:k+1, k+1:].sum(), porque s[:k+1, :k+1] soma 0
    k = int(np.argmax(np.abs(u)))
    return k + 1, abs(u[k])


def _sem_degraus(y, k, min_lado):
    """[24/12/2026] A série sem os degraus candidatos, só para o r1 do Pettitt: dividida no ponto candidato e, cada lado, mais
    uma vez no dele; só se divide se ficarem `min_lado` meses de cada lado; sai a média de cada pedaço. Com o degrau dentro,
    a quebra muito grande sobe o r1, derruba o n efetivo e some."""
    def divide(z, k):
        return [z] if min(k, len(z) - k) < min_lado else [z[:k], z[k:]]
    pedacos = divide(y, k)
    if len(pedacos) == 2:
        pedacos = [x for z in pedacos for x in (divide(z, _ponto_do_pettitt(z)[0]) if len(z) >= 2 * min_lado else [z])]
    return np.concatenate([z - z.mean() for z in pedacos])


def _pettitt(y, hr):
    y = np.asarray(y, float)
    n = len(y)
    k, K = _ponto_do_pettitt(y)
    ne = _n_efetivo(_sem_degraus(y, k, hr['meses_válidos_mínimos_de_cada_lado']),
                    hr['r1_mínimo'], hr['r1_máximo'], hr['n_efetivo_mínimo'])
    ke = K * (ne / n) ** hr['expoente_do_pettitt']
    p = min(1.0, 2 * math.exp(-6 * ke ** 2 / (ne ** 3 + ne ** 2)))
    return k, p


def _snht(y, hr, semente, cache):
    y = np.asarray(y, float)
    n = len(y)
    z = (y - y.mean()) / (y.std(ddof=1) or 1.0)
    cs = np.cumsum(z)
    k = np.arange(1, n)
    T = k * (cs[:-1] / k) ** 2 + (n - k) * ((cs[-1] - cs[:-1]) / (n - k)) ** 2
    kk = int(np.argmax(T))
    ne = _n_efetivo(y, hr['r1_mínimo'], hr['r1_máximo'], hr['n_efetivo_mínimo'])
    ne_i = int(round(ne))
    if ne_i not in cache:                     # SN-1: valor crítico por ruído branco com o n efetivo arredondado
        rng = np.random.default_rng(semente)
        sims = []
        for _ in range(int(hr['simulações_do_snht'])):
            w = rng.standard_normal(ne_i)
            zw = (w - w.mean()) / w.std(ddof=1)
            c = np.cumsum(zw)
            kw = np.arange(1, ne_i)
            sims.append((kw * (c[:-1] / kw) ** 2 + (ne_i - kw) * ((c[-1] - c[:-1]) / (ne_i - kw)) ** 2).max())
        cache[ne_i] = np.array(sims)
    return kk + 1, float((cache[ne_i] >= T[kk]).mean())


def _quebras(serie, hr, semente, cache):
    """VQ-1 e MQ-1: segmentação binária até os níveis do `regras`; quebra onde Pettitt e SNHT têm p < α e concordam
    a ± janela meses; data = média arredondada das duas; ≥ mínimo de meses válidos de cada lado. Devolve meses."""
    alfa, janela = hr['alfa'], hr['concordância_pettitt_snht_meses']
    min_lado, prof = hr['meses_válidos_mínimos_de_cada_lado'], hr['níveis_da_segmentação']
    meses = sorted(serie)
    out = []

    def busca(ms, nivel):
        if nivel > prof or len(ms) < 2 * min_lado:
            return
        y = [serie[m] for m in ms]
        kp, pp = _pettitt(y, hr)
        ks, ps = _snht(y, hr, semente, cache)
        if pp < alfa and ps < alfa and abs(ms[kp] - ms[ks]) <= janela:
            mq = int(round((ms[kp] + ms[ks]) / 2))
            k = next(i for i, m in enumerate(ms) if m >= mq)
            if k < min_lado or len(ms) - k < min_lado:
                return
            out.append(ms[k])
            busca(ms[:k], nivel + 1)
            busca(ms[k:], nivel + 1)
    busca(meses, 1)
    return sorted(out)


def qc(diario, cadastro, regras):
    """Controle de qualidade da emenda 3 do D39 (IT-1, PROTOCOLO_D39 l.547-553).

    Entrada: diario (tabela longa: estação, rede, data, variável, valor, status_ana, horas_com_dado), cadastro
    (estação, rede, latitude, longitude, altitude, UF, região, trocas_de_metadado, guardada e, se houver, 'não_é_vizinha'
    (E4-A, [23/12/2026]): não serve de vizinha de ninguém e é julgada como as outras) e regras (cada número).
    Saída: lista de marcas (estação, variável, data_inicial, data_final, teste, ação, código, marcado_por), uma por dia.
    """
    if hasattr(diario, 'to_dict'):
        diario = diario.to_dict('records')
    if hasattr(cadastro, 'to_dict'):
        cadastro = cadastro.to_dict('records')

    # ---- cadastro e diário
    cad = {(str(e['rede']), str(e['estação'])): e for e in cadastro}
    linhas = {}                                   # (rede, estação, variável) -> {data: linha}
    for lin in diario:
        k = (str(lin['rede']), str(lin['estação']), str(lin['variável']))
        linhas.setdefault(k, {})[_data(lin['data'])] = lin
    val = {k: {d: float(l['valor']) for d, l in ls.items()
               if not _vazio(l['valor'])}                                  # [21/12/2026] _vazio
           for k, ls in linhas.items()}
    return _nucleo(cad, linhas, val, regras, [], set())


def _laco_homogeneidade(ks, confirmadas, finais, rodadas=10):
    """[23/12/2026] O laço do item 9, pela LA-3 (nota datada de 23/12/2026 no fim do PROTOCOLO_D39). `ks`: as séries a
    julgar, (rede, estação, variável); `confirmadas(k, excluídas)`: os meses das quebras confirmadas, com as estações
    excluídas {(rede, estação)} fora das vizinhas. Devolve ({série: mês da quebra que reprova}, [séries com o aviso
    "homogeneidade não concluída"]).
    Duas listas seguidas iguais: reprova como antes. Lista igual à de uma volta anterior que não é a última: para; quem tem
    quebra em todas as voltas que se repetem, com a mesma data (a última quebra, que é a que reprova), é reprovado; quem tem
    só em algumas, ou com data diferente, não perde dia e leva o aviso. [24/12/2026, C1] Fim das voltas sem repetir nem parar: o
    mesmo, contando as `finais` últimas voltas."""
    def decide(voltas):
        reprova, avisa = {}, []
        for k in ks:
            datas = {max(r[k]) if r[k] else None for r in voltas}
            if len(datas) == 1 and None not in datas:
                reprova[k] = datas.pop()
            elif datas != {None}:
                avisa.append(k)
        return reprova, sorted(avisa)
    excl, listas = set(), []
    for _rodada in range(rodadas):
        res = {k: confirmadas(k, excl) for k in ks}                # a própria estação nunca é candidata dela
        novo = {(k[0], k[1]) for k, q in res.items() if q}
        if novo == excl:
            return {k: max(q) for k, q in res.items() if q}, []
        antes = [i for i, (lista, _r) in enumerate(listas) if lista == novo]
        if antes:
            return decide([r for _l, r in listas[antes[-1] + 1:]] + [res])
        listas.append((novo, res))
        excl = novo
    return decide([r for _l, r in listas[-finais:]])


AVISO_SEM_STATUS = 'sem status da ANA'


def conta_sem_status(por_ano):
    """{(rede, estação, variável, ano): dias} → lista do aviso da SB-1, em ordem (também usada pelo qc_volume_d39.py)."""
    return [{'estação': e, 'rede': r, 'variável': v, 'ano': a, 'dias': n, 'aviso': AVISO_SEM_STATUS}
            for (r, e, v, a), n in sorted(por_ano.items()) if n]


def dias_sem_status(diario, regras):
    """[22/12/2026] Aviso da SB-1: quantos dias sem status da ANA, com valor, entram no principal, por estação e por ano.

    Conta o diário que entra no qc(), antes de qualquer teste, e fica fora da lista de marcas (o dia não é suspeito, só não
    foi classificado). Lista vazia quando o `regras` não aceita o dia sem status (a conta de comparação). O código do dia
    sem status vem do regras['status_ana_sem_status']; status ausente (as redes sem status) não conta."""
    sem = regras['status_ana_sem_status']
    if sem not in regras['status_ana_aceitos_no_principal']:
        return []
    if hasattr(diario, 'to_dict'):
        diario = diario.to_dict('records')
    ultima = {}                                   # como no qc(): na data repetida vale a última linha
    for l in diario:
        ultima[(str(l['rede']), str(l['estação']), str(l['variável']), _data(l['data']))] = l
    por_ano = {}
    for (r, e, v, d), l in ultima.items():
        s = l.get('status_ana')
        if not _vazio(s) and s == sem and not _vazio(l['valor']):
            por_ano[(r, e, v, d.year)] = por_ano.get((r, e, v, d.year), 0) + 1
    return conta_sem_status(por_ano)


def _denso(v):
    """({data: valor} de uma série) → (ordinal do 1º dia, arranjo de um lugar por dia, NaN = sem valor). None se vazia."""
    if not len(v):
        return None
    if hasattr(v, 'tem'):                                  # qc_volume_d39.Valores
        a = np.where(np.frombuffer(v.tem, np.uint8) == 1, np.frombuffer(v.v, np.float64), np.nan)
        ha = np.flatnonzero(~np.isnan(a))
        return v.o + int(ha[0]), a[ha[0]:ha[-1] + 1]
    d = np.fromiter((x.toordinal() for x in v), np.int64, len(v))
    o = int(d.min())
    a = np.full(int(d.max()) - o + 1, np.nan)
    a[d - o] = np.fromiter(v.values(), np.float64, len(v))
    return o, a


def _alinha(series, dias):
    """Matriz candidata × dia, NaN onde a candidata não tem valor. `series`: [(o, arranjo)]."""
    x = np.full((len(series), len(dias)), np.nan)
    for i, (o, a) in enumerate(series):
        j = dias - o
        ok = (j >= 0) & (j < len(a))
        x[i, ok] = a[j[ok]]
    return x


def _escolhidas(xm, xo, maximo, minimo):
    """O mesmo que o vizinhas(): até `maximo` da mesma rede com valor no dia, na ordem; se forem menos que `minimo`, completa
    até `maximo` com as de outra rede. Devolve (matriz mesma+outra com NaN nas não escolhidas, quantas por dia)."""
    pm = ~np.isnan(xm)
    sm = pm & (np.cumsum(pm, axis=0, dtype=np.int32) <= maximo)
    n = sm.sum(axis=0)
    po = ~np.isnan(xo)
    so = po & (np.cumsum(po, axis=0, dtype=np.int32) <= (maximo - n)) & (n < minimo)
    return np.concatenate([np.where(sm, xm, np.nan), np.where(so, xo, np.nan)]), n + so.sum(axis=0)


def _arr(v):
    """(ordinais, valores) em ordem de data de uma série em arranjos (Valores); None se for dicionário."""
    if not hasattr(v, 'tem'):
        return None
    onde = np.flatnonzero(np.frombuffer(v.tem, np.uint8))
    return onde + v.o, np.frombuffer(v.v, np.float64)[onde]


def _marca_testados(testado, k, dias):
    s = getattr(testado, 'series', None)
    if s is None:
        testado.update((k, date.fromordinal(d)) for d in dias.tolist())
    else:
        o, b = s[k]
        j = dias - o
        np.frombuffer(b, np.uint8)[j[(j >= 0) & (j < len(b))]] = 1


def _nucleo(cad, linhas, val, regras, marcas, testado):
    """[22/12/2026, item (25)] As contas do QC, separadas da montagem dos dados para o qc_volume_d39.py usar as mesmas linhas
    de código com as séries em arranjos. Nenhuma conta mudou.
      cad     -- {(rede, estação): linha do cadastro};
      linhas  -- {(rede, estação, variável): {data: linha do diário}} (aqui só se leem as datas, 'status_ana' e
                 'horas_com_dado');
      val     -- {(rede, estação, variável): {data: valor}}, só com os valores presentes; perde os que o QC tira;
      marcas  -- onde as marcas entram (append), na ordem; testado -- os (série, data) julgados por um teste do item 8."""
    raio_terra = regras['raio_da_terra_km']
    verif = {}                                    # (série, data) -> teste que marcou
    versao = {}                                   # série -> nº de valores tirados (apaga os caches do rank)

    def marca(k, d, acao, teste, codigo, por=''):
        marcas.append({'estação': k[1], 'variável': k[2], 'data_inicial': d, 'data_final': d, 'teste': teste,
                       'ação': acao, 'código': codigo, 'marcado_por': por})

    def tira(k, d, acao, teste, codigo):
        if d in val.get(k, {}):
            del val[k][d]
            versao[k] = versao.get(k, 0) + 1
            marca(k, d, acao, teste, codigo, verif.get((k, d), '') if teste == 'vizinhas' else '')

    def marca_verificacao(k, d, teste):
        if d in val.get(k, {}) and (k, d) not in verif:
            verif[(k, d)] = teste
            marca(k, d, VERIFICACAO, teste, teste)

    def guardada(st):
        g = cad.get(st, {}).get('guardada')
        return not _vazio(g) and bool(g)                   # [21/12/2026] NaN, '' e 'nan' = não guardada, como None

    def fora_das_vizinhas(st):
        # [23/12/2026] RG-11 (a guardada) ou a marca 'não_é_vizinha' (E4-A, nota de 22/12/2026): não serve de vizinha de
        # ninguém. A marcada, diferente da guardada, é julgada e homogeneizada como as outras.
        m = cad.get(st, {}).get('não_é_vizinha')
        return guardada(st) or (not _vazio(m) and bool(m))

    def coord(st):
        return float(cad[st]['latitude']), float(cad[st]['longitude'])

    # ---- vizinhas (CV-1, escolha 11; RG-11): candidatas por raio, sem as ≤ 1 km, sem as guardadas e sem as marcadas
    rv = regras['vizinhas']
    estacoes = sorted({(k[0], k[1]) for k in linhas if (k[0], k[1]) in cad})
    # [21/12/2026] índice até o maior raio que a função usa (4c-1, CV-1 e MZ-1, com o mesmo "raio or" do viz_mes)
    raio_idx = max(regras['precipitação_diária_contra_vizinhas']['raio_km'], rv['raio_km'],
                   regras['zeros_falsos']['raio_km'] or rv['raio_km'])
    mesma_rede, outra_rede = _indice_vizinhas(estacoes, [coord(s) for s in estacoes],
                                              [fora_das_vizinhas(s) for s in estacoes], raio_idx,
                                              rv['distância_mínima_km'], raio_terra)
    cand_cache = {}

    def distancia(a, b):
        return _haversine(coord(a), coord(b), raio_terra) if a < b else _haversine(coord(b), coord(a), raio_terra)

    def candidatas(st, raio):
        ch = (st, raio)
        if ch not in cand_cache:
            if raio <= raio_idx:
                cand_cache[ch] = [o for _d, o in sorted(mesma_rede[st] + outra_rede[st]) if _d <= raio]
            else:                                 # raio fora do índice: a conta da versão 213de8e, com todos os pares
                cs = [(distancia(st, o), o) for o in estacoes if o != st and not fora_das_vizinhas(o)]
                cand_cache[ch] = [o for _d, o in sorted(cs) if rv['distância_mínima_km'] < _d <= raio]
        return cand_cache[ch]

    def escolhe(st, disponiveis, maximo, minimo):
        mesma = [o for o in disponiveis if o[0] == st[0]][:maximo]
        if len(mesma) < minimo:
            mesma += [o for o in disponiveis if o[0] != st[0]][:maximo - len(mesma)]
        return mesma

    def vizinhas(st, raio, maximo, minimo, tem, sem=()):
        if raio > raio_idx or not isinstance(maximo, int) or maximo < 0:
            disp = [o for o in candidatas(st, raio) if o not in sem and tem(o)]
            return escolhe(st, disp, maximo, minimo)
        # o mesmo que escolhe(st, [o for o in candidatas(st, raio) if o not in sem and tem(o)], maximo, minimo),
        # lendo a fila de cada rede só até completar
        mesma = []
        if maximo > 0:
            for _d, o in mesma_rede[st]:
                if _d > raio:
                    break
                if o in sem or not tem(o):
                    continue
                mesma.append(o)
                if len(mesma) >= maximo:
                    break
        if len(mesma) < minimo:
            falta = maximo - len(mesma)
            if falta > 0:
                for _d, o in outra_rede[st]:
                    if _d > raio:
                        break
                    if o in sem or not tem(o):
                        continue
                    mesma.append(o)
                    falta -= 1
                    if falta <= 0:
                        break
        return mesma

    def reversas(raio):
        """Para cada estação o, as estações que têm o como candidata até `raio` (as que o valor de o pode mudar)."""
        rev = {s: [] for s in estacoes}
        for s in estacoes:
            for lista in (mesma_rede[s], outra_rede[s]):
                for _d, o in lista:
                    if _d > raio:
                        break
                    rev[o].append(s)
        return rev

    series_var = lambda var: sorted(k for k in val if k[2] == var and (k[0], k[1]) in cad)  # noqa: E731

    # ================================================================ (0) horas do dia (MH-1)
    for k, ls in linhas.items():
        for d, l in sorted(ls.items()):
            h = l.get('horas_com_dado')
            if not _vazio(h) and h < regras['horas_mínimas_do_dia']:                    # [21/12/2026] _vazio
                tira(k, d, SEM_DADO, 'horas do dia', 'horas do dia')

    # ================================================================ (1) faixas físicas (item 5)
    rf = regras['faixa']
    for k in sorted(val):
        var = k[2]
        if var not in rf:
            continue
        f = rf[var]
        st = (k[0], k[1])
        a = _arr(val[k])
        if a is None or any('fração' in c for c in f):
            percorre = sorted(val[k])
        else:
            fora = np.zeros(len(a[1]), bool)
            for c, menor in (('reprova_abaixo_de', True), ('reprova_acima_de', False), ('verificação_acima_de', False), ('verificação_abaixo_de', True)):
                if c in f:
                    fora |= (a[1] < f[c]) if menor else (a[1] > f[c])
            percorre = [date.fromordinal(x) for x in a[0][fora].tolist()]
        for d in percorre:
            v = val[k][d]
            reprova, verifica = False, False
            if 'reprova_abaixo_de' in f and v < f['reprova_abaixo_de']:
                reprova = True
            if 'reprova_acima_de' in f and v > f['reprova_acima_de']:
                reprova = True
            if 'verificação_acima_de' in f and v > f['verificação_acima_de']:
                verifica = True
            if 'verificação_abaixo_de' in f and v < f['verificação_abaixo_de']:
                verifica = True
            if any(c in f for c in ('reprova_acima_de_fração_de_Ra', 'verificação_acima_de_fração_de_Rso',
                                    'verificação_abaixo_de_fração_de_Ra')):
                lat = float(cad[st]['latitude'])
                z = float(cad[st]['altitude'])
                ra = _ra(lat, d, regras['Ra_constante_solar_MJ_m2_min'])
                rso = (regras['Rso_coeficiente'] + regras['Rso_por_metro_de_altitude'] * z) * ra
                if 'reprova_acima_de_fração_de_Ra' in f and v > f['reprova_acima_de_fração_de_Ra'] * ra:
                    reprova = True
                if 'verificação_acima_de_fração_de_Rso' in f and v > f['verificação_acima_de_fração_de_Rso'] * rso:
                    verifica = True
                if 'verificação_abaixo_de_fração_de_Ra' in f and v < f['verificação_abaixo_de_fração_de_Ra'] * ra:
                    verifica = True
            if reprova:
                tira(k, d, REPROVADO, 'faixa', 'faixa')
            elif verifica:
                marca_verificacao(k, d, 'faixa')

    # ================================================================ (2) consistência interna (item 6)
    rc = regras['consistência']
    cons = ('consistência interna', 'consistência interna')
    for st in estacoes:
        kx, kn = (st[0], st[1], TMAX), (st[0], st[1], TMIN)
        if kx not in val or kn not in val:
            continue
        X, N = val[kx], val[kn]
        # IG-1: as duas iguais a 0 °C no mesmo dia
        for d in sorted(set(X) & set(N)):
            if X[d] == rc['máxima_e_mínima_iguais_a_C'] and N[d] == rc['máxima_e_mínima_iguais_a_C']:
                tira(kx, d, REPROVADO, *cons)
                tira(kn, d, REPROVADO, *cons)
        # IG-1: ≥ 10 dias no mês com a máxima igual à mínima: todas as do mês reprovadas
        iguais = {}
        for d in sorted(set(X) & set(N)):
            if X[d] == N[d]:
                iguais.setdefault(_mes(d), []).append(d)
        for t, ds in sorted(iguais.items()):
            if len(ds) >= rc['dias_iguais_no_mês_que_reprovam_o_mês']:
                for d in _dias_do_mes(t):
                    tira(kx, d, REPROVADO, *cons)
                    tira(kn, d, REPROVADO, *cons)
        # M-igual: a igualdade que sobrar vai para verificação, fora do teste iterativo
        for d in sorted(set(X) & set(N)):
            if X[d] == N[d]:
                marca_verificacao(kx, d, 'consistência interna')
                marca_verificacao(kn, d, 'consistência interna')
        # teste iterativo (M-3, 4a-2, V-1)
        um = timedelta(days=1)
        while True:
            cont = {}
            for d in X:
                if d in N and N[d] > X[d] + rc['mínima_acima_da_máxima_no_mesmo_dia_tolerância_C']:
                    cont[(kx, d)] = cont.get((kx, d), 0) + 1
                    cont[(kn, d)] = cont.get((kn, d), 0) + 1
                for dd in (d - um, d + um):
                    if dd in N and N[dd] - X[d] > rc['máxima_abaixo_da_mínima_do_dia_vizinho_tolerância_C']:
                        cont[(kx, d)] = cont.get((kx, d), 0) + 1
                        cont[(kn, dd)] = cont.get((kn, dd), 0) + 1
            if not cont:
                break
            mx = max(cont.values())
            for (k, d), c in sorted(cont.items()):
                if c == mx:
                    tira(k, d, REPROVADO, *cons)
        # amplitude defasada (4b-1, AD-1, AF-1)
        lim = rc['amplitude_defasada_C']
        rep = set()
        for d in sorted(X):
            ns = [(d + timedelta(days=i), N[d + timedelta(days=i)]) for i in (-1, 0, 1) if d + timedelta(days=i) in N]
            if ns and X[d] >= max(v for _dd, v in ns) + lim:
                rep.add((kx, d))
                rep |= {(kn, dd) for dd, _v in ns}
        for d in sorted(N):
            xs = [(d + timedelta(days=i), X[d + timedelta(days=i)]) for i in (-1, 0, 1) if d + timedelta(days=i) in X]
            if xs and N[d] <= min(v for _dd, v in xs) - lim:
                rep.add((kn, d))
                rep |= {(kx, dd) for dd, _v in xs}
        for k, d in sorted(rep):
            tira(k, d, REPROVADO, *cons)

    # ================================================================ (3) status da ANA, linha reta, acumulados (item 7)
    aceitos = set(regras['status_ana_aceitos_no_principal'])
    for k, ls in sorted(linhas.items()):
        for d, l in sorted(ls.items()):
            s = l.get('status_ana')
            if not _vazio(s) and s not in aceitos:                                    # [21/12/2026] _vazio
                tira(k, d, SEM_DADO, 'status da ANA', 'status da ANA')
    n_lr = regras['linha_reta_valores_iguais_seguidos']
    for k in sorted(val):
        a = _arr(val[k])
        if a is None:
            seq = [(d, v) for d, v in sorted(val[k].items()) if not (k[2] == PRECIPITACAO and v == 0.0)]
        else:
            ords, ws = a
            if k[2] == PRECIPITACAO:
                ords, ws = ords[ws != 0.0], ws[ws != 0.0]
            cortes = np.concatenate([[0], np.flatnonzero(np.diff(ws) != 0) + 1, [len(ws)]]).astype(np.int64)
            seq = []
            for x, y in zip(cortes[:-1].tolist(), cortes[1:].tolist()):
                if y - x >= n_lr:
                    seq += [(date.fromordinal(int(d)), float(w)) for d, w in zip(ords[x:y], ws[x:y])]
        i = 0
        while i < len(seq):
            j = i
            while j + 1 < len(seq) and seq[j + 1][1] == seq[i][1]:
                j += 1
            if j - i + 1 >= n_lr:
                for d, _v in seq[i:j + 1]:
                    tira(k, d, REPROVADO, 'linha reta', 'linha reta')
            i = j + 1
    ra = regras['acumulado']
    for k in series_var(PRECIPITACAO):
        a = _arr(val[k])
        chuvas = ([v for v in val[k].values() if v > ra['dia_com_precipitação_acima_de_mm']] if a is None
                  else a[1][a[1] > ra['dia_com_precipitação_acima_de_mm']].tolist())
        if len(chuvas) < ra['dias_com_precipitação_mínimo']:
            continue
        p99 = _percentil_linear(chuvas, ra['percentil'])
        presentes = [date.fromordinal(linhas[k].o + linhas[k].tem.find(1))] if a is not None else sorted(linhas[k])
        primeiro = presentes[0]
        for d in (sorted(val[k]) if a is None else [date.fromordinal(x) for x in a[0][a[1] > p99].tolist()]):
            n_aus = ra['dias_ausentes_logo_antes_mínimo']
            antes = [d - timedelta(days=i) for i in range(1, n_aus + 1)]
            if all(a not in linhas[k] for a in antes) and antes[-1] > primeiro and val[k][d] > p99:
                if any(x < antes[-1] for x in presentes):
                    marca_verificacao(k, d, 'acumulado')

    # ================================================================ (4) QC com vizinhas (item 8)
    # ---- precipitação diária, 4c-1 (DZ-1, DB-1, RK-1, VS-1, GL-1, NV-1)
    rp = regras['precipitação_diária_contra_vizinhas']
    meia = rp['janela_do_rank_dias'] // 2
    lim_min = rp['coeficiente_do_ln_mm'] * math.log(100.0) + rp['constante_mm']

    # [21/12/2026] rank com a janela montada em numpy (a mesma regra de datas da versão 213de8e: x entra quando dista
    # até `meia` dias da data do calendário de d em x.year − 1, x.year ou x.year + 1; 29/2 vira 28/2 no ano comum; o
    # valor ≤ 0 não entra), com cache por série que se apaga quando a série perde um valor
    cache_serie, cache_janela = {}, {}

    def _serie_arr(k):
        v_ = versao.get(k, 0)
        e = cache_serie.get(k)
        if e is None or e[0] != v_:
            if len(cache_serie) >= 1024:
                cache_serie.clear()
            n = len(val[k])
            if hasattr(val[k], 'tem'):
                onde = np.flatnonzero(np.frombuffer(val[k].tem, np.uint8))
                ords = (onde + val[k].o).astype(np.int64)
                anos = (ords - date(1970, 1, 1).toordinal()).astype('datetime64[D]').astype('datetime64[Y]').astype(np.int64) + 1970
                ws = np.frombuffer(val[k].v, np.float64)[onde]
            else:
                ords = np.fromiter((x.toordinal() for x in val[k]), np.int64, n)
                anos = np.fromiter((x.year for x in val[k]), np.int64, n)
                ws = np.fromiter(val[k].values(), float, n)
            pos = ~(ws <= 0)
            e = (v_, ords[pos], anos[pos], ws[pos])
            cache_serie[k] = e
        return e

    def janela(k, m, dia):
        e = _serie_arr(k)
        ch = (k, m, dia)
        j = cache_janela.get(ch)
        if j is not None and j[0] == e[0]:
            return j[1]
        _v, ords, anos, ws = e
        if len(ws):
            a0 = int(anos.min()) - 1
            cs = []
            for a in range(a0, int(anos.max()) + 2):
                try:
                    c = date(a, m, dia)
                except ValueError:
                    c = date(a, m, 28)
                cs.append(c.toordinal())
            cs = np.array(cs, np.int64)
            i = anos - a0
            dentro = ((np.abs(ords - cs[i - 1]) <= meia) | (np.abs(ords - cs[i]) <= meia)
                      | (np.abs(ords - cs[i + 1]) <= meia))
            xs = ws[dentro]
        else:
            xs = ws
        if len(cache_janela) >= 4096:
            cache_janela.clear()
        cache_janela[ch] = (e[0], xs)
        return xs

    def rank(k, d, v):
        xs = janela(k, d.month, d.day)
        n = len(xs)
        if v <= 0 or n < rp['valores_mínimos_para_rank']:       # RK-1: o total 0 não tem rank
            return None
        menores = int(np.count_nonzero(xs < v))
        iguais = int(np.count_nonzero(xs == v))
        return 100.0 * (menores + (iguais + 1) / 2.0) / n if iguais else 100.0 * (menores + 0.5) / n

    def chave(st, var):
        return (st[0], st[1], var)

    def avalia_4c(k, d):
        """Um valor no 4c-1, como na volta da versão 213de8e. Devolve (julgado, g acima do limite mínimo, falha)."""
        st = (k[0], k[1])
        t = val[k][d]
        conj = []
        for dd in (d - timedelta(days=1), d, d + timedelta(days=1)):
            nb = vizinhas(st, rp['raio_km'], rp['máximo'], rp['mínimo_por_dia'],
                          lambda o, dd=dd: dd in val.get(chave(o, PRECIPITACAO), {}))
            if len(nb) < rp['mínimo_por_dia']:
                return False, False, None
            conj += [(o, dd, val[chave(o, PRECIPITACAO)][dd]) for o in nb]
        vs = [v for _o, _dd, v in conj]
        g = 0.0 if min(vs) <= t <= max(vs) else min(abs(t - v) for v in vs)
        if g <= lim_min:
            return True, False, None
        limite = rp['constante_mm']
        rt = rank(k, d, t)
        if rt is not None:
            por_dia = {}
            for o, dd, v in conj:
                r = rank(chave(o, PRECIPITACAO), dd, v)
                if r is not None:
                    por_dia.setdefault(dd, []).append(r)
            rv_ = [r for rs in por_dia.values() for r in rs]
            # VS-1: o mínimo de vizinhas com rank em cada um dos 3 dias; senão, o limite fica na constante
            if len(por_dia) == 3 and all(len(rs) >= rp['mínimo_por_dia'] for rs in por_dia.values()):
                lo, hi = min(rv_), max(rv_)
                dr = 0.0 if lo <= rt <= hi else min(abs(rt - lo), abs(rt - hi))
                dr = max(dr, rp['delta_rank_mínimo'])
                limite = rp['coeficiente_do_ln_mm'] * math.log(dr) + rp['constante_mm']
        if g > limite:
            return True, True, (g - limite, g)
        return True, True, None

    # a volta: o maior excesso sai (desempate por g, série e data, como o max() da versão 213de8e); depois de cada
    # valor tirado, só se refaz o que ele pode mudar: na própria série, os dias com g acima do limite mínimo cuja
    # janela do rank pode conter a data; nas estações que a têm como candidata até o raio do 4c-1, os dias d − 1, d e
    # d + 1 (a escolha das vizinhas muda) e os dias com g acima do limite mínimo perto da data no calendário (o rank
    # dela muda). Margem do calendário: meia janela + 4 dias (folga para o 29/2 e a virada do ano).
    ks_p = series_var(PRECIPITACAO)
    kset_p = set(ks_p)
    falha_4c, acima, fila = {}, {k: set() for k in ks_p}, []

    def reavalia_4c(k, d):
        julgado, alto, f = avalia_4c(k, d)
        if julgado:
            testado.add((k, d))
        if alto:
            acima[k].add(d)
        else:
            acima[k].discard(d)
        if f is None:
            falha_4c.pop((k, d), None)
        else:
            falha_4c[(k, d)] = f
            heapq.heappush(fila, _Desc((f[0], f[1], k, d)))

    densos = {}

    def denso_p(o):
        ks_ = chave(o, PRECIPITACAO)
        if ks_ not in densos:
            if len(densos) >= 4096:
                densos.clear()
            densos[ks_] = _denso(val.get(ks_, {}))
        return densos[ks_]

    for k in ks_p:
        if not hasattr(val[k], 'tem'):          # dicionários (qc_d39.qc): o laço dia a dia, com as chaves de quem chamou
            for d in sorted(val[k]):
                reavalia_4c(k, d)
            continue
        proprio = denso_p((k[0], k[1]))
        if proprio is None:
            continue
        o0, a = proprio
        j = np.flatnonzero(~np.isnan(a))
        dias, t = j + o0, a[j]
        listas = []
        for lista in (mesma_rede[(k[0], k[1])], outra_rede[(k[0], k[1])]):
            cs = []
            for _d, o in lista:
                if _d > rp['raio_km']:
                    break
                c = denso_p(o)
                if c is not None and c[0] <= dias[-1] + 1 and c[0] + len(c[1]) - 1 >= dias[0] - 1:
                    cs.append(c)
            listas.append(cs)
        julgado = np.ones(len(dias), bool)
        vmin, vmax = np.full(len(dias), np.inf), np.full(len(dias), -np.inf)
        for passo in (-1, 0, 1):
            x, n = _escolhidas(_alinha(listas[0], dias + passo), _alinha(listas[1], dias + passo),
                               rp['máximo'], rp['mínimo_por_dia'])
            julgado &= n >= rp['mínimo_por_dia']
            if len(x):
                vmin = np.minimum(vmin, np.where(np.isnan(x), np.inf, x).min(axis=0))
                vmax = np.maximum(vmax, np.where(np.isnan(x), -np.inf, x).max(axis=0))
        with np.errstate(invalid='ignore'):
            g = np.where(t > vmax, t - vmax, np.where(t < vmin, vmin - t, 0.0))
        alto = julgado & (g > lim_min)
        _marca_testados(testado, k, dias[julgado & ~alto])
        for d in dias[alto].tolist():
            reavalia_4c(k, date.fromordinal(d))
    densos.clear()
    rev_p = reversas(rp['raio_km'])
    margem_cal = meia + 4
    um_dia = timedelta(days=1)
    tirados_4c = {}                               # [24/12/2026] K1: (série, mês) -> quantos dias saem neste teste
    while True:
        while fila and falha_4c.get((fila[0].t[2], fila[0].t[3])) != (fila[0].t[0], fila[0].t[1]):
            heapq.heappop(fila)
        if not fila:
            break
        _e, _g, k, d = heapq.heappop(fila).t
        tira(k, d, REPROVADO, 'vizinhas', 'vizinhas')
        tirados_4c[(k, _mes(d))] = tirados_4c.get((k, _mes(d)), 0) + 1
        falha_4c.pop((k, d), None)
        acima[k].discard(d)
        pd = _pos_cal(d)
        for x in [x for x in acima[k] if _dist_cal(_pos_cal(x), pd) <= margem_cal]:
            reavalia_4c(k, x)
        for s in rev_p.get((k[0], k[1]), ()):
            ks_ = chave(s, PRECIPITACAO)
            if ks_ not in kset_p:
                continue
            alvo = {x for x in (d - um_dia, d, d + um_dia) if x in val[ks_]}
            alvo |= {x for x in acima[ks_] if _dist_cal(_pos_cal(x), pd) <= margem_cal}
            for x in sorted(alvo):
                reavalia_4c(ks_, x)

    # ---- variáveis do ar diárias, AA-1
    rar = regras['ar_diário']
    # [21/12/2026] cada grupo (série, mês do calendário) do AA-1 depende só dos valores daquele mês do calendário (a
    # mediana do mês, as vizinhas e as anomalias delas nos mesmos dias); depois de cada valor tirado, refaz-se o grupo
    # da série e os das estações que a têm como candidata até o raio da CV-1, no mesmo mês do calendário; o maior
    # desvio sai da fila de prioridade, com o desempate do max() da versão 213de8e (desvio, série, data)
    rev_v = reversas(rv['raio_km'])
    for var in (TMAX, TMIN, UMIDADE, VENTO, RADIACAO):
        ks = series_var(var)
        if not ks:
            continue
        kset = set(ks)
        dias_mes = {k: {} for k in ks}
        for k in ks:
            for d in val[k]:
                dias_mes[k].setdefault(d.month, set()).add(d)
        med = {k: {} for k in ks}

        def atualiza_med(k, m):
            vs = [v for d, v in val[k].items() if d.month == m]        # na ordem da série, como antes
            if vs:
                med[k][m] = statistics.median(vs)
            else:
                med[k].pop(m, None)
        for k in ks:
            pm = {}
            for d, v in val[k].items():
                pm.setdefault(d.month, []).append(v)
            med[k] = {m: statistics.median(vs) for m, vs in pm.items()}

        def anom(k, d):
            return val[k][d] - med[k][d.month]
        versao_grupo, fila = {}, []

        dens, perto = {}, {}

        def denso_v(ks_):
            v_ = versao.get(ks_, 0)
            e = dens.get(ks_)
            if e is None or e[0] != v_:
                e = dens[ks_] = (v_, _denso(val.get(ks_, {})))
            return e[1]

        def listas_de(st):
            if st not in perto:
                out = []
                for lista in (mesma_rede[st], outra_rede[st]):
                    cs = []
                    for _d, o in lista:
                        if _d > rv['raio_km']:
                            break
                        if chave(o, var) in kset:
                            cs.append(chave(o, var))
                    out.append(cs)
                perto[st] = out
            return perto[st]

        def anomalias(chaves, dias, m):
            series_, meds = [], []
            for c in chaves:
                a = denso_v(c)
                if a is not None and m in med[c]:
                    series_.append(a)
                    meds.append(med[c][m])
            return _alinha(series_, dias) - np.array(meds, float).reshape(-1, 1)

        def avalia_grupo(k, m):
            st = (k[0], k[1])
            pior = None
            ds = sorted(dias_mes[k].get(m, ()))
            if not hasattr(val[k], 'tem'):          # dicionários (qc_d39.qc): o laço dia a dia, com as chaves de quem chamou
                gs = []
                for d in ds:
                    nb = vizinhas(st, rv['raio_km'], rv['máximo'], rv['mínimo'],
                                  lambda o, d=d: d in val.get(chave(o, var), {}))
                    if len(nb) < rv['mínimo']:
                        continue
                    dv = anom(k, d) - statistics.median([anom(chave(o, var), d) for o in nb])
                    gs.append((d, dv))
                if len(gs) >= rar['valores_mínimos_no_mês_do_calendário']:
                    md = statistics.median([x for _d, x in gs])
                    mad = statistics.median([abs(x - md) for _d, x in gs])
                    if mad > 0:
                        for d, x in gs:
                            testado.add((k, d))
                            z = abs(x - md) / (rar['fator_do_MAD'] * mad)
                            if z > rar['desvios_robustos'] and (pior is None or (z, k, d) > pior):
                                pior = (z, k, d)
            elif len(ds) >= rar['valores_mínimos_no_mês_do_calendário']:
                dias = np.fromiter((d.toordinal() for d in ds), np.int64, len(ds))
                mesma_, outra_ = listas_de(st)
                x, n = _escolhidas(anomalias(mesma_, dias, m), anomalias(outra_, dias, m), rv['máximo'], rv['mínimo'])
                ok = np.flatnonzero(n >= rv['mínimo'])
                if len(ok) >= rar['valores_mínimos_no_mês_do_calendário']:
                    x = np.sort(x[:, ok], axis=0)                      # NaN no fim
                    c, col = n[ok], np.arange(len(ok))
                    mediana = (x[(c - 1) // 2, col] + x[c // 2, col]) / 2
                    meu = _alinha([denso_v(k)], dias[ok])[0]
                    dv = (meu - med[k][m]) - mediana
                    md = statistics.median(dv.tolist())
                    desvio = np.abs(dv - md)
                    mad = statistics.median(desvio.tolist())
                    if mad > 0:
                        _marca_testados(testado, k, dias[ok])
                        z = desvio / (rar['fator_do_MAD'] * mad)
                        alto = np.flatnonzero(z > rar['desvios_robustos'])
                        if len(alto):
                            maior = z[alto].max()
                            i = alto[z[alto] == maior][-1]
                            pior = (float(maior), k, ds[ok[i]])
            g = (k, m)
            versao_grupo[g] = versao_grupo.get(g, 0) + 1
            if pior is not None:
                heapq.heappush(fila, _Desc(pior, (g, versao_grupo[g])))

        for k in ks:
            for m in sorted(dias_mes[k]):
                avalia_grupo(k, m)
        while True:
            while fila and versao_grupo[fila[0].x[0]] != fila[0].x[1]:
                heapq.heappop(fila)
            if not fila:
                break
            _z, k, d = heapq.heappop(fila).t
            tira(k, d, REPROVADO, 'vizinhas', 'vizinhas')
            m0 = d.month
            dias_mes[k][m0].discard(d)
            atualiza_med(k, m0)
            avalia_grupo(k, m0)
            for s in rev_v.get((k[0], k[1]), ()):
                ks_ = chave(s, var)
                if ks_ in kset and m0 in dias_mes[ks_]:
                    avalia_grupo(ks_, m0)

    # ---- totais mensais da precipitação (mês válido pelo D6: todos os dias presentes e não reprovados)
    def mensais(var=PRECIPITACAO):
        out = {}
        for k in series_var(var):
            a = _arr(val[k])
            if a is None:
                pm = {}
                for d, v in val[k].items():
                    pm.setdefault(_mes(d), []).append(v)
            else:
                meses = (a[0] - date(1970, 1, 1).toordinal()).astype('datetime64[D]').astype('datetime64[M]').astype(np.int64) + 1970 * 12
                ini_ = np.concatenate([[0], np.flatnonzero(np.diff(meses)) + 1]).astype(np.int64) if len(meses) else np.array([], np.int64)
                ws = a[1].tolist()
                pm = {int(meses[x]): ws[x:y] for x, y in zip(ini_.tolist(), ini_[1:].tolist() + [len(ws)])}
            for t, vs in pm.items():
                n = len(_dias_do_mes(t))
                if var == PRECIPITACAO:
                    if len(vs) == n:
                        out.setdefault(k, {})[t] = sum(vs)
                elif len(vs) >= regras['mês_válido_dias_mínimos_variáveis_do_ar']:
                    out.setdefault(k, {})[t] = sum(vs) / len(vs)
        return out

    def viz_mes(st, t, tot, var=PRECIPITACAO, sem=(), raio=None):
        return vizinhas(st, raio or rv['raio_km'], rv['máximo'], rv['mínimo'],
                        lambda o: t in tot.get(chave(o, var), {}), sem)

    # ---- unidades trocadas, BU-1 (o trecho vai para verificação)
    ru = regras['unidades_trocadas']
    tot = mensais()
    for k in sorted(tot):
        st = (k[0], k[1])
        faixa_mes = {}
        for t in sorted(tot[k]):
            nb = viz_mes(st, t, tot)
            if len(nb) < rv['mínimo'] or tot[k][t] == 0:
                continue
            md = statistics.median([tot[chave(o, PRECIPITACAO)][t] for o in nb])
            if md == 0:
                continue
            r = tot[k][t] / md
            for c in ru['razões_centrais']:
                if c / ru['fator_de_tolerância'] <= r <= c * ru['fator_de_tolerância']:
                    faixa_mes[t] = c
                    break
        corrida = []
        for t in sorted(faixa_mes) + [None]:
            if corrida and (t is None or t != corrida[-1] + 1 or faixa_mes[t] != faixa_mes[corrida[-1]]):
                if len(corrida) >= ru['meses_seguidos']:
                    for tt in corrida:
                        for d in _dias_do_mes(tt):
                            marca_verificacao(k, d, 'unidades trocadas')
                corrida = []
            if t is not None:
                corrida.append(t)

    # ---- precipitação mensal, AM-1 (iterativo por mês)
    lim_ln, seco = regras['mensal_limite_do_ln'], regras['mensal_seco']
    # [21/12/2026] os totais são calculados uma vez; o mês reprovado sai dos totais (é o que o mensais() de cada volta
    # da versão 213de8e dava, porque os outros meses não mudam); depois de cada mês tirado, refaz-se o mesmo mês nas
    # estações que têm a série como candidata até o raio da CV-1; o maior desvio sai da fila de prioridade, com o
    # desempate do max() da versão 213de8e (desvio, série, mês)
    tot = mensais()
    falha_m, fila = {}, []

    def avalia_mes(k, t):
        falha_m.pop((k, t), None)
        v = tot[k][t]
        if v == 0:
            return
        st = (k[0], k[1])
        nb = viz_mes(st, t, tot)
        if len(nb) < rv['mínimo']:
            return
        md = statistics.median([tot[chave(o, PRECIPITACAO)][t] for o in nb])
        if md <= 0:
            return
        # [24/12/2026] B1: no mês seco (mediana das vizinhas abaixo do limite), só é julgado o mês que passa também do
        # excesso mínimo; o outro conta como não julgado. O arredondamento tira o resto da soma em ponto flutuante
        if round(md, 6) < seco['mediana_das_vizinhas_mm'] and round(v - md, 6) < seco['excesso_mínimo_mm']:
            return
        _marca_testados(testado, k, np.arange(date(t // 12, t % 12 + 1, 1).toordinal(), date(t // 12, t % 12 + 1, 1).toordinal() + len(_dias_do_mes(t))))
        dev = abs(math.log(v / md))
        if dev > lim_ln:
            falha_m[(k, t)] = dev
            heapq.heappush(fila, _Desc((dev, k, t)))

    for k in sorted(tot):
        for t in list(tot[k]):
            avalia_mes(k, t)
    while True:
        while fila and falha_m.get((fila[0].t[1], fila[0].t[2])) != fila[0].t[0]:
            heapq.heappop(fila)
        if not fila:
            break
        _dev, k, t = heapq.heappop(fila).t
        for d in _dias_do_mes(t):
            tira(k, d, REPROVADO, 'vizinhas', 'vizinhas')
        del tot[k][t]
        falha_m.pop((k, t), None)
        for s in rev_v.get((k[0], k[1]), ()):
            ks_ = chave(s, PRECIPITACAO)
            if t in tot.get(ks_, {}):
                avalia_mes(ks_, t)

    # [24/12/2026] K1: o mês completo antes do teste diário, que perdeu dias nele, é comparado uma vez com as vizinhas de mês completo, só nos
    # dias que sobraram, pela mesma regra; os dias comparados contam como julgados
    for k, t in sorted(tirados_4c):
        dias = [d for d in _dias_do_mes(t) if d in val[k]]
        if not dias or len(dias) + tirados_4c[(k, t)] != len(_dias_do_mes(t)):
            continue
        nb = viz_mes((k[0], k[1]), t, tot)
        if len(nb) < rv['mínimo']:
            continue
        v = sum(val[k][d] for d in dias)
        md = statistics.median([sum(val[chave(o, PRECIPITACAO)][d] for d in dias) for o in nb])
        if v <= 0 or md <= 0 or (round(md, 6) < seco['mediana_das_vizinhas_mm'] and round(v - md, 6) < seco['excesso_mínimo_mm']):
            continue
        for d in dias:
            testado.add((k, d))
        if abs(math.log(v / md)) > lim_ln:
            for d in dias:
                tira(k, d, REPROVADO, 'vizinhas', 'vizinhas')

    # ---- zeros falsos, MZ-1 (o mês vira "sem dado")
    rz = regras['zeros_falsos']
    tot = mensais()
    zerar = []
    for k in sorted(tot):
        st = (k[0], k[1])
        por_cal = {}                              # [21/12/2026] mês do calendário -> (mês, total), na ordem de tot[k]
        for tt, x in tot[k].items():
            por_cal.setdefault(tt % 12, []).append((tt, x))
        for t, v in sorted(tot[k].items()):
            if v != 0:
                continue
            outros = [x for tt, x in por_cal[t % 12] if tt != t]
            if len(outros) < rz['anos_válidos_mínimo'] or sum(outros) / len(outros) < rz['média_do_mês_da_estação_mínima_mm']:
                continue
            nb = viz_mes(st, t, tot, raio=rz['raio_km'])
            fortes = [o for o in nb if tot[chave(o, PRECIPITACAO)][t] >= rz['soma_mínima_de_cada_vizinha_mm']]
            if len(fortes) >= rz['vizinhas_mínimo']:
                zerar.append((k, t))
    for k, t in zerar:
        for d in _dias_do_mes(t):
            tira(k, d, SEM_DADO, 'zeros falsos', 'zeros falsos')

    # ---- VV-1: o marcado que nenhum teste do item 8 julgou fica, com o aviso "não verificado"
    for (k, d), teste in sorted(verif.items()):
        if d in val.get(k, {}) and (k, d) not in testado:
            marca(k, d, AVISO, 'não verificado', teste)

    # ================================================================ (5) homogeneidade (item 9)
    hr = regras['homogeneidade']
    cache = {}
    for var in (PRECIPITACAO, TMAX, TMIN, UMIDADE, VENTO, RADIACAO):
        tot = mensais(var)
        ks = [k for k in sorted(tot) if not guardada((k[0], k[1]))]       # HG-1: a guardada não é homogeneizada
        if not ks:
            continue

        def serie_ref(k, excl, combinacao):
            st = (k[0], k[1])
            s = {}
            # [21/12/2026] a mesma escolha de antes (escolhe sobre as candidatas fora de excl com o mês válido), lida
            # pela fila só até completar; a distância da XC-1 é a mesma do índice
            dist_st = None
            for t, v in tot[k].items():
                def tem(o, t=t):
                    return t in tot.get(chave(o, var), {})
                nb = vizinhas(st, rv['raio_km'], hr['vizinhas_máximo'], rv['mínimo'], tem, excl)
                if combinacao == 2 and nb:
                    # XC-1: sem a vizinha mais próxima da combinação principal; a seguinte da fila entra
                    if dist_st is None:
                        dist_st = {o: _d for _d, o in mesma_rede[st] + outra_rede[st]}
                    perto = min(nb, key=lambda o: (dist_st[o] if o in dist_st else distancia(st, o), o))
                    nb = vizinhas(st, rv['raio_km'], hr['vizinhas_máximo'], rv['mínimo'], tem, _Mais(excl, perto))
                if len(nb) < rv['mínimo']:
                    continue
                ref = statistics.median([tot[chave(o, var)][t] for o in nb])
                if var in EM_RAZAO:
                    if v <= 0 or ref <= 0:                                # ZR-1
                        continue
                    if var == PRECIPITACAO and round(ref, 6) < regras['mensal_seco']['mediana_das_vizinhas_mm']:
                        continue                                          # [24/12/2026] B1: o mês seco não entra na série
                    s[t] = math.log(v / ref)
                else:
                    s[t] = v - ref
            # sem o ciclo do ano (E3 l.187; d10_etapa2.py l.184): tira a média de cada mês do calendário
            por_mes = {}
            for t, x in s.items():
                por_mes.setdefault(t % 12, []).append(x)
            media = {m: sum(xs) / len(xs) for m, xs in por_mes.items()}
            return {t: x - media[t % 12] for t, x in s.items()}

        def confirmadas(k, excl):
            q1 = _quebras(serie_ref(k, excl, 1), hr, regras['semente'], cache)
            if not q1:
                return []
            q2 = _quebras(serie_ref(k, excl, 2), hr, regras['semente'], cache)
            tm = cad[(k[0], k[1])].get('trocas_de_metadado')                               # [21/12/2026] _vazio
            trocas = [_mes(_data(x[0] if isinstance(x, (tuple, list)) else x))
                      for x in ([] if _vazio(tm) else tm or [])]
            w = hr['confirmação_meses']
            return [q for q in q1 if any(abs(q - o) <= w for o in q2) or any(abs(q - o) <= w for o in trocas)]

        # [21/12/2026] o resultado de cada estação só depende de quais das suas candidatas (até o raio da CV-1) estão
        # excluídas; fica guardado entre as rodadas e só é refeito quando esse conjunto muda
        cand_hom, ja = {}, {}

        def confirmadas_guardado(k, excl):
            st = (k[0], k[1])
            if st not in cand_hom:
                cand_hom[st] = candidatas(st, rv['raio_km'])
            ch = (k, frozenset(o for o in cand_hom[st] if o in excl))
            if ch not in ja:
                ja[ch] = confirmadas(k, excl)
            return ja[ch]

        reprova, avisa = _laco_homogeneidade(ks, confirmadas_guardado, hr['voltas_finais'])
        for k, q in sorted(reprova.items()):
            ini = _dias_do_mes(q)[0]
            for d in sorted(val[k]):
                if d < ini:
                    tira(k, d, REPROVADO, 'homogeneidade', 'homogeneidade')
        for k in avisa:                                   # [23/12/2026] LA-3: aviso sobre a série, sem tirar dia
            if val.get(k):
                marcas.append({'estação': k[1], 'variável': k[2], 'data_inicial': min(val[k]), 'data_final': max(val[k]),
                               'teste': 'homogeneidade', 'ação': AVISO, 'código': AVISO_HOMOGENEIDADE, 'marcado_por': ''})

    return marcas
