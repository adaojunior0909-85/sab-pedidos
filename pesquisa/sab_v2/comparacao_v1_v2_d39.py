"""Comparação SAB_V1 × SAB_V2 nas 16 bandas (linha 10a da lista única): pesquisa/PROTOCOLO_COMPARACAO_V1_V2.md (nº 438, com a nota
do nº 445). Só as contas. Não lê o Earth Engine nem a rede: quem chama entrega os dados já lidos; a leitura dos dois produtos e das
medidas tem passo e "pode" próprios.

[25/12/2026] Item 9 do bloco do responsável (25/12/2026, 13:32:30 UTC). Escrito depois do teste
pesquisa/sab_v2/teste_comparacao_v1_v2_d39.py (diferença plantada, diferença zero e buraco de dados, §8).

Parte A (§3): `Acumulador(região, clima, u2_do_brdwgd_no_sul)` recebe os meses um a um (`junta(datas, v1, v2)`, {banda: dias × pixels,
NaN = sem valor}) e `linhas()` dá, por banda e recorte: média, diferença média, diferença absoluta média, correlação diária,
percentis 5 e 95, tendência por década, valores fora dos limites físicos, pares e excluídos.
Parte B (§4 e §5): `parte_b(variável, unidades)` para o escoamento total (vazão), a evapotranspiração real (balanço) e a umidade
volumétrica do solo de 0 a 5 cm (SMAP L3). Cada unidade: {'lat', 'lon', 'região', 'clima', 'datas' (ordinal), 'obs', 'v1', 'v2',
opcionais 'ajuste_r2a' e 'obs_leitura' {nome: série}}; escoamento em totais mensais (mm), evapotranspiração em totais por ano
hidrológico (mm), umidade diária (m³ m⁻³). Classes do D38 §1.1 (d38.classificar), intervalo por blocos de 2° com 2.000 sorteios e
semente 20261206, Holm por variável × período × métrica nos 11 estratos. As 8 bandas da grade própria não passam aqui: vale o quadro
final do D39. O quadro informa; quem decide é o responsável (§6).

Leituras declaradas (⚠, para a revisão; nenhuma muda margem, classe ou período do protocolo):
  ⚠ recortes da parte A: os 11 estratos com todos os anos e as 7 décadas no Brasil (sem cruzar década com região ou clima);
  ⚠ dia e pixel que faltam em um dos dois saem dos dois e são contados; onde faltam nos dois, não se contam;
  ⚠ a correlação diária do recorte é a mediana das correlações por pixel (todos os dias pareados); só nos 11 estratos;
  ⚠ os percentis saem de um histograma no passo da banda do V2 (decodificacao_v2.TABELA), pelo posto mais próximo; o valor fora da
    faixa do tipo cai na ponta;
  ⚠ a tendência é a reta pelos valores médios anuais do recorte (média de todos os pixels-dia do ano), por década; não sai nas
    décadas;
  ⚠ parte B: não há mínimo de dados por unidade (o protocolo não fixa); o período é cortado pelo ano civil da data que quem chama
    entrega, inclusive no ano hidrológico (o protocolo não diz qual ano o rotula);
  ⚠ limites físicos: os da conferência da montagem (montagem_v2.fora_dos_limites), com as relações entre bandas e a folga de meio passo
    ([26/12/2026] decisão 3 do responsável, nº 491; antes, faixas próprias, mais largas);
  ⚠ parte B: o par é o dia (mês ou ano) com os três valores; o valor da linha é a mediana do valor por unidade (como no D38); sem
    coordenada, o bloco é a própria unidade, e a linha diz quantas; o |viés| na unidade e o KGE saem ao lado, só leitura.
"""
import csv
import hashlib
import os
from datetime import date

import numpy as np

import d38_fase2_comum as FC
from decodificacao_v2 import TABELA
from montagem_v2 import fora_dos_limites

