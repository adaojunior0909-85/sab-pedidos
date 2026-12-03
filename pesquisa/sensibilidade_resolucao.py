# TESTE DE SENSIBILIDADE À RESOLUÇÃO: as comparações levam cada referência para a grade do SAB (0,1°) antes de tirar a
# média da região. Este teste refaz a média de CADA referência, em CADA variável e em CADA mês usado nas comparações,
# na RESOLUÇÃO NATIVA da própria fonte (a projeção e o pixel dela), nas mesmas regiões e com a mesma máscara de pixels
# entregues, e mede quanto o valor da referência muda. Como viés = SAB − referência, a mudança no viés é exatamente
# essa diferença. SÓ LEITURA no Earth Engine.
#   Fontes e períodos (os mesmos das comparações):
#     CHIRPS (0,05°)                chuva                           1981–2026
#     TerraClimate (1/24°)          as 10 variáveis                 1961–2025
#     MODIS Terra MOD11A2 (1 km)    LST de dia                      set e out de 2003–2026
#     MODIS Aqua MYD11A2 (1 km)     LST de dia e de noite           2016–2021
#     MODIS MOD16A2GF (500 m)       ET                              2016–2021
#     SMAP SPL3SMP_E (9 km)         umidade 0–5 cm                  2016–2021
#     GLDAS-2.1 (0,25°)             as 16 variáveis                 2022–2026 (meses da parte B)
# REGRA FIXADA ANTES DE RODAR (25/11/2026): a resolução é IRRELEVANTE para uma fonte/variável/região se o percentil 95
#   de |nativa − grade do SAB| nos meses for no máximo 1/5 da tolerância das comparações (somas: 1% do valor; Tmax/Tmin
#   e temperaturas: 0,1 °C; UR: 0,6 p.p.; VPD: 0,02 kPa; radiação: 0,1 MJ/m²/dia; vento: 0,04 m/s; umidade do solo:
#   0,004 m³/m³). Se passar disso, o resultado da comparação é refeito com a média nativa e as duas ficam registradas.
#     python pesquisa/sensibilidade_resolucao.py    (retomável; TEMPO_MAX_MIN limita: sai com código 3 se faltar)
import glob
import os
import sys
import time
from datetime import date, timedelta

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import ee  # noqa: E402
import validar_historico as vh  # noqa: E402  (inicia o Earth Engine; TerraClimate e CHIRPS)
from hindcast import UF_REGIAO  # noqa: E402

vm, v, sp = vh.vm, vh.v, vh.sp
SAIDA = os.path.join(AQUI, 'resultados_resolucao')


def tol(var):
    if var in vm.SOMA or var in vh.SOMA or var in ('pr_chirps', 'et_mod16'):
        return ('%', 1.0)
    return ('unid', {'tmax_C': 0.1, 'tmin_C': 0.1, 'tsolo_C': 0.1, 'tfolha_C': 0.1, 'lst_dia_C': 0.1, 'lst_noite_C': 0.1,
                     'RH': 0.6, 'vpd': 0.02, 'rs': 0.1, 'u2': 0.04, 'soil_moisture_0_5cm_m3_m3': 0.004,
                     'soil_moisture_0_100cm_m3_m3': 0.004, 'smap_0_5cm': 0.004, 'agua_solo': None}.get(var))


LOTE_UF = 3   # estados por pedido na escala nativa (1 nas fontes de 1 km e 500 m)
ENSAIO = os.environ.get('RESOLUCAO_ENSAIO') == '1'
# [02/12, decisão do responsável no cartão "Amostra de 12 meses por fonte"] o MODIS custa 22–64 min por mês no Earth
# Engine (ensaio de 02/12); Terra, Aqua e MOD16 entram com 12 meses espalhados igualmente no período, não todos
AMOSTRA = {'modis_terra_lst': 12, 'modis_aqua_lst': 12, 'modis_mod16_et': 12}


def amostra(nome, anos, meses):
    todos = [(a, m) for a in anos for m in meses]
    k = AMOSTRA.get(nome)
    if not k or k >= len(todos):
        return set(todos)
    return {todos[round(i * (len(todos) - 1) / (k - 1))] for i in range(k)}   # [02/12] ensaio: 1 mês de cada fonte, sem gravar o resultado


