"""Teste sintético das saídas do controle (D39 §2b): REPROVADOS.csv, contagem final e fichas das fontes. Escrito ANTES do
código (regra 5). Usa a rede sintética do teste_etapas_fase1_d39.py, rodada com completa=True.

[23/12/2026] "Pode" do responsável de 23/12/2026 04:44:35 UTC ("Saídas do controle"): "escrever o código do REPROVADOS.csv
(com o que sai em todas as etapas, também pela OM-1 e pela COD-1), da contagem final por variável, região e década e das
fichas das fontes, com o efeito na validação com e sem a fonte, como no D39 §2b." Sem Earth Engine, sem rede, sem dado real.

Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_saidas_d39.py   (saída 0 só se tudo passar)
"""
import copy
import csv
import os
import sys
import tempfile
from datetime import date, timedelta

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import encadeamento_volume_d39 as V                                                   # noqa: E402
import saidas_d39 as S                                                                # noqa: E402
import teste_etapas_fase1_d39 as TF                                                   # noqa: E402

P, TX = TF.P, TF.TX
FALHAS, OK = [], []
REGRAS = copy.deepcopy(TF.REGRAS)
REGRAS['saídas'] = {'ano_inicial': 1961, 'ano_final': 2025, 'autor_pluviômetros': 15116,
                    'autor_estações_meteorológicas': 1252}


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:500])


def prepara():
    ent = TF.base()
    ev = TF.volume(ent)
    fase = V.fase1(ev, REGRAS, completa=True)
    assert fase['estado'] == 'completo', fase['parada']
    ana = next(c for c in ent['cadastro'] if c['estação'] == 'E01')['rede']
    leitura = {'cadastro': ev['cadastro'], 'séries': ev['séries'],
               'janela_das_automáticas': ev['janela_das_automáticas'], 'repetidas_do_ghcnd': [
        {'estação': 'G8', 'rede': 'GHCN-Daily', 'regra': 'OM-1', 'rede_do_par': ana, 'estação_do_par': 'E00',
         'dias_retirados': {P: {2003: 4}}},
        {'estação': 'G9', 'rede': 'GHCN-Daily', 'regra': 'COD-1', 'rede_do_par': ana, 'estação_do_par': 'E01',
         'dias_retirados': {P: {2003: 10, 2004: 3}, TX: {2003: 2}}}],
               # [23/12/2026] AI-1: a tabela da leitura; só os dias retirados viram linha
               'postos_da_ANA_do_INMET': [
        {'rede': ana, 'posto': 'E03', 'rede_do_par': 'INMET convencional', 'convencional': 'E00', 'distância_km': 4.0,
         'faixa': 'de 1 a 10 km', 'dias_retirados_por_ano': {2003: 6, 2004: 2}, 'dias_retirados': 8, 'dias_que_ficam': 1},
        {'rede': ana, 'posto': 'E04', 'rede_do_par': 'INMET convencional', 'convencional': 'E00', 'distância_km': 0.4,
         'faixa': 'até 1 km', 'dias_retirados_por_ano': {}, 'dias_retirados': 0, 'dias_que_ficam': 9}]}
    return ent, ev, fase, leitura


def linhas_de(rows, etapa, est=None, var=None):
    return [r for r in rows if r['etapa'] == etapa and (est is None or r['estação'] == est)
            and (var is None or r['variável'] == var)]


