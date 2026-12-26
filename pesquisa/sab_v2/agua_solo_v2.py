"""As 8 bandas de solo, água e superfície do SAB_V2, 1961–2025, num módulo só (item 16 do código único do responsável, 24/12/2026 11:49:25 UTC, opção I-1).
Escrito depois do teste teste_agua_solo_v2.py. Nada é gravado; o Earth Engine só é lido pela FonteEE, com o `ee` que quem chama entrega.

Regras (nenhuma escolhida aqui):
  evspsbl  evapotranspiração real do SAB_V1 do banco, antes do corte pela referência do SAB_V1 que a rotina dos pedidos faz, cortada só na
           de referência entregue no V2 (E-1; nota de 25/12/2026 no D38); sem o T2 (nº 379);
  tran     transpiração do SAB_V1 do banco, idem, cortada só na evapotranspiração real já cortada (E-1);
  mrros    escoamento superficial, E3 do D9: coeficiente do mês (superficial do SAB_V1 ÷ precipitação do ERA5-Land, de 0 a 1) × precipitação entregue
           no V2, nunca acima dela (12A);
  mrrob    escoamento subsuperficial: ERA5-Land do dia × fator SMAP ÷ ERA5-Land do mês, até 2 e com o piso do R2A, que varia com a aridez (D11, emenda 3,
           degrau 2), se ele passar na regra dele (testar_r2a); senão, o piso 0,5 do R2 (degrau 3);
  sm05     umidade do solo de 0 a 5 cm como é entregue: sem a U0b (U-1) e sem teto de porosidade, só com a contagem dos dias acima dela (T-1);
  sm100, tsl e ts  como são entregues, sem correção.
Uso: c = Campos(campos_grade, fonte, porosidade, região, ...); montagem_v2.montar_mes(ano, mes, c.grade, c, ..., u2_do_brdwgd_no_sul=..., fontes_misturadas=..., caminho_contagens=..., mascara=...); c.grava('AGUA_SOLO_CONTAGENS.csv').

Leituras declaradas (⚠, para a revisão):
  ⚠ "como é entregue" é a leitura do sab_pedido.colecao: com a correção dos dias V1.0 no solo e no escoamento, a mesma dos pedidos e do D11.
    Menos a evapotranspiração real e a transpiração, lidas direto do SAB_V1, sem o corte da rotina (nenhuma outra correção dela mexe nas duas);
  ⚠ a soma do mês do E3 usa os dias em que as duas bases têm valor; a precipitação do ERA5-Land do mês não fica abaixo de 1 mm (D9); sem nenhum dia
    com as duas, o pixel sai sem dado, como no D9;
  ⚠ sem o ERA5-Land do dia ou sem o fator no pixel, o subsuperficial é o do SAB_V1 (como na cascata, sim.py);
  ⚠ a evapotranspiração real negativa (orvalho) fica; a transpiração, nesse caso, vai a 0, e não a negativo;
  ⚠ onde falta a evapotranspiração de referência, não há corte; o corte é no valor já arredondado para o passo gravado (0,01 mm);
  ⚠ na contagem, "Brasil" é a soma das regiões; o pixel sem região sai à parte;
  ⚠ R2A: a metade do ajuste é o sorteio do numpy (default_rng) com a semente do protocolo, por região em ordem de nome; com número ímpar, a bacia a mais fica
    no ajuste. O ajuste usa 1981–2018; (a, b) saem de uma grade de 0,05 (a de 0 a 1, b de −1 a 1), refinada em 0,01; no empate, o piso mais perto do
    0,5 do R2. A regra vale em toda região que tenha bacia na metade de teste, com o número de bacias ao lado; em 1961–1979, com a mesma metade.
"""
import csv
import os
import sys
from calendar import monthrange
from datetime import date, timedelta

import numpy as np

from decodificacao_v2 import TABELA
from gravar_v2_ee import TRANSFORM

