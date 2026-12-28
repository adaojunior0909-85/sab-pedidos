"""[27/12/2026] O resumo do quadro final do D39 para o responsável ler: junta os CSV abertos da rodada final (artefato final-abertos, nº 489) num texto só
(RESUMO_QUADRO.md). Não calcula erro, classe nem decisão: só escolhe linhas, põe a unidade e escreve com vírgula. Cada valor sai com o do BR-DWGD, o da
grade própria e a diferença (CLAUDE.md, regra 6b).
  - só lê arquivos que o nº 489 deixa abertos; se achar um que só sai cifrado (QUADRO_PIXELS, QUADRO_AVISOS, LISTA_*), para;
  - o erro de cada método candidato não está nos arquivos abertos: o texto diz isso e mostra o método só onde houve tratamento individual;
  - conjunto que decide, métrica principal, períodos e situações são os do quadro_d39; sem a linha do Brasil, para; linha que o filtro da contagem 1 tirou
    aparece como 'só no pacote cifrado', nunca some calada.
Uso: python3 -B resumo_quadro_d39.py PASTA_DOS_ABERTOS [SAÍDA.md]. Só a biblioteca padrão."""
import csv
import glob
import os
import sys

CIFRADOS = ('QUADRO_PIXELS.csv', 'QUADRO_AVISOS.csv')
DECIDE = 'cruzada por blocos e guardada'
VARIAVEIS = ('precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar', 'umidade relativa do ar', 'velocidade do vento a 2 m', 'radiação solar',
             'déficit de pressão de vapor do ar', 'evapotranspiração de referência')
PERIODOS = ('1961–1990', '1991–2025')
GRAUS, VIES = '|viés| (°C)', '|viés| %'
MENOR_MELHOR = (GRAUS, VIES, 'MAE', 'RMSE')
TRATAR = ('tratamento individual (§5)', 'BR-DWGD nos pixels com veto próprio (§5, passo 5)')          # antes e depois do tratamento
SO_CIFRADO = 'só no pacote cifrado (contagem 1)'                                   # nº 489, item 2: a linha com contagem 1 não sai aberta
CLASSES = {'melhora': 'melhor', 'veto': 'pior', 'aviso': 'pior, sem significância', 'nao_inferior': 'não inferior', 'neutro_pior': 'neutro',
           'pequeno': 'poucas estações', 'sem_margem': 'sem margem', 'sem dado': 'sem dado'}


