# D35 DO SAB_V2 COM OS DADOS QUE JÁ EXISTEM (sem Earth Engine; aplicado DEPOIS de ver os resultados, emenda 4).
# Pedido do responsável (04/12/2026 ~00h56, "pode seguir"): começar os testes do D35 do SAB_V2 (M2, F2, extremos,
# umidade do solo), sem gravar nada no SAB_V1 nem no SAB_V2.
#
# O que este script decide pelo protocolo (pesquisa/PROTOCOLO_D35_EVIDENCIAS.md, emendas 1 e 2), lado a lado com a
# régua antiga:
#   M2 × M0 (escoamento treinado × E3 + R2), teste V4 nas 439 bacias da ANA 2019–2025 (resultados_d12/v4_bacias.csv);
#   U0T × U0 (umidade do solo com teto na porosidade), teste V4 nos pontos do SMAP (resultados_d13/v4_pixels.csv).
# Estratos que decidem: região (5) e clima pela aridez (5; estratos.py). Bootstrap das bacias/pontos, 1.000 sorteios,
# semente 20261201. A: Brasil com IC 95% da melhora inteiro do lado bom. B: veto se a piora passa da margem (3 pontos de
# |viés| ou 0,05 de KGE nas bacias; 0,005 m³/m³ de ubRMSE) E o IC 95% da piora fica inteiro do lado ruim (emenda 2).
# Estrato com < 10 bacias/pontos não decide sozinho (D).
# F2 × F0 e X2c × X1 entram quando existir resultados_d24/por_estacao.csv (tarefa d24_por_estacao, que refaz a análise
# do D24 guardando a tabela por estação). Extremos com QM/LOCI precisam de emenda própria do D35 (ficha 8).
#     python pesquisa/sab_v2/d35_sab_v2.py         (D35V2_SINTETICO=1: só o teste sintético)
import os
import sys
from datetime import datetime, timedelta, timezone

import numpy as np
import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
PESQ = os.path.dirname(AQUI)
sys.path.insert(0, os.path.join(PESQ, 'cascata'))
sys.path.insert(0, PESQ)
SAIDA = os.path.join(PESQ, 'resultados_sab_v2')
N_BOOT, SEMENTE = 1000, 20261201
BRT = timezone(timedelta(hours=-3))
REG = ['Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul']
CLIMAS = ['semiárido', 'subúmido seco', 'subúmido úmido', 'úmido', 'muito úmido']


def ic_mediana(delta, n_boot=N_BOOT, semente=SEMENTE):
    """Mudança mediana (depois − antes, por unidade) e IC 95% por bootstrap das unidades."""
    d = np.asarray(delta, float)
    d = d[np.isfinite(d)]
    if len(d) == 0:
        return np.nan, np.nan, np.nan
    rng = np.random.default_rng(semente)
    b = np.median(d[rng.integers(0, len(d), (n_boot, len(d)))], axis=1)
    return float(np.median(d)), float(np.quantile(b, 0.025)), float(np.quantile(b, 0.975))


def ic_dif_medianas(antes, depois, n_boot=N_BOOT, semente=SEMENTE):
    """Mudança na MEDIANA do estrato (mediana depois − mediana antes), pareada por unidade, e IC 95%."""
    a, b = np.asarray(antes, float), np.asarray(depois, float)
    ok = np.isfinite(a) & np.isfinite(b)
    a, b = a[ok], b[ok]
    if len(a) == 0:
        return np.nan, np.nan, np.nan
    rng = np.random.default_rng(semente)
    idx = rng.integers(0, len(a), (n_boot, len(a)))
    bs = np.median(b[idx], axis=1) - np.median(a[idx], axis=1)
    return float(np.median(b) - np.median(a)), float(np.quantile(bs, 0.025)), float(np.quantile(bs, 0.975))


