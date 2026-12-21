"""Normais mensais por estação do D39, para o concorrente "interpolação da anomalia sobre a normal" (D39 l.114).

[21/12/2026] Item (1) da autorização do responsável de 21/12/2026 21:46:23 UTC: "Normais da NA-1: média; na
precipitação, média de todos os dias chuvosos dos anos válidos juntos, como a MD-1; registro e diário". Escrito depois
do teste pesquisa/sab_v2/teste_normais_d39.py (9 casos, rodado antes contra a função vazia).

Protocolo (PROTOCOLO_D39_GRADE_PROPRIA.md, Emenda dos limites):
  - NA-1 (l.612): normal mensal, por estação, de 1991–2020, com pelo menos 24 dos 30 anos válidos em cada mês do
    calendário; mês válido pela regra do D6 (≥ 25 dias nas variáveis do ar; precipitação com todos os dias), como na
    homogeneidade (qc_d39.py, mensais());
  - FA-1 (l.612) e D39 l.119: na precipitação, a normal é a da quantidade nos dias chuvosos (> 0,5 mm);
  - MD-1 (l.613): a normal da quantidade de um mês do calendário exige ≥ 20 dias chuvosos no total dos anos válidos;
    com menos, a estação fica fora deste concorrente naquele mês;
  - escolha (C) do responsável (registro/SAB_V2_DECISOES.md, 21/12, 2c7504c): a normal é a média, não a mediana;
    decisão de 21/12 (af078b4): na precipitação, a média de todos os dias chuvosos dos anos válidos juntos.
Cada número vem do `regras` (IT-1, l.547-550): regras['normais'] ('ano_inicial', 'ano_final', 'anos_válidos_mínimos',
'dia_chuvoso_acima_de_mm', 'dias_chuvosos_mínimos') e regras['mês_válido_dias_mínimos_variáveis_do_ar']; nada embutido.

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ nas variáveis do ar, a média é a média das médias mensais dos anos válidos (como as normais da OMM, WMO-No. 1203,
    precedente citado na escolha (C)), e não a média de todos os dias juntos; a escolha (C) não diz qual das duas.
  ⚠ o diário que entra já vem sem os dias reprovados pelo QC (itens 5 a 9); esta função não lê marcas.
  ⚠ valor None ou NaN = sem dado; a mesma (estação, variável, data) duas vezes: ValueError (entrada fora do contrato).
  ⚠ o mínimo de dias chuvosos da MD-1 conta os dias com quantidade acima do limiar, nos meses válidos dos anos válidos.
  ⚠ como a normal vai a 0,1° (NG-1, l.613) e a anomalia (FA-1) não são desta função.
Só a biblioteca padrão. Sem Earth Engine, sem rede, sem gravar nada. A função não muda a entrada.
"""
import calendar
import math

PRECIPITACAO = 'precipitação'


def _sem_dado(v):
    return v is None or (isinstance(v, float) and math.isnan(v))


def _oc1(c):
    return str(c).encode('utf-8')


def normais(diario, variavel, regras):
    """Saída: {'normais': [{'estação', 'variável', 'mês', 'normal', 'anos_válidos', 'dias_chuvosos'}], 'fora': [{'estação',
    'variável', 'mês', 'motivo', 'anos_válidos', 'dias_chuvosos'}]}, em ordem de (estação em UTF-8, mês)."""
    rn = regras['normais']
    a0, a1 = int(rn['ano_inicial']), int(rn['ano_final'])
    anos_min = int(rn['anos_válidos_mínimos'])
    limiar = float(rn['dia_chuvoso_acima_de_mm'])
    chuv_min = int(rn['dias_chuvosos_mínimos'])
    dias_ar = int(regras['mês_válido_dias_mínimos_variáveis_do_ar'])
    precip = variavel == PRECIPITACAO

    vistos = set()
    por_mes = {}                                            # (estação, ano, mês) -> [valores]
    for r in diario:
        if r['variável'] != variavel:
            continue
        k = (r['estação'], r['data'])
        if k in vistos:
            raise ValueError(f'linha repetida: {r["estação"]} {variavel} {r["data"]}')
        vistos.add(k)
        d = r['data']
        if not (a0 <= d.year <= a1) or _sem_dado(r['valor']):
            continue
        por_mes.setdefault((r['estação'], d.year, d.month), []).append(float(r['valor']))

    validos = {}                                            # (estação, mês) -> [valores do mês de cada ano válido]
    for (est, ano, mes), vs in por_mes.items():
        n = calendar.monthrange(ano, mes)[1]
        if (len(vs) == n) if precip else (len(vs) >= dias_ar):
            validos.setdefault((est, mes), []).append(vs)

    meses = set((est, mes) for (est, _a, mes) in por_mes)
    saida, fora = [], []
    for est, mes in sorted(meses, key=lambda t: (_oc1(t[0]), t[1])):
        anos = validos.get((est, mes), [])
        base = {'estação': est, 'variável': variavel, 'mês': mes, 'anos_válidos': len(anos)}
        if precip:
            chuv = [v for vs in anos for v in vs if v > limiar]
            base['dias_chuvosos'] = len(chuv)
        else:
            base['dias_chuvosos'] = None
        if len(anos) < anos_min:
            fora.append(dict(base, motivo=f'NA-1: {len(anos)} anos válidos (mínimo {anos_min})'))
            continue
        if precip:
            if len(chuv) < chuv_min:
                fora.append(dict(base, motivo=f'MD-1: {len(chuv)} dias chuvosos (mínimo {chuv_min})'))
                continue
            normal = math.fsum(chuv) / len(chuv)
        else:
            normal = math.fsum(math.fsum(vs) / len(vs) for vs in anos) / len(anos)
        saida.append(dict(base, normal=normal))
    return {'normais': saida, 'fora': fora}