AQUI = os.path.dirname(os.path.abspath(__file__))
FORMA = (391, 452)                                                                    # a grade do V2 (D39, Emenda da resolução)
ANOS = (1961, 2025)
BANDAS = {'evspsbl': 'et_real', 'tran': 'transpiracao_mm', 'mrros': 'runoff_sup_mm', 'mrrob': 'runoff_sub_mm', 'tsl': 'tsolo_C', 'ts': 'tfolha_C',
          'sm05': 'soil_moisture_0_5cm_m3_m3', 'sm100': 'soil_moisture_0_100cm_m3_m3'}                       # {nome curto: banda do SAB_V1}
SEM_CORTE = ('evspsbl', 'tran')                                                       # lidas do banco, sem o corte do sab_pedido
ERA5 = 'ECMWF/ERA5_LAND/DAILY_AGGR'
SEM_VALOR = -9999.0
R2 = (0.5, 2.0)                                                                       # D11: limites do fator
SEMENTE = 20261130                                                                    # D11, emenda 3
SEMIARIDO = ('parnaiba', 'sao_francisco', 'western_ne_atlantic', 'eastern_ne_atlantic')
PERIODOS = {'1981–2018': (1981, 2018), '1961–1979': (1961, 1979)}
AJUSTE = '1981–2018'
COLUNAS = ('banda', 'região', 'unidade', 'pixels_dia', 'afetados', 'afetados_%', 'média_antes', 'média_depois', 'viés', 'viés_%', 'aviso')
AVISOS = {'evspsbl': 'cortada na evapotranspiração de referência (E-1)', 'tran': 'cortada na evapotranspiração real (E-1)',
          'sm05': 'sem a correção U0b (U-1); dias acima da porosidade estimada, sem teto: o valor não muda (T-1)'}


class ErroAguaSolo(ValueError):
    """Entrada fora do contrato."""


# ------------------------------------------------------------------------------------------------ o fator do subsuperficial
def piso(aridez, a, b):
    """D11, emenda 3: mín(1; máx(0; a + b × ln(IA)))."""
    return np.minimum(1.0, np.maximum(0.0, a + b * np.log(aridez)))


def fator_limitado(fator, aridez=None, r2a=None):
    """O fator do mês entre o piso e 2: o piso do R2A com `r2a` = (a, b); sem ele, o 0,5 do R2."""
    return np.minimum(R2[1], np.maximum(fator, R2[0] if r2a is None else piso(aridez, *r2a)))


# ------------------------------------------------------------------------------------------------ as 8 bandas
def _como_grava(banda, x):
    """O valor depois de arredondado para o passo da banda (a mesma conta da montagem_v2)."""
    e = TABELA[banda]['escala']
    return np.sign(x) * np.floor(np.abs(x) / e + 0.5) * e