SEMENTE = 20261206                                                  # §5 (D37)
BANDAS = tuple(TABELA)
NOMES = {'pr': 'precipitação', 'mrros': 'escoamento superficial', 'mrrob': 'escoamento subsuperficial',
         'tasmax': 'temperatura máxima do ar', 'tasmin': 'temperatura mínima do ar', 'tsl': 'temperatura do solo',
         'ts': 'temperatura da superfície', 'hurs': 'umidade relativa do ar', 'u2': 'velocidade do vento a 2 m',
         'rsds': 'radiação solar', 'vpd': 'déficit de pressão de vapor', 'eto': 'evapotranspiração de referência',
         'evspsbl': 'evapotranspiração real', 'tran': 'transpiração', 'sm05': 'umidade volumétrica do solo de 0 a 5 cm',
         'sm100': 'umidade volumétrica do solo de 0 a 100 cm'}
UNIDADES = {b: {'degC': '°C', 'mm d-1': 'mm/dia', 'm s-1': 'm/s', 'MJ m-2 d-1': 'MJ/m²/dia', 'm3 m-3': 'm³/m³'}.get(
    TABELA[b]['units'], TABELA[b]['units']) for b in BANDAS}
REGIOES, CLIMAS = FC.REGIOES, FC.CLIMAS
SEM_VERDADE = ('mrros', 'mrrob', 'tran', 'sm100', 'tsl', 'ts')          # §4: só a parte A
DECADAS = ['1961–1970', '1971–1980', '1981–1990', '1991–2000', '2001–2010', '2011–2020', '2021–2025']
AVISO_VENTO = 'no Sul o vento do BR-DWGD tem degraus em outubro de 1969 e janeiro de 2006, que não são do clima'
COLUNAS_A = ('banda', 'variável', 'unidade', 'recorte', 'medida', 'valor_v1', 'valor_v2', 'diferença', 'diferença_%', 'n', 'aviso')


def _pct(dif, base):
    return 100 * dif / abs(base) if base else ''