def t_reprovados(ent, ev, fase, leitura):
    rows = S.reprovados(leitura, fase, ev['coordenadas'], REGRAS)
    confere('colunas', rows and all(list(r) == S.COLUNAS for r in rows))
    confere('coordenada: F1, fora do Brasil a mais de 50 km, sai como metadado',
            [r['código'] for r in linhas_de(rows, 'coordenada')] == ['metadado']
            and linhas_de(rows, 'coordenada')[0]['estação'] == 'F1', linhas_de(rows, 'coordenada'))
    teste = {r['estação'] for r in linhas_de(rows, 'estações de teste')}
    confere('estações de teste listadas', teste == {'01547112', 'T9'}, teste)
    gem = linhas_de(rows, 'rede guardada')
    confere('gêmea da guardada G2 (RG-6)', [r['estação'] for r in gem] == ['G2'] and 'G1' in gem[0]['motivo'], gem)
    confere('ilha A302', [r['estação'] for r in linhas_de(rows, 'ilhas')] == ['A302'])
    om = linhas_de(rows, 'leitura', 'G8')
    confere('OM-1: uma linha, duplicata', [(r['dias'], r['código']) for r in om] == [(4, 'duplicata')] and 'OM-1' in om[0]['motivo'], om)
    sem = linhas_de(rows, 'cadastro')
    confere('série sem linha no cadastro (SEM) deixa rastro', [(r['estação'], r['variável'], r['código'], r['dias'])
                                                               for r in sem] == [('SEM', P, 'metadado', 1)], sem)
    cod = linhas_de(rows, 'leitura', 'G9')
    confere('COD-1: uma linha por variável e ano, com os dias', sorted((r['variável'], r['dias']) for r in cod)
            == [(P, 3), (P, 10), (TX, 2)] and all(r['código'] == 'duplicata' and 'COD-1' in r['motivo'] for r in cod), cod)
    ai = [r for r in linhas_de(rows, 'leitura') if 'AI-1' in r['motivo']]
    confere('AI-1: uma linha por ano, duplicata, com o par; posto sem dia retirado não entra',
            sorted((r['estação'], r['variável'], r['dias'], r['código']) for r in ai)
            == [('E03', P, 2, 'duplicata'), ('E03', P, 6, 'duplicata')]
            and all('INMET convencional:E00' in r['motivo'] for r in ai), ai)
    dup = fase['etapas']['duplicatas']['séries_retiradas']
    d_rows = linhas_de(rows, 'duplicatas')
    confere('duplicatas: as séries retiradas, uma linha cada', len(d_rows) == len(dup) > 0
            and {(r['estação'], r['data_inicial'], r['data_final']) for r in d_rows}
            == {(x['estação'], x['data_inicial'].isoformat(), x['data_final'].isoformat()) for x in dup}, (d_rows[:3], dup[:3]))
    s_e01 = leitura['séries'][next(k for k in leitura['séries'] if k[1] == 'E01' and k[2] == P)]
    def com_valor(s, a, b):                                                              # noqa: E306
        return int(((s.dia >= a.toordinal()) & (s.dia <= b.toordinal()) & ~np.isnan(s.valor)).sum())
    dup_dias = sum(r['dias'] for r in d_rows)
    esp_dup = sum(com_valor(leitura['séries'][(x['rede'], x['estação'], x['variável'])], x['data_inicial'], x['data_final'])
                  for x in dup)
    confere('duplicatas: dias são os dias com valor, não os do calendário', dup_dias == esp_dup > 0, (dup_dias, esp_dup))
    # DS-1 e 18-A injetadas numa cópia (a rede sintética não gera trecho com defasagem)
    rede_e01 = next(c['rede'] for c in leitura['cadastro'] if c['estação'] == 'E01')
    f2 = dict(fase, etapas=dict(fase['etapas']))
    des = dict(fase['etapas']['deslocamento'])
    ini, fim = date(2003, 2, 1), date(2003, 2, 28)
    des['marcas'] = [{'estação': 'E01', 'rede': rede_e01, 'início': ini, 'fim': fim, 'código': 'defasagem'}]
    des['datas_repetidas'] = [{'estação': 'E01', 'rede': rede_e01, 'datas_sem_valor': 2, 'leituras_retiradas': 4}]
    f2['etapas']['deslocamento'] = des
    r2 = S.reprovados(leitura, f2, ev['coordenadas'], REGRAS)
    ds = [r for r in linhas_de(r2, 'DS-1')]
    confere('DS-1: trecho com os dias com valor, e a data repetida (18-A)',
            sorted((r['dias'], r['data_inicial'], r['código']) for r in ds)
            == sorted([(com_valor(s_e01, ini, fim), '2003-02-01', 'defasagem'), (2, '', 'defasagem')]), ds)
    mh = linhas_de(rows, 'janela do dia')
    aviso = [a for a in fase['avisos'] if a.startswith('janela das automáticas:')]
    n_aviso = int(aviso[0].split(': ')[1].split()[0]) if aviso else 0
    confere('janela do dia (MH-1): os dias com valor, com as datas', 0 < sum(r['dias'] for r in mh) <= n_aviso
            and all(r['data_inicial'] and r['data_final'] for r in mh)
            and sum(r['dias'] for r in mh) == sum(len(x['dias']) for x in fase['etapas']['horas_do_dia']), (mh[:2], n_aviso))
    t9 = [r for r in linhas_de(rows, 'estações de teste', 'T9')]
    s_t9 = leitura['séries'][next(k for k in leitura['séries'] if k[1] == 'T9')]
    confere('saída da estação inteira: uma linha por variável, com os dias com valor',
            [(r['variável'], r['dias']) for r in t9] == [(P, int((~np.isnan(s_t9.valor)).sum()))], t9)
    k1 = linhas_de(rows, 'tamanho mínimo', 'K1')
    confere('tamanho mínimo com os dias com valor que saem', len(k1) == 1 and k1[0]['dias'] > 0, k1)
    confere('todas as linhas com dias com valor', all(isinstance(r['dias'], int) for r in rows), [r for r in rows
            if not isinstance(r['dias'], int)][:3])
    # QC: cada dia tirado (reprovado ou sem dado) está em exatamente uma faixa, e nada mais
    tiram = set(REGRAS['tamanho_mínimo']['ações_que_tiram_o_dia'])
    esperado = sorted((x['estação'], x['variável'], x['teste'], x['código'], x['data_inicial'] + timedelta(days=i))
                      for x in fase['etapas']['qc'].linhas() if x['ação'] in tiram
                      for i in range((x['data_final'] - x['data_inicial']).days + 1))
    obtido = []
    for r in linhas_de(rows, 'QC'):
        a, b = date.fromisoformat(r['data_inicial']), date.fromisoformat(r['data_final'])
        teste_ = r['motivo'].split(';')[0]
        obtido += [(r['estação'], r['variável'], teste_, r['código'], a + timedelta(days=i)) for i in range((b - a).days + 1)]
        confere('QC: dias da faixa', r['dias'] == (b - a).days + 1)
    confere('QC: os mesmos dias tirados, sem repetir', sorted(obtido) == esperado and len(esperado) > 0,
            (len(obtido), len(esperado)))
    tam = [(t['estação'], t['variável']) for t in fase['etapas']['tamanho_mínimo'] if not t['entra_na_grade']]
    confere('tamanho mínimo: cada (estação, variável) fora', sorted((r['estação'], r['variável'])
                                                                for r in linhas_de(rows, 'tamanho mínimo')) == sorted(tam)
            and ('K1', P) in tam, tam[:5])
    extra = S.reprovados(leitura, fase, ev['coordenadas'], REGRAS,
                         pelas_camadas=[{'rede': 'GHCN-Daily', 'estação': 'Z1', 'variável': P, 'fonte': 'GHCN-Daily (B)'}])
    cam = linhas_de(extra, 'camadas')
    confere('camadas: entrada opcional', len(cam) == 1 and cam[0]['código'] == 'camadas' and 'GHCN-Daily (B)' in cam[0]['motivo'],
            cam)
    f3 = dict(fase, etapas=dict(fase['etapas'], cópias={'séries_retiradas': [                # nº 496: as cópias a mais de 1 km
        {'estação': 'E02', 'rede': 'ANA telemétrica', 'variável': P, 'data_inicial': date(2003, 1, 5), 'data_final': date(2003, 3, 1),
         'dias': 12, 'teste': 'cópias', 'ação': 'reprovado', 'código': 'cópia', 'marcado_por': 'ANA convencional:E00'}]}))
    cop = linhas_de(S.reprovados(leitura, f3, ev['coordenadas'], REGRAS), 'cópias')
    confere('cópias a mais de 1 km: uma linha por série, duplicata, com o par, as datas e os dias',
            [(r['rede'], r['estação'], r['variável'], r['código'], r['data_inicial'], r['data_final'], r['dias']) for r in cop]
            == [('ANA telemétrica', 'E02', P, 'duplicata', '2003-01-05', '2003-03-01', 12)]
            and 'ANA convencional:E00' in cop[0]['motivo'] and 'nº 496' in cop[0]['motivo'], cop)
    sem = dict(fase, etapas={k: v for k, v in fase['etapas'].items() if k != 'cópias'})
    confere('cópias: sem a etapa, nenhuma linha', linhas_de(S.reprovados(leitura, sem, ev['coordenadas'], REGRAS), 'cópias') == [])
    confere('ordem fixa e sem linha repetida', rows == S.reprovados(leitura, fase, ev['coordenadas'], REGRAS)
            and len({tuple(r.values()) for r in rows}) == len(rows))
    with tempfile.TemporaryDirectory() as d:
        arq = os.path.join(d, 'REPROVADOS.csv')
        S.gravar_csv(rows, arq)
        with open(arq, encoding='utf-8', newline='') as f:
            lido = list(csv.DictReader(f))
        confere('CSV com as colunas e as linhas', len(lido) == len(rows) and list(lido[0]) == S.COLUNAS)