def tentar(rotulo, fn, n=4):
    """[02/12, auditoria item 3] Repete só o pedido que falhou (não o mês todo); None depois de n tentativas."""
    for t in range(n):
        try:
            t0 = time.time()
            r = fn()
            if time.time() - t0 > 120:
                print(f'   {rotulo}: {time.time() - t0:.0f} s', flush=True)
            return r
        except Exception as e:  # noqa: BLE001
            print(f'   ⚠️ {rotulo}: {str(e)[:150]}', flush=True)
            time.sleep(15 * (t + 1))
    return None


def duas_escalas(img, nativa, regs, lote=LOTE_UF, rotulo=''):
    """Média de cada região na grade do SAB e na projeção nativa da fonte.
    [02/12] A escala nativa sai por estado (média e número de pixels, poucos estados por pedido) e as regiões e o Brasil
    são a média ponderada pelos pixels dos seus estados. [02/12, auditoria item 3] Cada pedido (a grade; cada lote de
    estados) tem as suas tentativas: um estado que não fecha fica de fora sozinho (e a região dele fica sem valor
    nativo nesse mês), em vez de perder o mês inteiro. Devolve também a lista dos estados pulados."""
    m = img.updateMask(v.ENTREGUE)
    g = tentar(f'{rotulo} grade', lambda: m.reduceRegions(collection=regs, reducer=ee.Reducer.mean(), crs=sp.CRS,
                                                          crsTransform=sp.TRANSFORM, tileScale=16)
               .map(lambda f: f.setGeometry(None)).getInfo())
    if g is None:
        return None, None, ['(grade)']
    por_g = {}
    for f in g['features']:
        p = dict(f['properties'])
        por_g[p['regiao']] = p
    bandas = m.bandNames().getInfo()
    red = ee.Reducer.mean().combine(ee.Reducer.count(), sharedInputs=True)
    ufs = regs.filter(ee.Filter.stringStartsWith('regiao', 'UF '))
    nomes = ufs.aggregate_array('regiao').getInfo()
    por_uf, pulados = {}, []
    for i in range(0, len(nomes), lote):
        sel = nomes[i:i + lote]
        lote_fc = ufs.filter(ee.Filter.inList('regiao', sel))
        r = tentar(f'{rotulo} {", ".join(sel)}', lambda: m.reduceRegions(collection=lote_fc, reducer=red, crs=nativa,
                                                                          tileScale=16)
                   .map(lambda f: f.setGeometry(None)).getInfo())
        if r is None:
            pulados += sel
            continue
        for f in r['features']:
            p = dict(f['properties'])
            por_uf[p['regiao']] = p
    return por_g, agregar_nativa(por_uf, bandas, pulados), pulados


def agregar_nativa(por_uf, bandas, pulados=()):
    """{'UF x': {b_mean, b_count}} -> {regiao: {b: média}} para os estados, as 5 regiões e o Brasil (ponderada).
    Região (e o Brasil) com estado pulado fica sem valor nativo: média de parte dos estados não é a mesma média."""
    out, soma = {}, {}
    sem = {UF_REGIAO.get(u[3:]) for u in pulados} | ({'Brasil'} if pulados else set())
    # [03/12, achado] com UMA banda só, a grade sai do Earth Engine com o nome do redutor ('mean', como nos CSV do
    # CHIRPS, do MODIS Terra e do MOD16), e a nativa era guardada com o nome da banda: as duas não se encontravam e a
    # coluna "nativa" do MODIS Terra e do MOD16 ficava vazia mesmo quando o Earth Engine respondia. Agora, com uma
    # banda, a nativa sai como 'mean', e a leitura aceita '<banda>_mean' ou 'mean' (o nome muda com a versão da API)
    um = len(bandas) == 1
    for uf, p in por_uf.items():
        reg = UF_REGIAO.get(uf[3:])
        out[uf] = {'regiao': uf}
        for b0 in bandas:
            b = 'mean' if um else b0
            mu = p.get(f'{b0}_mean', p.get('mean') if um else None)
            n = p.get(f'{b0}_count', p.get('count') if um else None) or 0
            if mu is None or n == 0:
                continue
            out[uf][b] = mu
            for alvo in (reg, 'Brasil'):
                if alvo:
                    s = soma.setdefault(alvo, {}).setdefault(b, [0.0, 0])
                    s[0] += mu * n
                    s[1] += n
    for alvo, d in soma.items():
        if alvo not in sem:
            out[alvo] = {'regiao': alvo, **{b: s / n for b, (s, n) in d.items() if n}}
    return out