class Acumulador:
    def __init__(self, regiao, clima, u2_do_brdwgd_no_sul):
        regiao, clima = np.asarray(regiao).astype(str), np.asarray(clima).astype(str)
        if regiao.ndim != 1 or clima.shape != regiao.shape:
            raise ValueError('região e clima: um rótulo por pixel, do mesmo tamanho')
        if set(regiao.tolist()) - set(REGIOES) or set(clima.tolist()) - set(CLIMAS):
            raise ValueError('região ou clima fora da lista')
        if not isinstance(u2_do_brdwgd_no_sul, bool):
            raise ValueError('u2_do_brdwgd_no_sul: diga True ou False (nº 445)')
        self.aviso_sul, self.n = u2_do_brdwgd_no_sul, len(regiao)
        self.quem = hashlib.sha256(repr((u2_do_brdwgd_no_sul, regiao.tolist(), clima.tolist())).encode()).hexdigest()
        self.nomes = ['Brasil'] + REGIOES + CLIMAS
        self.mascaras = [np.ones(self.n, bool)] + [regiao == r for r in REGIOES] + [clima == c for c in CLIMAS]
        nr = len(self.nomes) + len(DECADAS)
        self.soma = {b: np.zeros((nr, 8)) for b in BANDAS}          # v1, v2, dif, |dif|, pares, excluídos, fora v1, fora v2
        self.hist = {b: np.zeros((2, nr, 65536), np.int64) for b in BANDAS}
        self.pixel = {b: np.zeros((6, self.n)) for b in BANDAS}     # n, x, y, xx, yy, xy
        self.anos = {b: {} for b in BANDAS}                         # ano → (11 × [v1, v2, n])
        self.dias = set()

    def junta(self, datas, v1, v2):
        datas = np.asarray(datas, int)
        for nome, x in (('v1', v1), ('v2', v2)):
            faltam = [b for b in BANDAS if b not in x]
            if faltam:
                raise ValueError(f'{nome}: falta a banda {faltam}')
            for b in BANDAS:
                if np.shape(x[b]) != (len(datas), self.n):
                    raise ValueError(f'{nome}: banda {b} na forma {np.shape(x[b])}, esperada {(len(datas), self.n)}')
        if self.dias & set(datas.tolist()) or len(set(datas.tolist())) != len(datas):
            raise ValueError('dia repetido')
        ano = np.array([date.fromordinal(int(d)).year for d in datas])
        if ano.min() < 1961 or ano.max() > 2025:
            raise ValueError('a comparação é de 1961 a 2025')
        dec = np.minimum((ano - 1961) // 10, len(DECADAS) - 1)
        # [26/12/2026, nº 491] os mesmos limites físicos da conferência da montagem, com as relações entre bandas
        ruins = [fora_dos_limites({b: np.asarray(v[b], float) for b in BANDAS}) for v in (v1, v2)]
        for b in BANDAS:
            x, y = np.asarray(v1[b], float), np.asarray(v2[b], float)
            fx, fy = np.isfinite(x), np.isfinite(y)
            ok, um = fx & fy, fx ^ fy
            x0, y0 = np.where(ok, x, 0.0), np.where(ok, y, 0.0)
            d = y0 - x0
            fora = [ruins[k][b][0] & ok for k in (0, 1)]
            t = TABELA[b]
            meio = 32768 if t['tipo'] == 'int16' else 0
            caixas = [np.clip(np.floor((z - t['desloc']) / t['escala'] + 0.5).astype(np.int64) + meio, 0, 65535) for z in (x0, y0)]
            quadros = (x0, y0, d, np.abs(d), ok, um, fora[0], fora[1])
            por_dia_pixel = [(slice(None), m) for m in self.mascaras] + [(dec == k, slice(None)) for k in range(len(DECADAS))]
            for r, (linhas, cols) in enumerate(por_dia_pixel):
                if isinstance(linhas, np.ndarray) and not linhas.any():
                    continue
                self.soma[b][r] += [q[linhas][:, cols].sum() for q in quadros]
                m = ok[linhas][:, cols]
                for k in range(2):
                    self.hist[b][k, r] += np.bincount(caixas[k][linhas][:, cols][m], minlength=65536)
            for i, z in enumerate((ok, x0, y0, x0 * x0, y0 * y0, x0 * y0)):
                self.pixel[b][i] += z.sum(axis=0)
            for a in np.unique(ano).tolist():
                q = self.anos[b].setdefault(a, np.zeros((len(self.nomes), 3)))
                linhas = ano == a
                for r, m in enumerate(self.mascaras):
                    q[r] += [x0[linhas][:, m].sum(), y0[linhas][:, m].sum(), ok[linhas][:, m].sum()]
        self.dias |= set(datas.tolist())

    def estado(self):
        """[27/12/2026] Tudo o que foi somado, para guardar e juntar com `soma_estado`; do histograma, só as caixas com valor."""
        return {'quem': self.quem, 'soma': self.soma, 'pixel': self.pixel, 'anos': self.anos, 'dias': sorted(self.dias),
                'hist': {b: (np.flatnonzero(h), h[h != 0]) for b, h in self.hist.items()}}

    def soma_estado(self, e):
        """Soma o `estado` de outros dias dos mesmos pixels. As contagens são exatas; as somas, iguais às da conta de uma vez só a menos do arredondamento."""
        if e['quem'] != self.quem:
            raise ValueError('comparação em blocos: outros pixels, outra região, outro clima ou outro aviso do Sul')
        if self.dias & set(e['dias']):
            raise ValueError('dia repetido')
        for b in BANDAS:
            self.soma[b] += e['soma'][b]
            self.pixel[b] += e['pixel'][b]
            onde, n = e['hist'][b]
            self.hist[b].reshape(-1)[onde] += n
            for a, q in e['anos'][b].items():
                self.anos[b][a] = self.anos[b][a] + q if a in self.anos[b] else q.copy()
        self.dias |= set(e['dias'])

    def _percentil(self, b, k, r, q):
        h = self.hist[b][k, r]
        c = np.cumsum(h)
        t = TABELA[b]
        i = int(np.searchsorted(c, max(1, int(np.ceil(q * c[-1])))))
        return (i - (32768 if t['tipo'] == 'int16' else 0)) * t['escala'] + t['desloc']

    def _correlacao(self, b, m):
        n, x, y, xx, yy, xy = self.pixel[b][:, m]
        with np.errstate(invalid='ignore', divide='ignore'):
            vx, vy = xx - x * x / n, yy - y * y / n
            r = (xy - x * y / n) / np.sqrt(vx * vy)
        r = r[(n >= 3) & (vx > 1e-9) & (vy > 1e-9) & np.isfinite(r)]
        return float(np.median(np.clip(r, -1, 1))) if len(r) else ''

    def linhas(self):
        out = []
        for b in BANDAS:
            for r, recorte in enumerate(self.nomes + DECADAS):
                s1, s2, sd, sa, n, um, f1, f2 = self.soma[b][r]
                espacial = r < len(self.nomes)

                def linha(medida, v1='', v2='', dif='', pct='', quantos=None, aviso='', unidade=UNIDADES[b]):
                    out.append(dict(zip(COLUNAS_A, (b, NOMES[b], unidade, recorte, medida, v1, v2, dif, pct,
                                                    int(n if quantos is None else quantos),
                                                    aviso or ('sem verdade independente' if b in SEM_VERDADE else '')))))
                linha('pares', unidade='pixels-dia')
                linha('excluídos por falta em um dos dois', quantos=um, unidade='pixels-dia')
                if not n:
                    continue
                m1, m2 = s1 / n, s2 / n
                linha('média', m1, m2, m2 - m1, _pct(m2 - m1, m1))
                linha('diferença média', dif=sd / n, pct=_pct(sd / n, m1))
                linha('diferença absoluta média', dif=sa / n, pct=_pct(sa / n, m1))
                for q in (5, 95):
                    p1, p2 = (self._percentil(b, k, r, q / 100) for k in (0, 1))
                    linha(f'percentil {q}', p1, p2, p2 - p1, _pct(p2 - p1, p1))
                linha('valores fora dos limites físicos', int(f1), int(f2), int(f2 - f1), unidade='pixels-dia')
                if not espacial:
                    continue
                linha('correlação diária', dif=self._correlacao(b, self.mascaras[r]), unidade='')
                anos = sorted(a for a, q in self.anos[b].items() if q[r, 2] > 0)
                if len(anos) >= 2:
                    t1, t2 = (10 * float(np.polyfit(anos, [self.anos[b][a][r, k] / self.anos[b][a][r, 2] for a in anos], 1)[0])
                              for k in (0, 1))
                    linha('tendência por década', t1, t2, t2 - t1, _pct(t2 - t1, t1), unidade=UNIDADES[b] + ' por década',
                          aviso=AVISO_VENTO if self.aviso_sul and recorte == 'Sul' and b in ('u2', 'eto') else '')
        return out


# ---------------------------------------------------------------- parte B
MEDIDAS_B = {'escoamento total': ('|viés| %', ('1961–1979', '1981–2018', '2019–2025'), 'mm/mês'),
             'evapotranspiração real': ('|viés| %', ('1961–1979', '1981–2018', '2020–2025'), 'mm/ano'),
             'umidade volumétrica do solo 0–5 cm': ('|viés| (unidade)', ('2015–2025',), 'm³/m³')}
COLUNAS_B = ('variável', 'período', 'métrica', 'unidade', 'recorte', 'análise', 'valor_v1', 'valor_v2', 'diferença', 'diferença_%',
             'ic95_baixo', 'ic95_alto', 'p_holm', 'n', 'blocos', 'sem_coordenada', 'classe', 'aviso')


def _metrica(nome, sim, obs):
    """Valor da métrica numa unidade, ou NaN."""
    if len(obs) < 1:
        return np.nan
    if nome == '|viés| %':
        return 100 * abs(sim.sum() - obs.sum()) / obs.sum() if obs.sum() > 0 else np.nan
    if nome == '|viés| (unidade)':
        return abs(float(np.mean(sim - obs)))
    if len(obs) < 3 or np.std(obs) == 0 or np.std(sim) == 0 or obs.mean() == 0:
        return np.nan
    r = np.corrcoef(sim, obs)[0, 1]
    return 1 - np.sqrt((r - 1) ** 2 + (np.std(sim) / np.std(obs) - 1) ** 2 + (sim.mean() / obs.mean() - 1) ** 2)      # KGE


def _par_de_valores(u, periodo, metrica, obs):
    a0, a1 = (int(x) for x in periodo.split('–'))
    datas = np.asarray(u['datas'], int)
    anos = np.array([date.fromordinal(int(d)).year for d in datas])
    v1, v2, o = (np.asarray(x, float) for x in (u['v1'], u['v2'], obs))
    if not datas.shape == v1.shape == v2.shape == o.shape:
        raise ValueError(f"unidade {u.get('id')}: datas, obs, v1 e v2 têm de ter o mesmo tamanho")
    ok = (anos >= a0) & (anos <= a1) & np.isfinite(v1) & np.isfinite(v2) & np.isfinite(o)
    return _metrica(metrica, v1[ok], o[ok]), _metrica(metrica, v2[ok], o[ok])


def parte_b(variavel, unidades):
    """As linhas do §4 e do §5 para uma variável (ver o texto do módulo)."""
    if variavel not in MEDIDAS_B:
        raise ValueError(f'{variavel}: sem medida para comparar (só a parte A), ou o nome não é o do dicionário: {sorted(MEDIDAS_B)}')
    principal, periodos, un = MEDIDAS_B[variavel]
    ajuste = [bool(u.get('ajuste_r2a')) and variavel == 'escoamento total' for u in unidades]
    fora = [u for u, a in zip(unidades, ajuste) if not a]
    grupos = [('decide', fora, principal, None)]
    if principal == '|viés| %':
        grupos.append(('só leitura', fora, '|viés| (unidade)', None))
    if variavel == 'escoamento total':
        grupos.append(('só leitura', fora, 'KGE', None))
        do_ajuste = [u for u, a in zip(unidades, ajuste) if a]
        if do_ajuste:
            grupos.append(('só leitura (bacias de ajuste do R2A)', do_ajuste, principal, None))
    for nome in sorted({n for u in unidades for n in u.get('obs_leitura', {})}):
        grupos.append((f'só leitura ({nome})', [u for u in fora if nome in u.get('obs_leitura', {})], principal, nome))
    out = []
    for periodo in periodos:
        for analise, us, metrica, outra in grupos:
            vals = [_par_de_valores(u, periodo, metrica, u['obs'] if outra is None else u['obs_leitura'][outra]) for u in us]
            a, b = np.array([v[0] for v in vals], float), np.array([v[1] for v in vals], float)
            sem = np.array([u.get('lat') is None or u.get('lon') is None for u in us], bool)
            blocos = FC.blocos_de([0 if s else u['lat'] for u, s in zip(us, sem)], [0 if s else u['lon'] for u, s in zip(us, sem)])
            blocos = np.where(sem, 10_000_000 + np.arange(len(us)), blocos)
            regiao, clima = np.array([u['região'] for u in us]), np.array([u['clima'] for u in us])
            L = []
            for estrato, valor in FC.ESTRATOS:
                m = np.ones(len(us), bool) if estrato == 'Brasil' else (regiao if estrato == 'região' else clima) == valor
                r = FC.ic_blocos(a[m], b[m], blocos[m], semente=SEMENTE)
                usados = m & np.isfinite(a) & np.isfinite(b)
                L.append((valor, r, int((sem & usados).sum()), estrato))
            ph = FC.holm([r['p'] if r['n'] else 1.0 for _v, r, _s, _e in L])
            for (valor, r, sc, estrato), p in zip(L, ph):
                classe = FC.D38.classificar(metrica, r['atual'], r['mud'], r['lo'], r['hi'], r['n'], p_holm=float(p)) if r['n'] else 'sem dado'
                if metrica == '|viés| (unidade)' and principal != metrica:
                    classe = ''                                     # só leitura em mm: o protocolo não fixa margem em mm
                aviso = ''
                if r['n'] < FC.D38.N_MIN and estrato != 'Brasil':                                                    # §5
                    aviso = f'menos de {FC.D38.N_MIN} unidades: segue ' + ('a classe de clima de cada pixel' if estrato == 'região' else 'o Brasil')
                unid = '%' if metrica.endswith('%') else ('' if metrica == 'KGE' else un)
                vazio = not r['n']
                out.append(dict(zip(COLUNAS_B, (variavel, periodo, metrica, unid, valor, analise,
                                                '' if vazio else r['atual'], '' if vazio else r['v2'], '' if vazio else r['mud'],
                                                '' if vazio else _pct(r['mud'], r['atual']), '' if vazio else r['lo'],
                                                '' if vazio else r['hi'], '' if vazio else float(p), r['n'], r['blocos'], sc, classe, aviso))))
    return out


def grava(linhas, caminho):
    """CSV das linhas da parte A ou da B; não regrava."""
    if os.path.exists(caminho):
        raise ValueError(f'{caminho} já existe: não regravo')
    with open(caminho, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLUNAS_A if 'banda' in linhas[0] else COLUNAS_B, lineterminator='\n')
        w.writeheader()
        w.writerows(linhas)
