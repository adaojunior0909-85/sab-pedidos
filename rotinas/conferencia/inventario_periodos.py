# INVENTÁRIO DOS PERÍODOS DE CADA FONTE (emenda 12 do D37, 07/12/2026, autorizada pelo responsável: "Sim, pode aplicar
# tudo"). Só LÊ o Earth Engine (nenhuma gravação). Para cada coleção usada nas validações: primeira e última data, e os
# meses sem nenhuma imagem ou com menos imagens do que o esperado (dentro do próprio período). Serve para:
#   - cada variável usar o MÁXIMO de dados da própria fonte (emenda 12: sem corte comum; mês sem dado fica de fora em
#     silêncio, e o inventário diz quais foram);
#   - saber quando 2026 fecha (janeiro de 2027) e refazer as medidas anuais.
# Saídas: registro/INVENTARIO_PERIODOS.md e rotinas/conferencia/periodos.json.
#   python rotinas/conferencia/inventario_periodos.py           (INVENTARIO_SINTETICO=1: só o teste sintético)
import calendar
import json
import os
import sys
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
for p in (RAIZ, os.path.join(RAIZ, 'pesquisa'), os.path.join(RAIZ, 'pesquisa', 'chuva')):
    sys.path.insert(0, p)
BRT = timezone(timedelta(hours=-3))

# (nome, coleção, imagens esperadas por dia (None = não confere contagem), variáveis do SAB que ela valida, desde)
FONTES = [
    ('SAB (SAB_V1, sem a previsão)', 'SAB', 1, 'todas', 1961),
    ('ERA5-Land diário', 'ECMWF/ERA5_LAND/DAILY_AGGR', 1, 'base de 2026; T e U', 1950),
    ('ERA5-Land por hora', 'ECMWF/ERA5_LAND/HOURLY', 24, 'janela do dia (D20)', 1950),
    ('GLDAS 2.0 (Noah, 3 h)', 'NASA/GLDAS/V20/NOAH/G025/T3H', 8, 'umidade e temperatura do solo (U, S)', 1948),
    ('GLDAS 2.1 (Noah, 3 h)', 'NASA/GLDAS/V021/NOAH/G025/T3H', 8, 'umidade e temperatura do solo (U, S)', 2000),
    ('SMAP L3 (SPL3SMP_E)', 'NASA/SMAP/SPL3SMP_E/006', 1, 'umidade volumétrica do solo (U)', 2015),
    ('SMAP L4 (SPL4SMGP, 3 h)', 'NASA/SMAP/SPL4SMGP/008', 8, 'umidade volumétrica do solo (U)', 2015),
    ('MODIS MOD11A2 (8 dias)', 'MODIS/061/MOD11A2', None, 'temperatura da folha (S)', 2000),
    ('MODIS MOD16A2GF (8 dias)', 'MODIS/061/MOD16A2GF', None, 'evapotranspiração real (T4)', 2000),
    ('CHIRPS diário', 'UCSB-CHG/CHIRPS/DAILY', 1, 'precipitação (D23 emenda 1)', 1981),
    ('PERSIANN-CDR', 'NOAA/PERSIANN-CDR', 1, 'precipitação (D23 emenda 1)', 1983),
    ('IMERG V07 (meia hora)', 'NASA/GPM_L3/IMERG_V07', 48, 'precipitação (D23 emenda 1)', 1998),
    ('BR-DWGD (Xavier)', 'projects/ee-alexandrexavier/assets/BR-DWGD', None, 'base do SAB 1961–2025', 1961),
]


def resumo_meses(contagens, esperado):
    """contagens: {'AAAA-MM': n}. Devolve (meses sem imagem, meses incompletos) dentro do período da fonte."""
    vazios, incompletos = [], []
    for m, n in sorted(contagens.items()):
        if n == 0:
            vazios.append(m)
        elif esperado:
            a, mm = map(int, m.split('-'))
            if n < esperado * calendar.monthrange(a, mm)[1]:
                incompletos.append(f'{m} ({n})')
    return vazios, incompletos


def faixas(meses):
    """['2001-01','2001-02','2001-05'] → '2001-01 a 2001-02; 2001-05' (para ler no celular)."""
    if not meses:
        return '—'
    idx = [int(m[:4]) * 12 + int(m[5:7]) - 1 for m in meses]
    out, ini = [], 0
    for k in range(1, len(idx) + 1):
        if k == len(idx) or idx[k] != idx[k - 1] + 1:
            a, b = meses[ini], meses[k - 1]
            out.append(a if a == b else f'{a} a {b}')
            ini = k
    return '; '.join(out)


