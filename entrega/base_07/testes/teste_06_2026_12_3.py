# A 2026.12.3 do painel só ACRESCENTA os gráficos (seção "📈 Gráficos" depois de processar). Confere:
#   1. toda linha diferente da 2026.12.2 é marcada [2026.12.3] (ou é o cabeçalho/versão): nenhuma conta muda;
#   2. cada variável do painel tem a sua banda no gráfico, e a banda existe na coleção processada;
#   3. soma no mês/ano só para as acumuladas (chuva, chuva efetiva, escoamentos, ETo, ET real, transpiração, déficit);
#   4. o gráfico é montado depois do processamento, protegido por try (erro no gráfico não derruba os downloads);
#   5. o código compila (node --check) e não usa nada fora do ES5 do Earth Engine (let, const, =>, crase).
# Rodar: python3 testes/teste_06_2026_12_3.py
import difflib
import os
import re
import subprocess

AQUI = os.path.dirname(os.path.abspath(__file__))
ler = lambda n: open(os.path.join(AQUI, '..', n), encoding='utf-8').read()
novo, velho = ler('06_painel_sab_2026_12_3.js'), ler('06_painel_sab_2026_12_2.js')
falhas = 0


def confere(c, m):
    global falhas
    print(('  ok   ' if c else '  FALHA ') + m)
    falhas += 0 if c else 1


cab = re.compile(r"// VERSÃO 2026\.12\.3 .*?(?=// VERSÃO 2026\.12\.2)", re.S)
diff = [l for l in difflib.unified_diff(velho.splitlines(), cab.sub('', novo).splitlines(), lineterm='', n=0)
        if l[:1] in '+-' and not l.startswith(('+++', '---'))]
fora = [l for l in diff if not ((l[0] == '+' and ('[2026.12.3]' in l or not l[1:].strip()))
                                 or (l[0] == '-' and "versao: '2026.12.2'" in l))]
confere(not fora, f'{len(diff)} linhas diferentes da 2026.12.2, todas marcadas [2026.12.3]' +
        ('' if not fora else ': ' + ' | '.join(x[:100] for x in fora[:6])))
confere(not [l for l in diff if l[0] == '-' and "versao: '2026.12.2'" not in l], 'nenhuma linha da 2026.12.2 foi tirada')
confere("versao: '2026.12.3'" in novo and novo.count('// VERSÃO 2026.12.3 ') == 1, "versão '2026.12.3' e cabeçalho")

codigos = re.findall(r"^  \['(\w+)', '\w+', '[^']+', '[^']+'\]", novo, re.M)
banda = dict(re.findall(r"(\w+): '([\w]+)'", novo[novo.index('var BANDA_GRAFICO'):novo.index('var SOMA_GRAFICO')]))
bandas_sab = re.findall(r"'(\w+)'", novo[novo.index('  bandasSAB: ['):novo.index(']', novo.index('  bandasSAB: ['))])
derivadas = ['chuva_efetiva', 'amplitude_diaria', 'deficit_diario']
confere(len(codigos) == 19 and set(codigos) == set(banda), f'as 19 variáveis do painel têm banda no gráfico ({len(banda)})')
confere(all(b in bandas_sab or b in derivadas for b in banda.values()), 'toda banda do gráfico existe na coleção processada')
confere(all("rename('%s')" % d in novo for d in derivadas), 'as 3 derivadas (chuva efetiva, amplitude, déficit) são criadas no processamento')
soma = re.findall(r"'(\w+)'", re.search(r"var SOMA_GRAFICO = \[([^\]]+)\]", novo).group(1))
confere(sorted(soma) == sorted(['pr', 'ce', 'rsup', 'rsub', 'etp', 'etr', 'transp', 'def']), 'soma só nas acumuladas')
i = novo.index('try { montarPainelGraficos(ic_periodo, nomesTarget, datas); }')
confere(i > novo.index('exportarSerieMensal(ic_periodo, nomesTarget, datas);', novo.index('function iniciarProcessamentoReal')),
        'gráficos montados depois dos downloads, dentro de try')
r = subprocess.run(['node', '--check', os.path.join(AQUI, '..', '06_painel_sab_2026_12_3.js')], capture_output=True, text=True)
confere(r.returncode == 0, 'compila (node --check)')
bloco = '\n'.join(l for l in novo.splitlines() if '[2026.12.3]' in l)
confere(not re.search(r'\blet\b|\bconst\b|=>|`', bloco), 'só ES5 nas linhas novas (o Earth Engine não aceita let, const, =>, crase)')
print(f'\n{falhas} FALHA(S)' if falhas else '\nPAINEL 2026.12.3 OK')
raise SystemExit(1 if falhas else 0)
