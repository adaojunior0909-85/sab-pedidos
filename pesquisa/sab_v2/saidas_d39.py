"""Saídas do controle do D39 §2b: REPROVADOS.csv, contagem final por variável, região e década, e fichas das fontes.

[23/12/2026] "Pode" do responsável de 23/12/2026 04:44:35 UTC ("Saídas do controle"): "escrever o código do REPROVADOS.csv
(com o que sai em todas as etapas, também pela OM-1 e pela COD-1), da contagem final por variável, região e década e das
fichas das fontes, com o efeito na validação com e sem a fonte, como no D39 §2b." Escrito depois do teste
pesquisa/sab_v2/teste_saidas_d39.py (rodado antes contra o módulo vazio).

Protocolo (PROTOCOLO_D39_GRADE_PROPRIA.md, §2b.4, l.82-94): REPROVADOS.csv com cada estação ou trecho descartado e o código
do motivo; contagem final por variável, região e década (estações antes e depois, e o ganho sobre o autor: 15.116
pluviômetros e 1.252 estações meteorológicas); uma ficha por fonte.

Entrada: `leitura` = a saída do leitura_volume_d39.ler ('cadastro', 'séries' e 'repetidas_do_ghcnd'); `fase` = a saída do
encadeamento_volume_d39.fase1 com completa=True; `coordenadas` = a entrada da coordenada; `regras` = regras de produção.

Coluna 'dias' = dias com valor que saem, em todas as etapas; o intervalo vai nas datas.

Leituras declaradas (⚠; as escolhas seguem a recomendação, "decidido pela recomendação" pela exceção de 23/12; para a revisão):
  ⚠ códigos além dos da l.92: 'teste' (estação de teste, escolha (e) de 21/12), 'gêmea da guardada' (RG-6), 'ilha'
    (escolha 15), 'horas do dia' (MH-1), 'consistência interna', 'status da ANA' e 'zeros falsos' (como no qc_d39),
    'tamanho mínimo' e 'camadas' (fonte que não entra ali). A coordenada fora do Brasil a mais de 50 km e a série sem linha
    no cadastro (sem coordenada) são 'metadado'; a OM-1 e a COD-1 são 'duplicata'.
  ⚠ a OM-1 e a COD-1 só dão os dias por ano: uma linha por estação, variável e ano, sem as datas. A 18-A só dá o número de
    datas sem valor por estação: uma linha, sem as datas.
  ⚠ estação que sai inteira: uma linha por variável com valor (uma só, sem variável, quando não há série).
  ⚠ o QC: só as ações que tiram o dia (regras['tamanho_mínimo']); dias seguidos com o mesmo teste, código e marca viram uma
    linha. As verificações e os avisos não são descarte.
  ⚠ a rede guardada e as redes fora da grade (SONDA, LABREN e BSRN, RG-14) não são descarte: não ganham linha por ficarem fora da grade (contam no
    "antes" e não no "depois"), mas os trechos delas que uma etapa tira (duplicatas, QC etc.) entram no CSV. O "antes" já vem sem a OM-1 e a COD-1 (é o que a leitura entrega).
  ⚠ o que a leitura_d39 deixa sem valor por linha repetida com valores diferentes, ou não lê por arquivo fora do formato,
    fica nos avisos e nas listas da leitura, e não entra no CSV (a leitura não devolve esses dias um a um).
  ⚠ década: ×1 a ×0, como nas normais da OMM (1961–1970, ..., 2021–2025), só dentro de 1961–2025. A estação conta na década
    se tem ao menos um valor nela.
  ⚠ ganho sobre o autor: pluviômetros = estações da grade com precipitação; estações meteorológicas = estações da grade com
    alguma variável do ar ou a radiação solar; o total é de 1961–2025 e do Brasil todo, com o valor e a %.
  ⚠ o que o teste das camadas deixa fora (pelas_camadas) sai do "depois", do ganho e da grade das fichas.
  ⚠ [23/12/2026] radiação solar das convencionais (OQ-1): a insolação reprovada (BI-1) entra com a variável 'insolação'; os dias da
    estimada que o controle tira entram pelas marcas do QC. No "antes" da contagem ela não aparece, porque não é uma série lida.
  ⚠ efeito com e sem a fonte: o |viés| do Brasil (nas temperaturas, em °C e em %), nas duas validações, da tabela do camadas_d39 (só fontes B e C; o D39
    não testa a camada A com e sem ela). Sem o teste, "não calculado".
Só a biblioteca padrão, numpy e os módulos do D39. Sem Earth Engine, sem rede. Grava só os arquivos pedidos por gravar_csv.
A entrada não muda.
"""
import csv
from datetime import date