def mes_fim(ano, mes):
    return ee.Date.fromYMD(ano, mes, 1), ee.Date.fromYMD(ano, mes, 1).advance(1, 'month')


def fontes():
    """(nome, projeção nativa, anos, meses, função ano,mes -> imagem com as bandas de cada variável)."""
    tc = vh.TC
    chirps = vh.CHIRPS
    mod11, myd11 = ee.ImageCollection('MODIS/061/MOD11A2'), ee.ImageCollection('MODIS/061/MYD11A2')
    mod16 = ee.ImageCollection('MODIS/061/MOD16A2GF').select('ET')
    smap = ee.ImageCollection('NASA/SMAP/SPL3SMP_E/006').select('soil_moisture_am')
    ult_tc = int(v.ultimo(tc)[:4])

    def f_tc(a, m):
        ini, fim = mes_fim(a, m)
        i = ee.Image(tc.filterDate(ini, fim).first())
        return ee.Image.cat([i.select(bt).multiply(esc).rename(k) for k, (_, bt, esc, _) in vh.PARES.items()])

    def f_chirps(a, m):
        ini, fim = mes_fim(a, m)
        return chirps.filterDate(ini, fim).sum().rename('pr_chirps')

    def f_terra(a, m):
        ini, fim = mes_fim(a, m)
        return mod11.filterDate(ini, fim).select('LST_Day_1km').mean().multiply(0.02).subtract(273.15).rename('lst_dia_C')

    def f_aqua(a, m):
        ini, fim = mes_fim(a, m)
        c = myd11.filterDate(ini, fim)
        return ee.Image.cat([c.select('LST_Day_1km').mean().multiply(0.02).subtract(273.15).rename('lst_dia_C'),
                             c.select('LST_Night_1km').mean().multiply(0.02).subtract(273.15).rename('lst_noite_C')])

    def f_mod16(a, m):
        ini, fim = mes_fim(a, m)
        return mod16.filterDate(ini, fim).sum().multiply(0.1).rename('et_mod16')

    def f_smap(a, m):
        ini, fim = mes_fim(a, m)
        return smap.filterDate(ini, fim).mean().rename('smap_0_5cm')

    def f_gldas(a, m):
        d0 = date(a, m, 1)
        return vm.gldas_mes(d0.isoformat(), (d0 + timedelta(days=32)).replace(day=1).isoformat())

    fim_g = date.fromisoformat(v.ultimo(vm.GLDAS.filterDate('2026-01-01', '2027-01-01'))[:10])
    meses_g = [m for m in range(1, 13) if (date(2026, m, 1) + timedelta(days=32)).replace(day=1) <= fim_g + timedelta(days=1)]
    proj = lambda col, b: ee.Image(col.first()).select(b).projection()   # noqa: E731
    return [
        ('chirps', proj(chirps, 'precipitation'), range(1981, 2027), range(1, 13), f_chirps),
        ('terraclimate', proj(tc, 'pr'), range(1961, ult_tc + 1), range(1, 13), f_tc),
        ('modis_terra_lst', proj(mod11, 'LST_Day_1km'), range(2003, 2027), (9, 10), f_terra),
        ('modis_aqua_lst', proj(myd11, 'LST_Day_1km'), range(2016, 2022), range(1, 13), f_aqua),
        ('modis_mod16_et', proj(mod16, 'ET'), range(2016, 2022), range(1, 13), f_mod16),
        ('smap', proj(smap, 'soil_moisture_am'), range(2016, 2022), range(1, 13), f_smap),
        ('gldas', proj(vm.GLDAS, 'Tair_f_inst'), range(2022, 2027), meses_g, f_gldas),
    ]