def julgar(mud, lo, hi, margem, melhor_e_menor, n):
    """Situação de um estrato pela emenda 1 e 2: 'melhora', 'neutro', 'aviso' (piora > margem com IC cruzando o 0),
    'veto' (piora > margem e IC inteiro do lado ruim) ou 'pequeno' (< 10 unidades)."""
    if n < 10:
        return 'pequeno'
    piora = mud if melhor_e_menor else -mud
    ic_ruim = (lo > 0) if melhor_e_menor else (hi < 0)
    ic_bom = (hi < 0) if melhor_e_menor else (lo > 0)
    if piora > margem and ic_ruim:
        return 'veto'
    if piora > margem:
        return 'aviso'
    return 'melhora' if ic_bom else 'neutro'


def quadro(df, metricas, estratos):
    """metricas: [(nome, col_antes, col_depois, margem, melhor_e_menor)]. Uma linha por estrato e métrica."""
    L = []
    grupos = [('Brasil', 'Brasil', df)] + [(e, v, df[df[e] == v]) for e in estratos
                                          for v in (REG if e == 'regiao' else CLIMAS) if (df[e] == v).any()]
    for tipo, valor, g in grupos:
        for nome, ca, cd, margem, menor in metricas:
            mud, lo, hi = ic_dif_medianas(g[ca], g[cd])
            L.append({'estrato': tipo, 'valor': valor, 'n': int(g[[ca, cd]].dropna().shape[0]), 'metrica': nome,
                      'antes': float(np.nanmedian(g[ca])), 'depois': float(np.nanmedian(g[cd])),
                      'mudanca': mud, 'ic_lo': lo, 'ic_hi': hi,
                      'situacao': julgar(mud, lo, hi, margem, menor, int(g[[ca, cd]].dropna().shape[0]))})
    return pd.DataFrame(L)


def veredito(q, metrica_a):
    """A (Brasil, na métrica principal) e B (nenhum estrato que decide com veto)."""
    br = q[(q.estrato == 'Brasil') & (q.metrica == metrica_a)].iloc[0]
    a = br.situacao == 'melhora'
    decide = q[q.estrato != 'Brasil']
    vetos = decide[decide.situacao == 'veto']
    avisos = decide[decide.situacao.isin(['aviso', 'pequeno'])]
    if not a:
        txt = 'não entra (A não cumprido: o Brasil não melhora com IC 95% inteiro do lado bom)'
    elif len(vetos):
        txt = 'entra fora dos estratos vetados (C: λ por validação cruzada) — vetos: ' + \
              ', '.join(f'{r.valor} ({r.metrica})' for r in vetos.itertuples())
    else:
        txt = 'entra' + (' com aviso em ' + ', '.join(sorted({f'{r.valor}' for r in avisos.itertuples()})) if len(avisos) else '')
    return a, vetos, avisos, txt


def tabela_md(q):
    L = ['| Estrato | Valor | n | Métrica | Antes | Depois | Mudança (IC 95%) | Situação |', '|---|---|---|---|---|---|---|---|']
    for r in q.itertuples():
        L.append(f'| {r.estrato} | {r.valor} | {r.n} | {r.metrica} | {r.antes:.3f} | {r.depois:.3f} | '
                 f'{r.mudanca:+.3f} ({r.ic_lo:+.3f} a {r.ic_hi:+.3f}) | {r.situacao} |')
    return L


def dados_m2():
    import estratos as X
    b = pd.read_csv(os.path.join(PESQ, 'resultados_d12', 'v4_bacias.csv'))
    c = pd.read_csv(os.path.join(PESQ, 'dados', 'camels', 'bacias.csv')).rename(columns={'gauge_id': 'id'})
    b = b.merge(c[['id', 'gauge_lat', 'gauge_lon']], on='id', how='left')
    b['clima'] = X.estratos(b.gauge_lat.values, b.gauge_lon.values)['clima']
    b['regiao'] = b.regiao_ibge
    b['avies_M0'], b['avies_M2'] = b.vies_M0.abs(), b.vies_M2.abs()
    return b