def t_contagem(ent, ev, fase, leitura):
    cont = S.contagem(leitura, fase, REGRAS)
    grade = fase['séries_da_grade']
    g1 = ('G1' in {k[1] for k in grade})
    confere('a chave séries_da_grade sem a guardada', not g1 and len(grade) > 0)
    reg = {c['estação']: c.get('região') for c in ev['cadastro']}

    def dec(dias):
        out = set()
        for d in dias.tolist():
            y = date.fromordinal(d).year
            if 1961 <= y <= 2025:
                a = 1961 + 10 * ((y - 1961) // 10)
                out.add(f'{a}–{min(a + 9, 2025)}')
        return out
    antes, depois = {}, {}
    for (_r, est, var), s in ev['séries'].items():
        for x in dec(s.dia[~np.isnan(s.valor)]):
            antes.setdefault((var, reg.get(est), x), set()).add((_r, est))
    for (r, est, var), s in grade.items():
        for x in dec(s.dia[~np.isnan(s.valor)]):
            depois.setdefault((var, reg[est], x), set()).add((r, est))
    obt = {(c['variável'], c['região'], c['década']): (c['antes'], c['depois']) for c in cont['por_década']}
    esp = {k: (len(antes.get(k, ())), len(depois.get(k, ()))) for k in set(antes) | set(depois)}
    confere('contagem por variável, região e década', obt == esp, (sorted(obt.items(), key=str)[:4], sorted(esp.items(), key=str)[:4]))
    tot = {t['grupo']: t for t in cont['total']}
    pluv = len({k[:2] for k in grade if k[2] == P and dec(grade[k].dia[~np.isnan(grade[k].valor)])})
    met = len({k[:2] for k in grade if k[2] != P and dec(grade[k].dia[~np.isnan(grade[k].valor)])})
    confere('total de pluviômetros e o ganho sobre o autor, com valor e %', tot['pluviômetros']['depois'] == pluv
            and tot['pluviômetros']['autor'] == 15116 and tot['pluviômetros']['ganho'] == pluv - 15116
            and abs(tot['pluviômetros']['ganho_%'] - 100 * (pluv - 15116) / 15116) < 1e-9, tot.get('pluviômetros'))
    confere('total de estações meteorológicas', tot['estações meteorológicas']['depois'] == met
            and tot['estações meteorológicas']['autor'] == 1252, tot.get('estações meteorológicas'))
    fora = [{'rede': k[0], 'estação': k[1], 'variável': P, 'fonte': 'x'} for k in ev['séries']
            if k[1] == 'E02' and k[2] == P]
    c2 = S.contagem(leitura, fase, REGRAS, pelas_camadas=fora)
    t2 = {t['grupo']: t for t in c2['total']}
    confere('o que o teste das camadas deixa fora sai do "depois" e do ganho', t2['pluviômetros']['depois'] == pluv - 1
            and t2['pluviômetros']['ganho'] == pluv - 1 - 15116 and t2['pluviômetros']['antes'] == tot['pluviômetros']['antes'],
            t2['pluviômetros'])


def t_fichas(ent, ev, fase, leitura):
    rows = S.reprovados(leitura, fase, ev['coordenadas'], REGRAS)
    ana = next(c for c in ent['cadastro'] if c['estação'] == 'E01')['rede']
    camada = {(c['rede'], c['estação']): ('B' if c['rede'] == ana else 'A') for c in ev['cadastro']}
    tabela = [{'variável': P, 'fonte': f'{ana} (B)', 'validação': v, 'métrica': '|viés| %', 'tipo_de_estrato': 'Brasil',
               'estrato': 'Brasil', 'atual': 10.0, 'novo': 8.5, 'diferença': -1.5, 'papel': 'decide'}
              for v in ('cruzada', 'guardada')]
    tabela += [dict(tabela[0], variável='temperatura máxima do ar', métrica=m, atual=a, novo=b, diferença=b - a, papel=q)                # [24/12/2026]
               for m, a, b, q in (('|viés| (°C)', 0.5, 0.3, 'decide'), ('|viés| %', 1.7, 1.0, 'leitura'))]
    textos = {ana: {'origem': 'origem de teste', 'licença': 'licença de teste', 'data_do_download': '2026-12-22'}}
    md = S.fichas(leitura, fase, rows, REGRAS, camada=camada, textos=textos, efeito=tabela)
    confere('uma ficha por fonte (rede × camada)', f'## {ana} (camada B)' in md and md.count('\n## ') >= 2, md[:300])
    bloco = md.split(f'## {ana} (camada B)')[1].split('\n## ')[0]
    confere('origem, licença e data vêm da entrada', 'origem de teste' in bloco and 'licença de teste' in bloco
            and '2026-12-22' in bloco, bloco)
    confere('efeito com e sem a fonte, valor e diferença', 'sem a fonte 10,00%' in bloco and 'com a fonte 8,50%' in bloco
            and '−1,50' in bloco, bloco)
    confere('nas temperaturas, o efeito em °C, com a % ao lado', 'sem a fonte 0,50 °C, com a fonte 0,30 °C, diferença −0,20 °C' in bloco
            and 'sem a fonte 1,70%, com a fonte 1,00%, diferença −0,70 ponto(s) (só leitura)' in bloco, bloco)
    confere('camada A sem teste com e sem a fonte', 'só testa com e sem a fonte nas camadas B e C' in md)
    confere('sem os textos da fonte: "a confirmar"', 'a confirmar' in md)
    confere('dias tirados por código', 'duplicata' in bloco or 'defasagem' in bloco or 'faixa' in bloco, bloco)
    lidos = sum(int((~np.isnan(s.valor)).sum()) for k, s in leitura['séries'].items() if k[0] == ana and k[2] == P
                and (k[0], k[1]) in camada)
    nagrade = sum(int((~np.isnan(s.valor)).sum()) for k, s in fase['séries_da_grade'].items() if k[0] == ana and k[2] == P)
    confere('dados lidos e na grade, por variável', f'{P}: {lidos} dias lidos, {nagrade} na grade' in bloco, (lidos, nagrade, bloco))
    f3 = dict(fase, etapas=dict(fase['etapas'], dias_sem_status=[{'rede': ana, 'estação': e, 'variável': P, 'ano': a, 'dias': n, 'aviso': 'sem status da ANA'}
                                                                 for e, a, n in (('E01', 2003, 7), ('E01', 2004, 5))]))
    b2 = S.fichas(leitura, f3, rows, REGRAS, camada=camada)
    confere('SB-1: os dias sem status da ANA na ficha da fonte, e só nela', b2.count('sem status da ANA') == 1 and '(SB-1): 12 dias, 1 estações'
            in b2.split(f'## {ana} (camada B)')[1].split('\n## ')[0] and 'sem status' not in md, b2[:200])
    md2 = S.fichas(leitura, fase, rows, REGRAS, camada=camada)
    confere('sem o teste das camadas: efeito não calculado', 'o teste das camadas B e C não rodou' in md2)
    confere('sem a camada informada, a ficha diz isso', 'camada não informada' in S.fichas(leitura, fase, rows, REGRAS))
    fora = [{'rede': r, 'estação': e, 'variável': v, 'fonte': 'x'} for (r, e, v) in leitura['séries'] if r == ana]
    r3 = S.reprovados(leitura, fase, ev['coordenadas'], REGRAS, pelas_camadas=fora)
    b3 = S.fichas(leitura, fase, r3, REGRAS, camada=camada).split(f'## {ana} (camada B)')[1].split('\n## ')[0]
    confere('o que as camadas tiram sai da grade na ficha', '0 na grade' in b3.split('Estações:')[1].split('\n')[0]
            and f'{P}: {lidos} dias lidos, 0 na grade' in b3, b3)


def main():
    try:
        args = prepara()
    except Exception as e:                                                             # noqa: BLE001
        print('ERRO ao preparar:', type(e).__name__, e)
        sys.exit(1)
    for t in (t_reprovados, t_contagem, t_fichas):
        try:
            t(*args)
        except Exception as e:                                                        # noqa: BLE001
            import traceback
            FALHAS.append(t.__name__)
            print('ERRO:', t.__name__, type(e).__name__, str(e)[:300])
            traceback.print_exc(limit=3)
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)


if __name__ == '__main__':
    main()