class Campos:
    """campos_grade(data) → as 8 bandas da grade; `fonte`: v1(data), era5(data) e fator(mês); `porosidade` e `regiao` (nome ou '') na forma da grade; `r2a`
    (a, b) e `aridez` só se o R2A entrou. Chamada com a data, devolve as 8 bandas de solo, água e superfície."""

    def __init__(self, campos_grade, fonte, porosidade, regiao, r2a=None, aridez=None):
        if r2a is not None and aridez is None:
            raise ErroAguaSolo('R2A sem o mapa da aridez')
        self._grade, self.fonte, self.porosidade, self.regiao = campos_grade, fonte, np.asarray(porosidade, float), np.asarray(regiao, object)
        self.r2a, self.aridez = r2a, aridez
        self._dia = self._mes = None
        self._conta, self._contados = {}, set()

    def grade(self, d):
        """As bandas da grade, guardadas para o mesmo dia não ser calculado duas vezes."""
        if self._dia is None or self._dia[0] != d:
            self._dia = (d, self._grade(d))
        return self._dia[1]

    def _forma(self, d, campos):
        for n, x in campos.items():
            if np.shape(x) != self.porosidade.shape:
                raise ErroAguaSolo(f'{d}: {n} com a forma {np.shape(x)}, esperado {self.porosidade.shape}')
        return {n: np.asarray(x, float) for n, x in campos.items()}

    def _do_mes(self, ano, mes):
        """{'dias': as leituras do mês, 'k3', 'fator'}: cada dia é lido uma vez só."""
        if self._mes is None or self._mes[0] != (ano, mes):
            dias, soma, prec, n = {}, 0.0, 0.0, 0
            for k in range(1, monthrange(ano, mes)[1] + 1):
                d = date(ano, mes, k)
                v, e = self._forma(d, self.fonte.v1(d)), self._forma(d, self.fonte.era5(d))
                if set(v) != set(BANDAS):
                    raise ErroAguaSolo(f'{d}: o SAB_V1 deu {sorted(v)}, esperado {sorted(BANDAS)}')
                dias[k] = (v, e)
                tem = ~np.isnan(v['mrros']) & ~np.isnan(e['pr'])
                soma, prec, n = soma + np.where(tem, v['mrros'], 0.0), prec + np.where(tem, e['pr'], 0.0), n + tem
            self._mes = ((ano, mes), {'dias': dias, 'k3': np.where(n > 0, np.clip(soma / np.maximum(prec, 1.0), 0.0, 1.0), np.nan), 'fator': self._fator(mes)})
        return self._mes[1]

    def _fator(self, mes):
        f = self._forma(f'fator do mês {mes}', {'fator': self.fonte.fator(mes)})['fator']
        if self.r2a is not None:
            falta = ~np.isnan(f) & ~(np.asarray(self.aridez, float) > 0)
            if falta.any():
                raise ErroAguaSolo(f'R2A: {int(falta.sum())} pixel(s) com o fator e sem a aridez')
        return fator_limitado(f, self.aridez, self.r2a)

    def __call__(self, d):
        if not ANOS[0] <= d.year <= ANOS[1]:
            raise ErroAguaSolo(f'{d}: só {ANOS[0]} a {ANOS[1]}')
        g = self._forma(d, {k: self.grade(d)[k] for k in ('pr', 'eto')})
        m = self._do_mes(d.year, d.month)
        v, e = m['dias'][d.day]
        eto = _como_grava('eto', g['eto'])                                                     # o corte é no valor que vai ser gravado
        real = np.where(v['evspsbl'] > eto, eto, v['evspsbl'])                                 # E-1; NaN não corta
        teto = np.maximum(real, 0.0)
        tran = np.where(v['tran'] > teto, teto, v['tran'])
        sub = np.maximum(e['mrrob'], 0.0) * m['fator']
        out = dict(v, evspsbl=real, tran=tran, mrros=np.minimum(m['k3'] * g['pr'], g['pr']), mrrob=np.where(np.isnan(sub), v['mrrob'], sub))
        if d not in self._contados:
            self._contados.add(d)
            self._soma('evspsbl', v['evspsbl'], real, v['evspsbl'] > eto)
            self._soma('tran', v['tran'], tran, v['tran'] > teto)
            self._soma('sm05', v['sm05'], v['sm05'], v['sm05'] > self.porosidade)
        return out

    def _soma(self, banda, antes, depois, afetado):
        ha = ~np.isnan(antes)
        for r in ['Brasil'] + sorted({str(x) for x in self.regiao[ha]}):
            q = ha & (self.regiao != '') if r == 'Brasil' else ha & (self.regiao == r)
            x = self._conta.setdefault((banda, r or 'sem região'), np.zeros(4))
            x += (q.sum(), (afetado & q).sum(), antes[q].sum(), depois[q].sum())

    def linhas(self):
        """A contagem e o viés (depois − antes) por banda e região, em valor e em % do valor médio de antes."""
        out = []
        for (b, r), (n, af, antes, depois) in sorted(self._conta.items()):
            a, p = (antes / n, depois / n) if n else (0.0, 0.0)
            out.append({'banda': b, 'região': r, 'unidade': 'm³/m³' if b == 'sm05' else 'mm/dia', 'pixels_dia': int(n), 'afetados': int(af),
                        'afetados_%': round(100 * af / n, 2) if n else 0.0, 'média_antes': a, 'média_depois': p, 'viés': p - a, 'viés_%': round(100 * (p - a) / abs(a), 2) if a else '',
                        'aviso': AVISOS[b]})
        return out

    def grava(self, caminho):
        with open(caminho, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, COLUNAS, lineterminator='\n')
            w.writeheader()
            w.writerows(self.linhas())