def dados_u0t():
    import json
    import estratos as X
    v = pd.read_csv(os.path.join(PESQ, 'resultados_d13', 'v4_pixels.csv'))
    w = v.pivot_table(index=['ponto', 'regiao'], columns='metodo', values='ubrmse').reset_index()
    p = pd.DataFrame(json.load(open(os.path.join(PESQ, 'resultados_d9b', 'pontos.json'))))
    w = w.merge(p[['ponto', 'lat', 'lon']], on='ponto', how='left')
    w['clima'] = X.estratos(w.lat.values, w.lon.values)['clima']
    return w


def main():
    os.makedirs(SAIDA, exist_ok=True)
    agora = datetime.now(BRT).strftime('%d/%m/%Y %H:%M')
    L = [f'# D35 do SAB_V2 com os dados que já existem ({agora}, Brasília)', '',
         '**Aplicado depois de ver os resultados** (emenda 4): o teste V4 de cada estudo já tinha rodado. Bootstrap das '
         'bacias ou pontos, 1.000 sorteios, semente 20261201; estratos que decidem: região e clima. Situação: melhora '
         '(IC inteiro do lado bom), neutro, aviso (piora acima da margem com IC cruzando o zero), veto (piora acima da '
         'margem e IC inteiro do lado ruim), pequeno (< 10). Nada foi gravado no Earth Engine.', '']
    resumo = []
    # M2 × M0
    b = dados_m2()
    q = quadro(b, [('KGE', 'kge_M0', 'kge_M2', 0.05, False), ('|viés| %', 'avies_M0', 'avies_M2', 3.0, True)],
               ['regiao', 'clima'])
    q.assign(teste='M2').to_csv(os.path.join(SAIDA, 'D35_M2.csv'), index=False)
    _, _, _, txt = veredito(q, 'KGE')
    L += ['## M2 (escoamento treinado) × M0 (E3 + R2): vazão da ANA 2019–2025, nunca vista', '',
          f'{len(b)} bacias. Régua antiga (D12, emenda 7): "fica o M0" (veto pelo Parnaíba, 9 bacias). '
          f'**Este protocolo: {txt}.**', ''] + tabela_md(q) + ['']
    resumo.append(('M2', txt))
    # U0T × U0
    w = dados_u0t()
    q = quadro(w.dropna(subset=['U0', 'U0T']), [('ubRMSE m³/m³', 'U0', 'U0T', 0.005, True)], ['regiao', 'clima'])
    q.assign(teste='U0T').to_csv(os.path.join(SAIDA, 'D35_U0T.csv'), index=False)
    _, _, _, txt = veredito(q, 'ubRMSE m³/m³')
    L += ['## U0T (teto na porosidade) × U0: SMAP, teste V4 de 2026 (calibração 2015–2025)', '',
          f'{w.U0T.notna().sum()} pontos. Régua antiga (D13 V4): "passou". **Este protocolo: {txt}.** Ressalva da ficha 5: '
          'antes de entrar no SAB_V2 falta conferir a porosidade nos pontos do SMAP e o GLDAS por década (emenda 1 do D13). '
          'Atenção: na cascata de 2026 (E5, outra montagem, porosidade da grade) o U0T PIOROU o ubRMSE (+0,0033, IC '
          '+0,0026 a +0,0040); os dois testes discordam, e a conferência da porosidade decide.',
          ''] + tabela_md(q) + ['']
    resumo.append(('U0T', txt))
    # F2 e extremos: tabela por estação do D24 (gravada pela tarefa d24_por_estacao, 04/12)
    arq = os.path.join(PESQ, 'resultados_d24', 'por_estacao.csv')
    if os.path.exists(arq):
        import estratos as X
        e = pd.read_csv(arq)
        e['clima'] = X.estratos(e.lat.values, e.lon.values)['clima']
        q = quadro(e, [('|viés| %', 'vies_F0', 'vies_F2', 3.0, True), ('correlação diária', 'r_F0', 'r_F2', 0.0, False),
                       ('detecção ≥ 1 mm %', 'pod_F0', 'pod_F2', 3.0, False)], ['regiao', 'clima'])
        q.assign(teste='F2').to_csv(os.path.join(SAIDA, 'D35_F2.csv'), index=False)
        _, _, _, txt = veredito(q[q.metrica == '|viés| %'], '|viés| %')
        L += ['## F2 (fusão com os pluviômetros da ANA) × F0: automáticas do INMET 2000–2026', '',
              f'{len(e)} estações ({int(e.com_posto.sum())} com ≥ 3 postos da ANA a até 50 km). Decide o |viés| (3 pontos); '
              'correlação e detecção só relatadas. Régua antiga (D24 item B): "fica o F0" (detecção no N, NE e CO). '
              f'**Este protocolo: {txt}.** Ressalva: em 2000–2025 o BR-DWGD já usa parte desses postos (não é todo independente).',
              ''] + tabela_md(q) + ['']
        q = quadro(e, [('erro do p99 %', 'p99_X1', 'p99_X2c', 3.0, True)], ['regiao', 'clima'])
        q.assign(teste='X2c').to_csv(os.path.join(SAIDA, 'D35_X2c.csv'), index=False)
        L += ['## Extremos: X2c × X1 (erro do p99 dos dias com ≥ 1 mm), automáticas do INMET 2000–2026', '',
              'Só o quadro: o D35 ainda não tem medida de extremos fixada (ficha 8: "D35 de extremos com QM/LOCI, com '
              'emenda e rodada próprias"). A coluna "situação" usa 3 pontos só como referência, não decide.', ''] + tabela_md(q) + ['']
        falta_f2 = []
    else:
        falta_f2 = ['- **F2 (fusão com pluviômetros da ANA)** e **extremos (X2c)**: falta a tabela por estação do D24 '
                    '(tarefa `d24_por_estacao`).']
    L += ['## O que ainda falta para o SAB_V2 (precisa do Earth Engine, só leitura)', ''] + falta_f2 + [
          '- **Extremos com QM/LOCI** pelo D35: precisa da emenda de extremos (medida e margem fixadas antes) e de rodada.',
          '- **M2 na grade** (rodada no SAB_SIM) antes de montar o SAB_V2, como pede a ficha 6.',
          '- **U0T:** porosidade nos pontos do SMAP e GLDAS por década (ficha 5).', '']
    open(os.path.join(SAIDA, 'D35_SAB_V2.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L), flush=True)
    return 0


def sintetico():
    rng = np.random.default_rng(1)
    a = rng.normal(0.4, 0.2, 200)
    m, lo, hi = ic_dif_medianas(a, a + 0.1)
    assert abs(m - 0.1) < 1e-9 and lo <= 0.1 <= hi, (m, lo, hi)
    assert julgar(-0.1, -0.12, -0.08, 0.05, False, 50) == 'veto'          # KGE cai 0,10 com IC todo negativo
    assert julgar(-0.1, -0.3, 0.05, 0.05, False, 50) == 'aviso'           # cai, mas IC cruza o zero
    assert julgar(0.1, 0.05, 0.2, 0.05, False, 50) == 'melhora'
    assert julgar(5.0, 4.0, 6.0, 3.0, True, 50) == 'veto'                 # |viés| sobe 5 pontos
    assert julgar(-5.0, -6.0, -4.0, 3.0, True, 50) == 'melhora'
    assert julgar(-5.0, -6.0, -4.0, 3.0, True, 9) == 'pequeno'
    df = pd.DataFrame({'regiao': ['Sul'] * 30 + ['Norte'] * 30, 'clima': ['úmido'] * 60,
                       'a': np.r_[rng.normal(0.5, 0.1, 30), rng.normal(0.5, 0.1, 30)]})
    df['b'] = df.a + np.where(df.regiao == 'Sul', 0.2, -0.3)
    q = quadro(df, [('KGE', 'a', 'b', 0.05, False)], ['regiao', 'clima'])
    assert q.set_index('valor').loc['Norte', 'situacao'] == 'veto' and q.set_index('valor').loc['Sul', 'situacao'] == 'melhora'
    print('sintético do D35 do SAB_V2: ok', flush=True)


if __name__ == '__main__':
    sintetico()
    if os.environ.get('D35V2_SINTETICO') != '1':
        sys.exit(main())