import numpy as np

import admissao_d39 as ADM
import encadeamento_volume_d39 as V
import regras_producao_d39 as REG

COLUNAS = ['rede', 'estação', 'variável', 'data_inicial', 'data_final', 'dias', 'etapa', 'código', 'motivo']
P = 'precipitação'


def _linha(rede, est, var, etapa, codigo, motivo, ini='', fim='', dias=''):
    return {'rede': rede, 'estação': str(est), 'variável': var, 'data_inicial': ini, 'data_final': fim, 'dias': dias,
            'etapa': etapa, 'código': codigo, 'motivo': motivo}


def _com_valor(serie, ini=None, fim=None):
    """Os dias (ordinais) com valor da série, dentro do intervalo quando dado."""
    d = serie.dia[~np.isnan(serie.valor)]
    if ini is not None:
        d = d[(d >= date.fromisoformat(_iso(ini)).toordinal()) & (d <= date.fromisoformat(_iso(fim)).toordinal())]
    return d


def _por_variavel(leitura, rede, est, etapa, codigo, motivo):
    """A estação inteira: uma linha por variável com valor, com o intervalo e os dias com valor."""
    out = []
    for (r, e, var), s in leitura['séries'].items():
        if (r, str(e)) == (rede, est):
            d = _com_valor(s)
            if len(d):
                out.append(_linha(rede, est, var, etapa, codigo, motivo, date.fromordinal(int(d.min())).isoformat(),
                                  date.fromordinal(int(d.max())).isoformat(), len(d)))
    return out or [_linha(rede, est, '', etapa, codigo, motivo, dias=0)]


def _faixas(dias):
    """[(início, fim, n)] dos dias seguidos."""
    d = np.unique(np.asarray(dias, np.int64))
    cortes = np.flatnonzero(np.diff(d) > 1) + 1
    return [(date.fromordinal(int(g[0])).isoformat(), date.fromordinal(int(g[-1])).isoformat(), len(g))
            for g in np.split(d, cortes) if len(g)]


def _iso(d):
    return d if isinstance(d, str) else d.isoformat()


def _nomes(cadastro):
    """{nome único (como no encadeamento): (rede, código cru)} e o contrário."""
    redes = {}
    for c in cadastro:
        redes.setdefault(str(c['estação']), set()).add(c['rede'])
    repetido = any(len(v) > 1 for v in redes.values())
    de = {(f"{c['rede']}|{c['estação']}" if repetido else str(c['estação'])): (c['rede'], str(c['estação'])) for c in cadastro}
    return de


def _estacoes_inteiras(leitura, fase, coordenadas, regras):
    """As estações que saem inteiras: coordenada, teste, gêmeas da guardada e ilhas."""
    et = fase['etapas']
    teste = {(r, str(e)) for r, e in et.get('estações_de_teste', [])}
    gemeas = {(g['rede'], str(g['estação'])): g for g in et.get('gêmeas_da_guardada', [])}
    ilhas = set(et.get('ilhas', {}).get('estações', []))
    coords = {(c['rede'], str(c['estação'])): c for c in coordenadas or []}
    out = []
    for c in leitura['cadastro']:
        k = (c['rede'], str(c['estação']))
        if k in teste:
            x = ('estações de teste', 'teste', 'estação de teste (escolha (e) de 21/12)')
        elif k in coords and not ADM.coordenada([coords[k]], regras)[0]['admitida']:
            x = ('coordenada', 'metadado',
                 f"fora do Brasil a mais de {float(regras['distância_máxima_fora_do_brasil_km']):g} km da divisa")
        elif k in gemeas:
            x = ('rede guardada', 'gêmea da guardada',
                 f"gêmea de {gemeas[k]['guardada']} a {gemeas[k]['dist_km']:.3f} km (RG-6)")
        elif k[1] in ilhas:
            x = ('ilhas', 'ilha', 'ilha fora da grade continental (escolha 15)')
        else:
            continue
        out += _por_variavel(leitura, *k, *x)
    cadastro = {(c['rede'], str(c['estação'])) for c in leitura['cadastro']}
    for rede, est in sorted({(k[0], str(k[1])) for k in leitura['séries']} - cadastro):
        out += _por_variavel(leitura, rede, est, 'cadastro', 'metadado', 'sem linha no cadastro (sem coordenada)')
    return out


