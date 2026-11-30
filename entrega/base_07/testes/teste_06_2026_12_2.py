# A 2026.12.2 do painel só muda a INTERFACE da busca de município: botão "Buscar" ao lado da caixa, frase de instrução,
# aviso "Carregando..." e a lista suspensa com "+ Adicionar" fora da tela. Confere:
#   1. toda linha diferente da 2026.12.1 é marcada [2026.12.2] ou é o lado antigo das linhas trocadas (nada de conta muda);
#   2. as funções de cálculo, de busca e de adicionar são idênticas às da 2026.12.1 (a K16 v8.1 continua valendo);
#   3. o código compila (node --check) e o botão chama a mesma busca do Enter.
# Rodar: python3 testes/teste_06_2026_12_2.py
import difflib
import os
import re
import subprocess
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
ler = lambda n: open(os.path.join(AQUI, '..', n), encoding='utf-8').read()
novo, velho = ler('06_painel_sab_2026_12_2.js'), ler('06_painel_sab_2026_12_1.js')
falhas = 0


def confere(c, m):
    global falhas
    print(('  ok   ' if c else '  FALHA ') + m)
    falhas += 0 if c else 1


cab = re.compile(r"// VERSÃO 2026\.12\.2 .*?(?=// VERSÃO 2026\.12\.1)", re.S)
diff = [l for l in difflib.unified_diff(velho.splitlines(), cab.sub('', novo).splitlines(), lineterm='', n=0)
        if l[:1] in '+-' and not l.startswith(('+++', '---'))]
ANTIGO = re.compile(r"^painel_municipios\.add\(painel_add_muni\);$|^var box_busca_cidade = ui\.Textbox\(\{ placeholder: "
                    r"'Buscar: parte do nome \+ Enter'|^painel_municipios\.add\(box_busca_cidade\);$|versao: '2026\.12\.1'")
NOVO = re.compile(r"\[2026\.12\.2\]|^\s*\{fontSize: '11px', color: '#555555', margin: '4px 8px 0 8px'\}\)\);$")
fora = [l for l in diff if not ((l[0] == '-' and ANTIGO.search(l[1:])) or (l[0] == '+' and NOVO.search(l[1:])))]
confere(not fora, f'{len(diff)} linhas diferentes da 2026.12.1, todas da busca' +
        ('' if not fora else ': ' + ' | '.join(x[:100] for x in fora[:6])))
confere("versao: '2026.12.2'" in novo and novo.count('// VERSÃO 2026.12.2 ') == 1, "versão '2026.12.2' e cabeçalho")


def funcao(txt, nome):
    i = txt.index('function ' + nome + '(')
    return txt[i:txt.index('\n}\n', i) + 3]


for f in ['adicionarCidade', 'normalizarBuscaCidade', 'mostrarCidadesAchadas', 'removerAcentos']:
    confere(funcao(novo, f) == funcao(velho, f), f'{f}: idêntica à 2026.12.1')
# o resto do código (tirando o bloco da tela dos municípios e o carregamento) é o mesmo, byte a byte
tira = lambda t: re.sub(r"(?s)var painel_add_muni = .*?var cidades_disponiveis = \[\];|function atualizarListaCidades\(\).*?\n}\n|"
                        r"box_busca_cidade\.onChange.*?\n|btn_buscar_cidade\.onClick.*?\n|// VERSÃO 2026\.12\.2 .*?(?=// VERSÃO 2026\.12\.1)|"
                        r"  versao: .*?\n", '', t)
confere(tira(novo) == tira(velho), 'fora da tela dos municípios, o painel é idêntico ao 2026.12.1 (contas, dicionário, ENSO)')
confere('btn_buscar_cidade.onClick(function() { mostrarCidadesAchadas(box_busca_cidade.getValue()); });' in novo
        and 'box_busca_cidade.onChange(mostrarCidadesAchadas);' in novo, 'botão Buscar e Enter chamam a mesma busca')
confere('painel_municipios.add(painel_add_muni)' not in novo, 'a lista suspensa não vai mais para a tela')
with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as t:
    t.write(novo)
r = subprocess.run(['node', '--check', t.name], capture_output=True, text=True)
os.unlink(t.name)
confere(r.returncode == 0, 'o painel compila (node --check)' + ('' if r.returncode == 0 else ': ' + r.stderr[:200]))
print(f'\n{falhas} FALHA(S)' if falhas else '\nPAINEL 2026.12.2 OK')
raise SystemExit(1 if falhas else 0)