# ------------------------------------------------------------------------------------------------ R2A: ajuste e regra (D11, emenda 3)
# Uma bacia: {'id', 'região', 'ano' e 'mês' [t], 'q' e 'sup' (superficial E3) e 'r0' (subsuperficial de hoje) em mm/mês [t], 'ssro' (ERA5-Land, mm/mês)
# [t, pixel], 'fator' [12, pixel], 'ia' e 'peso' (soma 1) [pixel]}
def subsuperficial(b, r2a):
    """mm/mês na bacia, com o piso do R2A (a, b) ou, com None, o R2."""
    return np.einsum('tp,tp,p->t', b['ssro'], fator_limitado(b['fator'], b['ia'], r2a)[b['mês'] - 1], b['peso'])


def _kge():
    sys.path.insert(0, os.path.join(AQUI, '..', 'escoamento'))
    from escoamento_metricas import kge
    return kge


def _kge_da(b, total, periodo, kge):
    a, z = PERIODOS[periodo]
    q = (b['ano'] >= a) & (b['ano'] <= z) & ~np.isnan(b['q']) & ~np.isnan(total)
    return kge(total[q], b['q'][q])[0]


def metades(bacias):
    """(ids do ajuste, ids do teste), sorteados por região."""
    rng, ajuste, teste = np.random.default_rng(SEMENTE), [], []
    for r in sorted({b['região'] for b in bacias}):
        ids = sorted(b['id'] for b in bacias if b['região'] == r)
        ids = [ids[i] for i in rng.permutation(len(ids))]
        n = (len(ids) + 1) // 2
        ajuste, teste = ajuste + sorted(ids[:n]), teste + sorted(ids[n:])
    return ajuste, teste


def ajustar_piso(bacias):
    """(a, b) de maior mediana do KGE do escoamento total nas bacias dadas, em 1981–2018."""
    kge, feito = _kge(), {}

    def nota(ab):
        if ab not in feito:
            m = np.array([_kge_da(b, b['sup'] + subsuperficial(b, ab), AJUSTE, kge) for b in bacias])
            if np.isnan(m).all():
                raise ErroAguaSolo(f'R2A: nenhuma bacia do ajuste tem vazão bastante em {AJUSTE}')
            feito[ab] = float(np.nanmedian(m))
        return feito[ab]

    def melhor(cands):
        return max(cands, key=lambda ab: (round(nota(ab), 9), -abs(ab[0] - R2[0]) - abs(ab[1]), ab))
    a0, b0 = melhor([(round(0.05 * i, 2), round(0.05 * j, 2)) for i in range(21) for j in range(-20, 21)])
    return melhor([(round(a0 + 0.01 * i, 2), round(b0 + 0.01 * j, 2)) for i in range(-5, 6) for j in range(-5, 6)
                   if 0 <= round(a0 + 0.01 * i, 2) <= 1 and -1 <= round(b0 + 0.01 * j, 2) <= 1])