def _do_qc(marcas, regras, nomes):
    """As marcas do QC que tiram o dia, com os dias seguidos juntos numa linha."""
    if not len(marcas):
        return []
    tiram = set(regras['tamanho_mínimo']['ações_que_tiram_o_dia'])
    campos = ('estação', 'variável', 'teste', 'ação', 'código', 'marcado_por')
    cols = {c: np.frombuffer(marcas.cols[c], np.intc) for c in campos}
    ini, fim = np.frombuffer(marcas.ini, np.intc), np.frombuffer(marcas.fim, np.intc)
    q = np.flatnonzero(np.isin(cols['ação'], [i for i, t in enumerate(marcas.textos) if t in tiram]))
    if not len(q):
        return []
    q = q[np.lexsort([ini[q]] + [cols[c][q] for c in reversed(campos)])]
    novo = np.ones(len(q), bool)
    novo[1:] = ini[q][1:] > fim[q][:-1] + 1
    for c in campos:
        novo[1:] |= cols[c][q][1:] != cols[c][q][:-1]
    cortes = np.flatnonzero(novo)
    out, t = [], marcas.textos
    for a, b in zip(cortes, np.append(cortes[1:], len(q))):
        i = q[a]
        d0, d1 = int(ini[i]), int(fim[q[a:b]].max())
        dias = len(np.unique(np.concatenate([np.arange(ini[j], fim[j] + 1) for j in q[a:b]])))
        rede, est = nomes[t[cols['estação'][i]]]
        por = t[cols['marcado_por'][i]]
        out.append(_linha(rede, est, t[cols['variável'][i]], 'QC', t[cols['código'][i]],
                          t[cols['teste'][i]] + (f'; marcado por {por}' if por else ''),
                          date.fromordinal(d0).isoformat(), date.fromordinal(d1).isoformat(), dias))
    return out


