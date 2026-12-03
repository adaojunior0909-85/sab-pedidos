# Valores atuais (E0 = SAB_V1 de 2026 sem correção) × como vão ficar com a V1.8 estratificada, por variável e região.
# Pedido do responsável (03/12/2026, 10h10): "todos os valores atuais com as métricas de como está e como irá ficar".
# Só lê os resultados já gravados da cascata (pesquisa/resultados_cascata/E*/medidas.csv e DECISAO_V18.md); nada no
# Earth Engine. Saída: registro/VALORES_ATUAIS_E_V18.md.     python pesquisa/conferencias/valores_e0_v18.py
#
# "Como vai ficar" vem da etapa da cascata em que cada correção entra, com o λ do DECISAO_V18 (pr 1, rs 0, u2 1, esc 1,
# solo 0): precipitação = E1; radiação = E0 (não entra); vento = E3; umidade do solo = E0 (não entra). ETo e escoamento
# são APROXIMADOS: na cascata, a E3 e a E4 já têm a radiação corrigida (E1 → E2), que não entra na V1.8; o passo da
# radiação é tirado somando de volta a diferença (SAB V1.8 ≈ SAB Ek − (SAB E2 − SAB E1)). O valor exato sai dos testes
# da V18E (pesquisa/resultados_cascata/V18E.md), na sequência automática.
import os
import re
import sys

import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CASC = os.path.join(RAIZ, 'pesquisa', 'resultados_cascata')
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
# var, fonte, nome, referência, unidade, etapa da V1.8, aproximado?, seção do DECISAO
LINHAS = [
    ('pr', 'conv', 'Precipitação', 'INMET convencionais (calibração)', 'mm/mês', 'E1', False, 'precipitação'),
    ('pr', 'auto', 'Precipitação', 'INMET automáticas (calibração)', 'mm/mês', 'E1', False, 'precipitação'),
    ('pr', 'ana', 'Precipitação', 'ANA telemétricas no Sul (independente)', 'mm/mês', 'E1', False, None),
    ('rs', 'conv', 'Radiação solar', 'INMET convencionais', 'MJ/m²/dia', 'E0', False, 'radiação solar'),
    ('u2', 'conv', 'Vento a 2 m', 'INMET convencionais', 'm/s', 'E3', False, 'velocidade do vento a 2 m'),
    ('eto', 'conv', 'ETo', 'INMET convencionais', 'mm/dia', 'E3', True, None),
    ('esc', 'bacias', 'Escoamento', 'vazão da ANA (240 bacias, independente)', 'mm', 'E4', True, 'escoamento'),
    ('solo', 'smap', 'Umidade do solo 0–5 cm', 'SMAP L3 (independente)', 'm³/m³', 'E0', False, 'umidade volumétrica do solo'),
]


def medidas(etapa):
    m = pd.read_csv(os.path.join(CASC, etapa, 'medidas.csv'))
    m = m[m.estrato.isin(['Brasil', 'regiao'])]
    # precipitação: a linha com o controle de qualidade ("sem os meses marcados"); o resto só tem "com tudo"
    m = m.assign(pref=(m.qc == 'sem os meses marcados').astype(int)).sort_values('pref', ascending=False)
    return m.drop_duplicates(['var', 'fonte', 'estrato', 'valor'])


def decisao():
    txt = open(os.path.join(CASC, 'DECISAO_V18.md'), encoding='utf-8').read()
    out = {}
    for sec in re.split(r'^## ', txt, flags=re.M)[1:]:
        nome = sec.split(' (')[0].strip()
        b = re.search(r'mudança ([+-][\d.]+) [^(]*\(IC 95% ([^)]+)\)', sec)
        out[(nome, 'Brasil')] = f'{b.group(1)} ({b.group(2)})' if b else '—'
        for r in re.finditer(r'^\| regiao \| ([^|]+) \| (\d+) \| ([^|]+) \| ([^|]+) \| (\d) \|', sec, re.M):
            out[(nome, r.group(1).strip())] = f'{r.group(3).strip()}; λ {r.group(5)}'
    return out


def fmt(x, nd=1):
    return '—' if pd.isna(x) else f'{x:.{nd}f}'