def testar_r2a(bacias):
    """Ajusta na metade do ajuste e aplica a regra na de teste: {'entra', 'a', 'b', 'na_borda_da_busca', 'linhas'}. Com 'entra' falso, vale o degrau 3 (R2 no país inteiro)."""
    ajuste, teste = (set(x) for x in metades(bacias))
    ab, kge = ajustar_piso([b for b in bacias if b['id'] in ajuste]), _kge()
    linhas = []
    for per in PERIODOS:
        k = {}
        for b in bacias:
            if b['id'] in teste:
                x = [_kge_da(b, b['sup'] + s, per, kge) for s in (subsuperficial(b, ab), subsuperficial(b, None), b['r0'])]
                if not np.isnan(x).any():
                    k.setdefault(b['região'], []).append(x)
        if not k:
            raise ErroAguaSolo(f'R2A: nenhuma bacia de teste tem vazão bastante em {per}')
        casos = [('i', 'Brasil', 'R2', 0.01, [x for v in k.values() for x in v])]
        casos += [('ii', r, 'R0', 0.02, v) if r in SEMIARIDO else ('iii', r, 'R2', 0.02, v) for r, v in sorted(k.items())]
        for regra, r, contra, folga, v in casos:
            novo, r2, r0 = np.median(np.array(v), axis=0)
            c = float(r2 if contra == 'R2' else r0)
            linhas.append({'período': per, 'regra': regra, 'região': r, 'bacias': len(v), 'KGE_R2A': float(novo), 'contra': contra, 'KGE_contra': c,
                           'diferença': float(novo) - c, 'limite': c - folga, 'passa': bool(novo >= c - folga)})
    return {'entra': all(x['passa'] for x in linhas), 'a': ab[0], 'b': ab[1], 'na_borda_da_busca': ab[0] in (0, 1) or abs(ab[1]) == 1, 'linhas': linhas}


# ------------------------------------------------------------------------------------------------ leitor
class FonteEE:
    """O SAB_V1 como é entregue, o ERA5-Land do dia e o fator do mês, na grade do SAB, pelo computePixels. Só leitura. `ee` e `sp` (sab_pedido) vêm de quem chama."""

    def __init__(self, ee, sp, area, forma=FORMA):
        if tuple(forma) != FORMA:
            raise ErroAguaSolo(f'a grade do V2 tem {FORMA} (linhas, colunas), e não {tuple(forma)}')
        self.ee, self.sp, self.area, self.forma = ee, sp, area, forma

    def _pixels(self, imagem, nomes):
        t = TRANSFORM                                                      # a do V2; a do sab_pedido começa 1 pixel a leste e 1 ao norte
        a = self.ee.data.computePixels({
            'expression': imagem.rename(list(nomes)).toDouble().unmask(SEM_VALOR, False), 'fileFormat': 'NUMPY_NDARRAY',
            'grid': {'dimensions': {'width': self.forma[1], 'height': self.forma[0]}, 'crsCode': self.sp.CRS,
                     'affineTransform': {'scaleX': t[0], 'shearX': t[1], 'translateX': t[2], 'shearY': t[3], 'scaleY': t[4], 'translateY': t[5]}}})
        return {n: np.where(np.asarray(a[n], float) == SEM_VALOR, np.nan, np.asarray(a[n], float)) for n in nomes}

    def v1(self, d):
        ini, fim = d.isoformat(), (d + timedelta(days=1)).isoformat()
        outras = {c: b for c, b in BANDAS.items() if c not in SEM_CORTE}
        dia = self.sp.colecao(self.area, ini, fim)
        out = self._pixels(self.ee.Image(dia.first()).select(list(outras.values())), outras)
        # [25/12/2026] do banco, com os nomes antigos trocados como na rotina
        img = self.ee.Image(self.ee.ImageCollection(self.sp.SAB).filterDate(ini, fim).first())
        img = self.ee.Image(self.ee.Algorithms.If(img.bandNames().contains('precipitation_mm'),
                                                  img.select(self.sp.BANDAS_ANTIGAS, self.sp.BANDAS_SAB), img.select(self.sp.BANDAS_SAB)))
        out.update(self._pixels(img.select([BANDAS[c] for c in SEM_CORTE]), SEM_CORTE))
        return out

    def era5(self, d):
        dia = self.ee.ImageCollection(ERA5).filterDate(d.isoformat(), (d + timedelta(days=1)).isoformat())
        return self._pixels(self.ee.Image(dia.first()).select(['total_precipitation_sum', 'sub_surface_runoff_sum']).multiply(1000), ('pr', 'mrrob'))

    def fator(self, mes):
        solo = self.ee.Image(f'{self.sp.SOLO}/Matriz_Solo_{mes:02d}')
        return self._pixels(self.sp._expandir(solo.select('rsub_m_smap')).divide(self.sp._expandir(solo.select('rsub_m_era5')).max(1e-3)), ('fator',))['fator']