def le(pasta, nome):
    with open(os.path.join(pasta, nome), encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def num(x, casas=2, sinal=False):
    if x in (None, '', 'nan', 'None'):
        return 'sem dado'
    t = f'{float(x):+.{casas}f}' if sinal else f'{float(x):.{casas}f}'
    if float(t) == 0:
        t = t.lstrip('+-')
    return t.replace('.', ',').replace('-', '−')


def _un(x):
    """(unidade do valor, unidade da diferença): a diferença entre duas porcentagens é em pontos."""
    u = x['unidade'] if x['diferença'] not in (None, '') else ''
    return (' %', ' pontos') if u == '%' and x['métrica'] == VIES else (f' {u}', f' {u}') if u else ('', '')


def _trio(x, outro='BR-DWGD'):
    u, d = _un(x)
    return f"{num(x[outro])}{u} | {num(x['grade_própria'])}{u} | {num(x['diferença'], sinal=True)}{d}"


def _classe(x):
    lim = [float(x[k]) for k in ('ic_inferior', 'ic_superior') if x.get(k) not in (None, '')]
    sinal = 1 if x['métrica'] in MENOR_MELHOR else -1
    if x['classe'] == 'neutro_pior' and len(lim) == 2 and min(sinal * y for y in lim) > 0:
        return 'pior, dentro da margem'
    return CLASSES[x['classe']]


def _ic(x):
    if x.get('ic_inferior') in (None, '') or x.get('ic_superior') in (None, ''):
        return 'sem dado'
    return f"{num(x['ic_inferior'], sinal=True)} a {num(x['ic_superior'], sinal=True)}"


def _tabela(cabeca, linhas):
    def linha(x):
        if len(x) != len(cabeca):
            raise ValueError(f'tabela: {len(x)} valores para {len(cabeca)} colunas')
        return '| ' + ' | '.join(str(c).replace('|', '\\|') for c in x) + ' |'
    return [linha(cabeca), '|' + '---|' * len(cabeca), *map(linha, linhas), '']


def resumo(pasta):
    ruins = [n for n in CIFRADOS if os.path.exists(os.path.join(pasta, n))] + [os.path.basename(x) for x in glob.glob(os.path.join(glob.escape(pasta), 'LISTA_*'))]
    if ruins:
        raise ValueError(f'{ruins}: só saem cifrados (nº 489); esta pasta não é a dos arquivos abertos')
    final = [x for x in le(pasta, 'QUADRO_FINAL.csv') if x['conjunto'] == DECIDE and x['papel'] in ('decide', 'leitura')]
    por = {}
    for x in final:
        k = x['variável'], x['período'], x['tipo_de_estrato'], x['estrato'], x['métrica']
        if k in por:
            raise ValueError(f'duas linhas para {k}')
        por[k] = x
    cel = {(x['variável'], x['período'], x['tipo_de_estrato'], x['estrato']): x for x in le(pasta, 'QUADRO_CELULAS.csv')}
    conta = {(x['variável'], x['período'], x['tipo_de_estrato'], x['estrato']): x for x in le(pasta, 'QUADRO_CONTAGENS.csv')}
    brasil = ('Brasil', 'Brasil')
    principal = {v: GRAUS if v.startswith('temperatura') else VIES for v in VARIAVEIS}
    falta = [(v, p) for v in VARIAVEIS for p in PERIODOS if (v, p, *brasil, principal[v]) not in por]
    if falta:
        raise ValueError(f'o quadro não traz a linha do Brasil de {falta}')
    out = ['# Quadro final do D39: a grade própria contra o BR-DWGD', '',
           'O erro é medido em estações que não entraram na conta da grade própria (validação cruzada por blocos e rede guardada); o BR-DWGD usou muitas delas. Decide a '
           '|viés|, por estrato. Diferença negativa na |viés| é melhora. Resultado, sempre da grade própria: **melhor** ou **pior** (provado); **não inferior** (estimativa do '
           'lado bom, e o limite ruim dentro da margem); **neutro** (não passou como melhor nem como não inferior: '
           'pode ser piora pequena ou intervalo largo); **pior, dentro da margem** (piora certa, mas pequena); **pior, sem significância** (piora estimada acima '
           'da margem, que pode ser acaso); **poucas estações** (menos de 10 pixels com estação).', '', '## 1. Brasil, por variável e período', '']
    linhas = []
    for v in VARIAVEIS:
        for p in PERIODOS:
            x, c, s = por[(v, p, *brasil, principal[v])], conta.get((v, p, *brasil)), cel.get((v, p, *brasil))
            linhas.append([v, p, *_trio(x).split(' | '), _ic(x), _classe(x), s['situação'] if s else SO_CIFRADO, f"{num(c['ficam_no_BR-DWGD_%'], 1)} %" if c else SO_CIFRADO])
    out += _tabela(['variável', 'período', 'BR-DWGD', 'grade própria', 'diferença', 'IC de 95% da diferença', 'resultado', 'situação', 'pixels que ficam no BR-DWGD'], linhas)

    # pelas linhas que decidem, e não pela situação: elas têm 10 unidades ou mais e nunca são tiradas do arquivo aberto
    out += ['## 2. Onde a grade própria não passou', '']
    ruins = [(k, x) for k, x in por.items() if x['papel'] == 'decide' and (x['classe'] == 'veto' or x['classe'] == 'aviso' and k[4] == principal[k[0]])]
    sem = sorted(k for k, c in cel.items() if c['situação'].endswith(TRATAR) and k not in {q[:4] for q, _x in ruins})
    if sem:
        raise ValueError(f'célula com tratamento e nenhuma linha que a explique: {sem}')
    out += _tabela(['variável', 'período', 'onde', 'métrica', 'BR-DWGD', 'grade própria', 'diferença', 'IC de 95% da diferença', 'resultado', 'situação'],
                   [[k[0], k[1], k[3], k[4], *_trio(x).split(' | '), _ic(x), _classe(x), cel[k[:4]]['situação'] if k[:4] in cel else SO_CIFRADO] for k, x in ruins]) \
        if ruins else ['Em nenhum estrato.', '']

    out += ['## 3. Por região e clima, na métrica principal', '']
    linhas = [[v, p, e, *_trio(x).split(' | '), _classe(x), x['unidades']] for (v, p, tipo, e, m), x in por.items() if tipo != 'Brasil' and m == principal[v]]
    out += _tabela(['variável', 'período', 'onde', 'BR-DWGD', 'grade própria', 'diferença', 'resultado', 'pixels com estação'], linhas)
    estratos = {k[2:4] for k in (*por, *cel, *conta) if k[2] != 'Brasil'}
    fora = [f'{v}, {p}, {e}' for v in VARIAVEIS for p in PERIODOS for t, e in sorted(estratos) if (v, p, t, e, principal[v]) not in por]
    out += [f"Fora da tabela, {SO_CIFRADO} ou sem dado: {'; '.join(fora)}.", ''] if fora else []

    out += ['## 4. As outras métricas, no Brasil', '']
    linhas = [[v, p, m + (' (só leitura)' if x['papel'] == 'leitura' else ''), *_trio(x).split(' | '), '' if x['papel'] == 'leitura' else _classe(x)]
              for (v, p, tipo, _e, m), x in por.items() if tipo == 'Brasil' and m != principal[v]]
    out += _tabela(['variável', 'período', 'métrica', 'BR-DWGD', 'grade própria', 'diferença', 'resultado'], linhas)

    out += ['## 5. Outro método em parte dos pixels (tratamento individual)', '']
    caminho = os.path.join(pasta, 'QUADRO_TRATAMENTO.csv')
    trat = le(pasta, 'QUADRO_TRATAMENTO.csv') if os.path.exists(caminho) else []
    antes = le(pasta, 'QUADRO_ANTES_DO_TRATAMENTO.csv') if os.path.exists(os.path.join(pasta, 'QUADRO_ANTES_DO_TRATAMENTO.csv')) else []
    foram = {(x['variável'], x['período'], x['tipo_de_estrato'], x['estrato']) for x in antes
             if x['classe'] == 'veto' or x['classe'] == 'aviso' and x['métrica'] == principal[x['variável']]}
    faltam = sorted(({k[:4] for k, _x in ruins} | foram) - {(x['variável'], x['período'], x['tipo_de_estrato'], x['estrato']) for x in trat})
    if trat:
        out += _tabela(['variável', 'período', 'onde', 'método nacional', 'método ali', '|viés| de cada método', 'situação depois'],
                       [[x['variável'], x['período'], x['estrato'], x['método_nacional'], x['método_da_célula'],
                         x['|viés|_por_método'].replace('.', ',') + (f" ({x['unidade_do_|viés|']})" if x['|viés|_por_método'] else ''), x['situação_depois']] for x in trat])
    elif not os.path.exists(caminho):
        out += ['O arquivo do tratamento não veio.', '']
    elif not faltam:
        out += ['Nenhum.', '']
    if faltam and os.path.exists(caminho):
        out += [f"Sem linha aberta do tratamento (só saiu cifrada, ou a célula só ficou pior depois dele): {'; '.join(f'{v}, {p}, {e}' for v, p, _t, e in faltam)}.", '']

    ref = [x for x in (le(pasta, 'QUADRO_CONTRA_A_REFERENCIA.csv') if os.path.exists(os.path.join(pasta, 'QUADRO_CONTRA_A_REFERENCIA.csv')) else [])
           if x['tipo_de_estrato'] == 'Brasil' and x['métrica'] == principal.get(x['variável'])]
    out += ['## 6. A grade própria contra o método de referência (o do autor do BR-DWGD, com as nossas estações; só leitura)', '']
    out += _tabela(['variável', 'período', 'referência', 'grade própria', 'diferença', 'resultado'],
                   [[x['variável'], x['período'], *_trio(x, 'referência').split(' | '), _classe(x)] for x in ref]) if ref else ['Não saiu nesta rodada.', '']

    avisos = [f"{v}, {p}, {e}: {c['avisos']}" for (v, p, _t, e), c in cel.items() if c.get('avisos')]
    out += ['## 7. Avisos do quadro', '', *([f'- {x}' for x in avisos] or ['Nenhum.']), '', '## 8. Limites desta leitura', '',
            '- O BR-DWGD foi feito com muitas destas estações: a comparação o favorece.',
            '- Linha feita de uma só estação ou de um só pixel só sai cifrada: as partes 5 e 7 podem estar incompletas.',
            '- A comparação é entre o ponto da estação e o pixel de 0,1°.',
            '- O erro de cada método candidato não sai aberto (nº 489); aqui aparece o método escolhido só onde houve tratamento individual.',
            '- As 8 variáveis de solo, água e superfície vêm do ERA5-Land, e este quadro não mede o erro delas.',
            '- Este texto só repete os números do quadro; quem aprova a fase 1 é o responsável.', '']
    return '\n'.join(out)


if __name__ == '__main__':
    texto = resumo(sys.argv[1])
    with open(sys.argv[2] if len(sys.argv) > 2 else os.path.join(sys.argv[1], 'RESUMO_QUADRO.md'), 'w', encoding='utf-8') as f_:
        f_.write(texto)
    print(texto)