def reprovados(leitura, fase, coordenadas, regras, pelas_camadas=None):
    """Linhas do REPROVADOS.csv (COLUNAS), em ordem de (rede, estação, variável, data inicial, etapa). `pelas_camadas`:
    [{'rede', 'estação', 'variável', 'fonte'}] das estações que o teste das camadas deixa fora (quem chama monta)."""
    et = fase['etapas']
    nomes = _nomes(leitura['cadastro'])
    out = _estacoes_inteiras(leitura, fase, coordenadas, regras)
    for x in leitura.get('repetidas_do_ghcnd', []):
        for var, anos in x['dias_retirados'].items():
            for ano, n in anos.items():
                out.append(_linha(x['rede'], x['estação'], var, 'leitura', 'duplicata',
                                  f"{x['regra']}: repete {x['rede_do_par']}:{x['estação_do_par']}; ano {ano}", dias=int(n)))
    for x in leitura.get('postos_da_ANA_do_INMET', []):                  # [23/12/2026] AI-1: os dias retirados do posto
        for ano, n in x['dias_retirados_por_ano'].items():
            out.append(_linha(x['rede'], x['posto'], P, 'leitura', 'duplicata',
                              f"AI-1: repete {x['rede_do_par']}:{x['convencional']}; ano {ano}", dias=int(n)))
    series = {(k[0], str(k[1]), k[2]): s for k, s in leitura['séries'].items()}
    for x in et['duplicatas']['séries_retiradas']:
        s = series.get((x['rede'], str(x['estação']), x['variável']))
        out.append(_linha(x['rede'], x['estação'], x['variável'], 'duplicatas', 'duplicata', f"repete {x['marcado_por']}",
                          _iso(x['data_inicial']), _iso(x['data_final']),
                          0 if s is None else len(_com_valor(s, x['data_inicial'], x['data_final']))))
    for x in et.get('cópias', {}).get('séries_retiradas', []):         # [26/12/2026, nº 496] cópias a mais de 1 km (copias_d39.py)
        out.append(_linha(x['rede'], x['estação'], x['variável'], 'cópias', 'duplicata',
                          f"repete {x['marcado_por']} a mais de 1 km (nº 496)", _iso(x['data_inicial']), _iso(x['data_final']), int(x['dias'])))
    for x in et.get('horas_do_dia', []):
        for ini, fim, n in _faixas(x['dias']):
            out.append(_linha(x['rede'], x['estação'], x['variável'], 'janela do dia', 'horas do dia',
                              f"menos de {regras['horas_mínimas_do_dia']} horas com dado (MH-1)", ini, fim, n))
    des = et['deslocamento']
    # a série que entra na DS-1: nas automáticas, a da janela do dia já com a MH-1
    antes_da_ds = {(k[0], str(k[1])): s for k, s in leitura['séries'].items() if k[2] == P and k[0] != V.REF.AUTOMATICAS}
    for k, s in (leitura.get('janela_das_automáticas') or {}).items():
        if k[2] == P:
            cheias = (s.horas == V.K.AUSENTE) | (s.horas >= regras['horas_mínimas_do_dia'])
            antes_da_ds[(k[0], str(k[1]))] = V._filtra(s, cheias)
    for m in des['marcas']:
        s = antes_da_ds.get((m['rede'], str(m['estação'])))
        out.append(_linha(m['rede'], m['estação'], P, 'DS-1', 'defasagem', 'trecho com defasagem fica fora',
                          _iso(m['início']), _iso(m['fim']), 0 if s is None else len(_com_valor(s, m['início'], m['fim']))))
    for x in des.get('datas_repetidas', []):
        out.append(_linha(x['rede'], x['estação'], P, 'DS-1', 'defasagem', 'data repetida depois da DS-1 (18-A)',
                          dias=x['datas_sem_valor']))
    out += [dict(x) for x in et.get('radiação_estimada', {}).get('reprovados', [])]           # [23/12/2026] BI-1, a insolação
    out += _do_qc(et['qc'], regras, nomes)
    tiram = V._dias_fora(et['qc'], set(regras['tamanho_mínimo']['ações_que_tiram_o_dia']))
    depois_da_ds = {(k[0], str(k[1]), k[2]): s for k, s in et['deslocamento']['séries'].items()}
    depois_da_ds.update(et.get('radiação_estimada', {}).get('séries', {}))                  # [23/12/2026] OQ-1
    for t in et['tamanho_mínimo']:
        if not t['entra_na_grade']:
            rede, est = nomes[t['estação']]
            s = depois_da_ds.get((rede, t['estação'], t['variável']))
            n = 0
            if s is not None:
                d = V._ultima_linha(s)
                d = _com_valor(d)
                n = len(np.setdiff1d(d, tiram.get((t['estação'], t['variável']), np.empty(0, np.int64))))
            out.append(_linha(rede, est, t['variável'], 'tamanho mínimo', 'tamanho mínimo',
                              f"sem o tamanho mínimo (anos civis válidos: {t['anos_civis_válidos']})", dias=n))
    grade = {(*nomes[str(k[1])], k[2]): s for k, s in fase['séries_da_grade'].items()}
    for x in pelas_camadas or []:
        s = grade.get((x['rede'], str(x['estação']), x['variável']))
        out.append(_linha(x['rede'], x['estação'], x['variável'], 'camadas', 'camadas',
                          f"fonte {x['fonte']} não entra aqui (teste das camadas B e C)",
                          dias=0 if s is None else len(_com_valor(s))))
    return sorted(out, key=lambda r: tuple(str(r[c]).encode('utf-8') for c in ('rede', 'estação', 'variável', 'data_inicial',
                                                                                'etapa', 'código', 'motivo')))


def gravar_csv(linhas, caminho, colunas=COLUNAS):
    with open(caminho, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=colunas)
        w.writeheader()
        w.writerows(linhas)