def main():
    M = {e: medidas(e) for e in ('E0', 'E1', 'E2', 'E3', 'E4')}
    D = decisao()
    L = ['# Valores atuais × como vão ficar com a V1.8 estratificada (2026, por variável e região)', '',
         'Gerado por `pesquisa/conferencias/valores_e0_v18.py` (só leitura dos resultados da cascata). "Hoje" = E0, o '
         'SAB_V1 de 2026 sem correção. "V1.8" = a etapa da cascata em que a correção entra, com o λ do '
         '`DECISAO_V18.md` (precipitação 1, radiação 0, vento 1, escoamento 1, umidade do solo 0).', '',
         '**Métricas desta primeira parte.** Viés da soma do estrato (%, com sinal; o |viés| é o valor absoluto; no '
         'escoamento, a mediana do viés por bacia) e correlação diária mediana por estação (r). IC 95%: o da mudança do '
         '|viés| no `DECISAO_V18.md` (bootstrap por blocos de 5°, conv + auto juntas na precipitação), com o λ de cada '
         'região. **MAE, RMSE, ubRMSE, KGE (r, β, γ) e NSE** estão na seção "Todas as métricas" no fim: entre estações '
         '(média do período de cada estação), com os dados já gravados. As mesmas métricas no tempo (diária e mensal) '
         'saem do passo `metricas_completas` da sequência automática, logo depois dos testes da V18S '
         '(`pesquisa/resultados_cascata/METRICAS_COMPLETAS.md`).', '',
         '**Aproximados (≈):** ETo e escoamento. Na cascata, a E3 e a E4 já levam a radiação corrigida, que não entra na '
         'V1.8; o efeito da radiação (E1 → E2) foi tirado somando a diferença de volta. O valor exato sai dos testes da '
         'V18E (`pesquisa/resultados_cascata/V18E.md`), na sequência automática.', '']
    resumo = ['| Variável | Referência | Pontos | Verdade | Viés hoje | Viés V1.8 | Diferença no |viés| | r hoje → V1.8 | IC da mudança (DECISAO) |',
              '|---|---|---|---|---|---|---|---|---|']
    for var, fonte, nome, ref, un, etapa, aprox, sec in LINHAS:
        a, b = M['E0'], M[etapa]
        sel = lambda m, v: m[(m['var'] == var) & (m.fonte == fonte) & (m.valor == v)]  # noqa: E731
        L += [f'## {nome} × {ref} ({un}; V1.8 = {etapa}{", aproximado" if aprox else ""})', '',
              '| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no |viés| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |',
              '|---|---|---|---|---|---|---|---|---|---|']
        for reg in ['Brasil'] + REG:
            x, y = sel(a, reg), sel(b, reg)
            if x.empty:
                continue
            x, y = x.iloc[0], y.iloc[0].copy()
            if aprox:                       # tira o passo da radiação (E1 → E2), que não entra na V1.8
                e1, e2 = sel(M['E1'], reg).iloc[0], sel(M['E2'], reg).iloc[0]
                y['sab'] = y.sab - (e2.sab - e1.sab)
                y['vies'] = y.vies - (e2.vies - e1.vies)    # escoamento: o viés é a mediana por bacia, não da soma
            nd = 3 if var == 'solo' else 2
            dif = abs(y.vies) - abs(x.vies)
            ic = D.get((sec, reg), '—') if sec else '—'
            til = '≈' if aprox else ''
            L.append(f'| {reg} | {int(x.n)} | {fmt(x.verdade, nd)} | {fmt(x.sab, nd)} | {til}{fmt(y.sab, nd)} | '
                     f'{x.vies:+.1f}% | {til}{y.vies:+.1f}% | {dif:+.1f} | {fmt(x.r, 2)} → {fmt(y.r, 2)} | {ic} |')
            if reg == 'Brasil':
                resumo.append(f'| {nome} | {ref} | {int(x.n)} | {fmt(x.verdade, nd)} {un} | {x.vies:+.1f}% | '
                              f'{til}{y.vies:+.1f}% | {dif:+.1f} | {fmt(x.r, 2)} → {fmt(y.r, 2)} | {ic} |')
        L.append('')
    ex = {e: __import__('json').load(open(os.path.join(CASC, e, 'outros.json')))['extra'] for e in ('E0', 'E4')}
    k_esc = 'bacia-meses com escoamento acima da precipitação (%)'
    k_ub = 'ubRMSE mediano da umidade do solo contra o SMAP L3 (m³/m³)'
    k_por = 'dias-ponto com umidade do solo acima da porosidade (%)'
    L += ['## Outras medidas', '',
          '| Medida | Hoje (E0) | V1.8 |', '|---|---|---|',
          f'| Bacia-meses com escoamento acima da precipitação | {ex["E0"][k_esc]:.2f}% | ≈{ex["E4"][k_esc]:.2f}% (E4) |',
          f'| ubRMSE mediano da umidade do solo × SMAP | {ex["E0"][k_ub]:.4f} m³/m³ | {ex["E0"][k_ub]:.4f} m³/m³ (não muda) |',
          f'| Dias-ponto com umidade do solo acima da porosidade | {ex["E0"][k_por]:.2f}% | {ex["E0"][k_por]:.2f}% (não muda; a E5 levaria a 2,40%, mas não entra) |', '']
    sys.path.insert(0, os.path.join(RAIZ, 'pesquisa', 'cascata'))
    import metricas as MT
    DE = MT.espacial()
    L += ['## Todas as métricas, entre estações (média do período de cada estação; dados já gravados)', '',
          'Cada estação entra com a média do período (2026, meses completos); as métricas comparam essas médias entre '
          'estações (desenho espacial), não a série no tempo. Viés e |viés| mediano em %; MAE, RMSE e ubRMSE na unidade '
          'da variável (por mês na precipitação e no escoamento, por dia nas outras); r de Pearson; KGE de 2012 com r, '
          'β (média SAB ÷ média verdade) e γ (CV SAB ÷ CV verdade); NSE. A convencional do INMET sai só no Brasil (as '
          'coordenadas estão nos artefatos grandes). ≈: sem o passo da radiação, que não entra na V1.8. No tempo '
          '(diária e mensal): `pesquisa/resultados_cascata/METRICAS_COMPLETAS.md`, quando a sequência automática chegar lá.', '']
    L += MT.tabela_espacial(DE) + ['']
    L[8:8] = ['## Resumo (Brasil)', ''] + resumo + ['']
    out = os.path.join(RAIZ, 'registro', 'VALORES_ATUAIS_E_V18.md')
    open(out, 'w', encoding='utf-8').write('\n'.join(L))
    print('\n'.join(L))


if __name__ == '__main__':
    main()