def consultar():
    import ee
    import sab_pedido as sp
    ee.Initialize(project=sp.PROJETO)
    res = {}
    for nome, cid, esp, uso, desde in FONTES:
        try:
            col = ee.ImageCollection(sp.SAB if cid == 'SAB' else cid)
            if cid == 'SAB':
                col = col.filter(ee.Filter.stringStartsWith('versao', 'provisoria_gfs').Not())
            ini = ee.Date(col.aggregate_min('system:time_start')).format('YYYY-MM-dd').getInfo()
            fim = ee.Date(col.aggregate_max('system:time_start')).format('YYYY-MM-dd').getInfo()
            a0, a1 = int(ini[:4]), int(fim[:4])
            cont = {}
            def contar(ano, col=col):
                def um(m):                                    # o Earth Engine quer função de UM argumento (07/12)
                    d0 = ee.Date.fromYMD(ano, m, 1)
                    return col.filterDate(d0, d0.advance(1, 'month')).size()
                return ee.List.sequence(1, 12).map(um)
            for a in range(a0, a1 + 1):                      # um pedido por ano (pedidos pequenos)
                ns = contar(a).getInfo()
                for m, n in enumerate(ns, 1):
                    chave = f'{a}-{m:02d}'
                    if ini[:7] <= chave <= fim[:7]:
                        cont[chave] = int(n)
            vaz, inc = resumo_meses(cont, esp)
            res[nome] = {'colecao': cid, 'inicio': ini, 'fim': fim, 'uso': uso, 'meses_sem_imagem': vaz,
                         'meses_incompletos': inc}
            print(f'   {nome}: {ini} a {fim}; {len(vaz)} meses sem imagem; {len(inc)} incompletos', flush=True)
        except Exception as e:  # noqa: BLE001
            res[nome] = {'colecao': cid, 'erro': str(e)[:200], 'uso': uso}
            print(f'   ⚠️ {nome}: {str(e)[:150]}', flush=True)
    return res


def estacoes():
    """Fontes de estações (sem baixar nada): anos dos ZIPs das automáticas do INMET listados no código."""
    out = {}
    try:
        import d24_automaticas as A24
        anos = sorted(int(a) for a in A24.IDS)
        out['INMET automáticas (ZIPs anuais, Drive)'] = {'inicio': str(anos[0]), 'fim': f'{anos[-1]} (parcial até o último ZIP)',
                                                       'uso': 'M1 e P1 (todas as variáveis medidas)'}
    except Exception as e:  # noqa: BLE001
        out['INMET automáticas (ZIPs anuais, Drive)'] = {'erro': str(e)[:150]}
    return out


def escrever(res):
    agora = datetime.now(BRT)
    L = [f'# Inventário dos períodos de cada fonte ({agora:%d/%m/%Y %H:%M}, Brasília)', '',
         'Gerado por `rotinas/conferencia/inventario_periodos.py` (emenda 12 do D37; só leitura do Earth Engine). Regra: '
         'cada variável usa o máximo de dados da própria fonte, sem corte comum; mês sem imagem fica de fora em '
         'silêncio e aparece aqui. 2026 está parcial: as medidas anuais de 2026 são refeitas em janeiro de 2027.', '',
         '| Fonte | Início | Fim | Usada em | Meses sem imagem | Meses incompletos |', '|---|---|---|---|---|---|']
    for nome, r in res.items():
        if 'erro' in r:
            L.append(f'| {nome} | — | — | {r.get("uso", "")} | não respondeu: {r["erro"][:80]} | — |')
            continue
        inc = r.get('meses_incompletos', [])
        L.append(f'| {nome} | {r["inicio"]} | {r["fim"]} | {r.get("uso", "")} | {faixas(r.get("meses_sem_imagem", []))} | '
                 f'{len(inc)}{": " + "; ".join(inc[:6]) + (" …" if len(inc) > 6 else "") if inc else ""} |')
    open(os.path.join(RAIZ, 'registro', 'INVENTARIO_PERIODOS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    json.dump({'gerado': agora.isoformat(timespec='minutes'), 'fontes': res},
              open(os.path.join(AQUI, 'periodos.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    print('\n'.join(L), flush=True)


def _teste_sintetico():
    v, i = resumo_meses({'2024-02': 29, '2024-03': 0, '2024-04': 29, '2024-05': 31}, 1)
    assert v == ['2024-03'] and i == ['2024-04 (29)'], (v, i)
    assert resumo_meses({'2024-01': 240}, 8) == ([], ['2024-01 (240)'])
    assert resumo_meses({'2024-01': 3}, None) == ([], [])
    assert faixas(['2001-01', '2001-02', '2001-05', '2001-12', '2002-01']) == '2001-01 a 2001-02; 2001-05; 2001-12 a 2002-01'
    print('inventário: teste sintético ok', flush=True)


if __name__ == '__main__':
    _teste_sintetico()
    if os.environ.get('INVENTARIO_SINTETICO') == '1':
        sys.exit(0)
    r = consultar()
    r.update(estacoes())
    escrever(r)
    sys.exit(0)