def main():
    regs = v.regioes(com_ufs=True)
    ult_chirps = v.ultimo(vh.CHIRPS.filterDate('2026-01-01', '2027-01-01'))
    limite = time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    for nome, nativa, anos, meses, f in fontes():
        lote = 1 if nome.startswith('modis') else LOTE_UF
        if ENSAIO:
            a0, m0 = list(anos)[-1], list(meses)[0]
            t0 = time.time()
            g, n, pul = duas_escalas(f(a0, m0), nativa, regs, lote, f'{nome} {a0}-{m0:02d}')
            print(f'   ensaio {nome} {a0}-{m0:02d}: {time.time() - t0:.0f} s; '
                  + ('grade não fechou' if g is None else f'{len(n)} regiões nativas; estados pulados: {pul or "nenhum"}'),
                  flush=True)
            continue
        pasta = os.path.join(SAIDA, nome)
        os.makedirs(pasta, exist_ok=True)
        sel = amostra(nome, anos, meses)
        for ano in sorted({a for a, _ in sel}):
            arq = os.path.join(pasta, f'{ano}.csv')
            if os.path.exists(arq):
                continue
            if time.time() > limite:
                print('Tempo desta vez acabou; a próxima retoma daqui.')
                raise SystemExit(3)
            t0, linhas = time.time(), []
            for mes in meses:
                if (ano, mes) not in sel:
                    continue
                if nome == 'chirps' and f'{ano}-{mes:02d}-26' > ult_chirps:
                    continue                                    # CHIRPS ainda sem o mês inteiro
                img = f(ano, mes)
                g, n, pul = duas_escalas(img, nativa, regs, lote, f'{nome} {ano}-{mes:02d}')
                if pul:
                    with open(os.path.join(SAIDA, 'MESES_PULADOS.txt'), 'a', encoding='utf-8') as fp:
                        fp.write(f'{nome} {ano}-{mes:02d}: sem resultado (4 tentativas) em {", ".join(pul)}\n')
                if g is None:
                    continue
                for reg in g:
                    for var, val in g[reg].items():
                        if var in ('regiao', 'system:index'):
                            continue
                        linhas.append({'fonte': nome, 'variavel': var, 'regiao': reg, 'ano': ano, 'mes': mes,
                                       'grade_sab': val, 'nativa': n.get(reg, {}).get(var)})
            # [02/12] o ano fica marcado como feito mesmo sem linhas (todos os meses pulados): antes ele era refeito
            # em toda rodada e o MODIS Terra repetia 2003–2008 sem sair do lugar
            pd.DataFrame(linhas, columns=['fonte', 'variavel', 'regiao', 'ano', 'mes', 'grade_sab', 'nativa']) \
                .to_csv(arq, index=False)
            print(f'   {nome} {ano} pronto em {time.time() - t0:.0f} s', flush=True)
    resumo()


def sintetico():
    p = {'UF A': {'x_mean': 1.0, 'x_count': 1}, 'UF B': {'x_mean': 4.0, 'x_count': 3}}
    import hindcast as H
    ufs = list(H.UF_REGIAO.items())
    (a, ra), (b, rb) = ufs[0], next(x for x in ufs if x[1] == ufs[0][1] and x[0] != ufs[0][0])
    o = agregar_nativa({f'UF {a}': p['UF A'], f'UF {b}': p['UF B']}, ['x'])
    assert abs(o[ra]['mean'] - 3.25) < 1e-12 and abs(o['Brasil']['mean'] - 3.25) < 1e-12 and o[f'UF {a}']['mean'] == 1.0, o
    o1 = agregar_nativa({f'UF {a}': {'mean': 2.0, 'count': 1}, f'UF {b}': {'mean': 6.0, 'count': 3}}, ['lst_dia_C'])
    assert abs(o1[ra]['mean'] - 5.0) < 1e-12 and o1[f'UF {a}']['mean'] == 2.0, o1   # [03/12] uma banda: 'mean'/'count'
    pul = [f'UF {b}']
    o = agregar_nativa({f'UF {a}': p['UF A']}, ['x'], pul)
    assert ra not in o and 'Brasil' not in o and o[f'UF {a}']['mean'] == 1.0, o
    o2 = agregar_nativa({f'UF {a}': {'x_mean': 1.0, 'x_count': 1, 'y_mean': 5.0, 'y_count': 1}}, ['x', 'y'])
    assert o2[f'UF {a}'] == {'regiao': f'UF {a}', 'x': 1.0, 'y': 5.0}, o2          # duas bandas: nome da banda      # região com estado pulado: sem valor
    a_ = amostra('modis_aqua_lst', range(2016, 2022), range(1, 13))
    assert len(a_) == 12 and (2016, 1) in a_ and (2021, 12) in a_, sorted(a_)
    assert len(amostra('modis_terra_lst', range(2003, 2027), (9, 10))) == 12 and len(amostra('chirps', range(1981, 1983), range(1, 13))) == 24
    print('✅ teste sintético da resolução: ok (média ponderada pelos pixels dos estados; estado pulado tira a região)',
          flush=True)