def _decadas(dias, rs):
    """Décadas (×1 a ×0, cortadas em ano_final) dos dias (ordinais) dentro do período."""
    if not len(dias):
        return set()
    anos = (dias.astype(np.int64) - date(1970, 1, 1).toordinal()).astype('datetime64[D]').astype('datetime64[Y]')
    anos = np.unique(anos.astype(int) + 1970)
    a0, a1 = rs['ano_inicial'], rs['ano_final']
    out = set()
    for y in anos.tolist():
        if a0 <= y <= a1:
            ini = a0 + 10 * ((y - a0) // 10)
            out.add(f'{ini}–{min(ini + 9, a1)}')
    return out


def contagem(leitura, fase, regras, pelas_camadas=None):
    """{'por_década': [{'variável', 'região', 'década', 'antes', 'depois'}], 'total': [{'grupo', 'antes', 'depois', 'autor',
    'ganho', 'ganho_%'}]}."""
    rs = regras['saídas']
    regiao = {(c['rede'], str(c['estação'])): c.get('região') for c in leitura['cadastro']}
    nomes = _nomes(leitura['cadastro'])
    fora = {(x['rede'], str(x['estação']), x['variável']) for x in pelas_camadas or []}
    lados = {'antes': [(k[0], str(k[1]), k[2], s) for k, s in leitura['séries'].items()],
             'depois': [(*nomes[str(k[1])], k[2], s) for k, s in fase['séries_da_grade'].items()
                        if (*nomes[str(k[1])], k[2]) not in fora]}
    por, todos = {}, {'antes': {}, 'depois': {}}
    for lado, series in lados.items():
        for rede, est, var, s in series:
            decs = _decadas(s.dia[~np.isnan(s.valor)], rs)
            for d in decs:
                por.setdefault((var, regiao.get((rede, est)), d), {'antes': set(), 'depois': set()})[lado].add((rede, est))
            if decs:
                grupo = 'pluviômetros' if var == P else 'estações meteorológicas'
                todos[lado].setdefault(grupo, set()).add((rede, est))
    linhas = [{'variável': v, 'região': r, 'década': d, 'antes': len(x['antes']), 'depois': len(x['depois'])}
              for (v, r, d), x in sorted(por.items(), key=lambda kv: tuple(str(a) for a in kv[0]))]
    total = []
    for grupo, autor in (('pluviômetros', rs['autor_pluviômetros']),
                         ('estações meteorológicas', rs['autor_estações_meteorológicas'])):
        depois = len(todos['depois'].get(grupo, ()))
        total.append({'grupo': grupo, 'antes': len(todos['antes'].get(grupo, ())), 'depois': depois, 'autor': autor,
                      'ganho': depois - autor, 'ganho_%': 100 * (depois - autor) / autor})
    return {'por_década': linhas, 'total': total}


def _br(x, casas=2):
    return f'{x:.{casas}f}'.replace('.', ',').replace('-', '−')


def fichas(leitura, fase, linhas_reprovadas, regras, camada=None, textos=None, efeito=None):
    """Markdown com uma ficha por fonte (rede e, com `camada` {(rede, estação): 'A'|'B'|'C'}, rede × camada). `textos`
    {rede: {'origem', 'licença', 'data_do_download'}} vem do FONTES.md; o que faltar sai "a confirmar". `efeito` = a 'tabela'
    do camadas_d39. O que o teste das camadas deixa fora chega pelas linhas de etapa 'camadas' do REPROVADOS."""
    textos = textos or {}

    def fonte(rede, est):
        return (rede, (camada or {}).get((rede, est)))

    nomes = _nomes(leitura['cadastro'])
    fora = {(r['rede'], r['estação'], r['variável']) for r in linhas_reprovadas if r['etapa'] == 'camadas'}
    f = {}

    def ficha(k):
        return f.setdefault(k, {'estações': set(), 'grade': set(), 'lidos': {}, 'na_grade': {}, 'ini': None, 'fim': None,
                                'saídas': {}})
    for c in leitura['cadastro']:
        ficha(fonte(c['rede'], str(c['estação'])))['estações'].add((c['rede'], str(c['estação'])))
    for k, s in leitura['séries'].items():
        d = _com_valor(s)
        if not len(d):
            continue
        x = ficha(fonte(k[0], str(k[1])))
        x['lidos'][k[2]] = x['lidos'].get(k[2], 0) + len(d)
        x['ini'] = int(d.min()) if x['ini'] is None else min(x['ini'], int(d.min()))
        x['fim'] = int(d.max()) if x['fim'] is None else max(x['fim'], int(d.max()))
    for k, s in fase['séries_da_grade'].items():
        rede, est = nomes[str(k[1])]
        if (rede, est, k[2]) in fora:
            continue
        x = ficha(fonte(rede, est))
        x['grade'].add((rede, est))
        x['na_grade'][k[2]] = x['na_grade'].get(k[2], 0) + len(_com_valor(s))
    for r in linhas_reprovadas:
        y = ficha(fonte(r['rede'], r['estação']))['saídas'].setdefault(r['código'], [0, 0, set()])
        y[0] += 1
        y[1] += r['dias'] or 0
        y[2].add(r['estação'])
    out = ['# Fichas das fontes (D39 §2b.4)', '']
    for (rede, cam), x in sorted(f.items(), key=lambda kv: (kv[0][0], str(kv[0][1]))):
        t = textos.get(rede, {})
        periodo = 'sem valor' if x['ini'] is None else (f"{date.fromordinal(x['ini']).isoformat()} a "
                                                        f"{date.fromordinal(x['fim']).isoformat()}")
        variaveis = sorted(set(x['lidos']) | set(x['na_grade']))
        out += [f'## {rede}' + (f' (camada {cam})' if cam else ''), '',
                f"- Origem: {t.get('origem') or 'a confirmar'}",
                f"- Licença: {t.get('licença') or 'a confirmar'}",
                f"- Data do download: {t.get('data_do_download') or 'a confirmar'}",
                f'- Período: {periodo}',
                f"- Variáveis: {', '.join(variaveis) or 'nenhuma'}",
                f"- Estações: {len(x['estações'])} no cadastro, {len(x['grade'])} na grade",
                '- Dados: ' + ('; '.join(f"{v}: {x['lidos'].get(v, 0)} dias lidos, {x['na_grade'].get(v, 0)} na grade"
                                         for v in variaveis) or 'nenhum')]
        genericas = [c for c in fase['etapas'].get('radiação_estimada', {}).get('células', []) if c['aviso']]
        if rede == REG.INMET_C and genericas:                                              # AN-8: o aviso vai na ficha
            out.append(f"- Angström genérico ({_br(genericas[0]['a'])} e {_br(genericas[0]['b'])}) na radiação solar estimada, "
                       'por falta de pares: '
                       + ', '.join(f"{c['região']} mês {c['mês']}" for c in genericas))
        sem = [r for r in fase['etapas'].get('dias_sem_status') or [] if fonte(r['rede'], str(r['estação'])) == (rede, cam)]     # SB-1
        if sem:
            out.append(f"- Dias sem status da ANA que entram no controle de qualidade, com aviso (SB-1): {sum(r['dias'] for r in sem)} dias, "
                       f"{len({r['estação'] for r in sem})} estações")
        if x['saídas']:
            out.append('- Saídas por motivo (linhas, dias com valor, estações): ' + '; '.join(
                f'{c}: {n} linhas, {d} dias, {len(e)} estações' for c, (n, d, e) in sorted(x['saídas'].items())))
        else:
            out.append('- Saídas: nenhuma')
        dup = x['saídas'].get('duplicata')
        out.append(f"- Duplicatas removidas: {dup[0] if dup else 0} linhas, {dup[1] if dup else 0} dias, "
                   f"{len(dup[2]) if dup else 0} estações")
        out += _efeito(rede, cam, efeito) + ['']
    return '\n'.join(out)


def _efeito(rede, cam, efeito):
    if cam is None:
        return ['- Efeito na validação (com × sem a fonte): não calculado; camada não informada']
    if cam not in ('B', 'C'):
        return ['- Efeito na validação (com × sem a fonte): não calculado; o D39 só testa com e sem a fonte nas camadas B e C']
    nome = f'{rede} ({cam})'
    linhas = [e for e in (efeito or []) if e['fonte'] == nome and e['tipo_de_estrato'] == 'Brasil'
              and e['métrica'] in ('|viés| %', '|viés| (°C)') and e['atual'] is not None]
    if not linhas:
        return ['- Efeito na validação (com × sem a fonte): não calculado; o teste das camadas B e C não rodou']
    def texto(e):                                                   # [24/12/2026] temperaturas: decide em °C, e a % ao lado
        u, d = (' °C', ' °C') if '°C' in e['métrica'] else ('%', ' ponto(s)')
        return (f"  - {e['variável']}, validação {e['validação']}: sem a fonte {_br(e['atual'])}{u}, com a fonte {_br(e['novo'])}{u}, "
                f"diferença {_br(e['diferença'])}{d}" + (' (só leitura)' if e['papel'] == 'leitura' else ''))
    return ['- Efeito na validação (|viés| mediano, Brasil):'] + [texto(e) for e in linhas]