def resumo():
    arqs = sorted(glob.glob(os.path.join(SAIDA, '*', '*.csv')))
    df = pd.concat(pd.read_csv(a) for a in arqs).dropna(subset=['grade_sab', 'nativa'])
    L = ['# Sensibilidade à resolução: cada referência na grade do SAB (0,1°) × na resolução nativa', '',
         'Diferença = nativa − grade do SAB, na média mensal de cada região (a mesma máscara de pixels entregues). '
         'Somas em % do valor; o resto na unidade da variável. Regra fixada antes de rodar: irrelevante se o '
         'percentil 95 de |diferença| ≤ 1/5 da tolerância das comparações (cabeçalho do script).', '',
         '| Fonte | Variável | Região | Meses | Mediana da diferença | P95 de \\|diferença\\| | Limite | Resultado |',
         '|---|---|---|---|---|---|---|---|']
    relevantes, ufs = [], []
    # [02/12, auditoria item 3] fonte com meses faltando não ganha "irrelevante": o total esperado é o maior número de
    # meses que alguma região/variável da fonte teve na grade (o calendário da fonte)
    esperado = df.groupby(['fonte', 'variavel', 'regiao']).size().groupby('fonte').max().to_dict()
    for (fonte, var, reg), g in df.groupby(['fonte', 'variavel', 'regiao']):
        tipo, lim = tol(var)
        d = (100 * (g.nativa / g.grade_sab - 1)).where(g.grade_sab.abs() > 1e-6) if tipo == '%' else g.nativa - g.grade_sab
        d = d.dropna()
        p95, med = d.abs().quantile(0.95), d.median()
        if len(d) < esperado.get(fonte, 0):
            res = f'⏳ incompleto ({len(d)} de {esperado[fonte]} meses)'
        elif lim is None:
            res = 'só correlação (unidade diferente)'
        elif p95 <= lim:
            res = '✅ irrelevante'
        else:
            res = '⚠️ relevante'
            relevantes.append(f'{fonte}/{var}/{reg}')
        un = '%' if tipo == '%' else ''
        if reg.startswith('UF '):
            ufs.append(res.startswith('✅'))
            continue
        L.append(f'| {fonte} | {var} | {reg} | {len(d)} | {med:+.3f}{un} | {p95:.3f}{un} | '
                 f'{"-" if lim is None else f"{lim}{un}"} | {res} |')
    L += ['', 'MODIS Terra, Aqua e MOD16: amostra de 12 meses espalhados no período (decisão do responsável em 02/12; '
          'o mês custa 22–64 min no Earth Engine).']
    L += ['', f'**Nos 27 estados** (fora da tabela; todos no CSV): {sum(ufs)} de {len(ufs)} combinações irrelevantes.']
    L += ['', '**Onde a resolução pesa:** ' + ('; '.join(relevantes) if relevantes else 'em nenhuma combinação.')]
    arq_p = os.path.join(SAIDA, 'MESES_PULADOS.txt')
    if os.path.exists(arq_p):
        pul = sorted(set(open(arq_p, encoding='utf-8').read().splitlines()))
        L += ['', f'**Meses ou estados que o Earth Engine não fechou** ({len(pul)}; a fonte fica "incompleta" onde faltam):', '']
        L += [f'- {x}' for x in pul]
    for fonte in ('modis_terra_lst', 'modis_aqua_lst', 'modis_mod16_et', 'smap', 'gldas'):
        if fonte not in set(df.fonte):
            L += ['', f'**{fonte}: ainda sem nenhum mês medido** (não entra como irrelevante).']
    with open(os.path.join(SAIDA, 'RESULTADOS.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print('\n'.join(L[-3:]))


if __name__ == '__main__':
    sintetico()
    main()
