# A 2026.12.1 do painel troca o mapa de municípios para o GAUL 2025 (CFG.assets e CFG.gaul, sem a feição 'Waterbody'),
# acrescenta a busca de município (caixa + Enter -> botões) e muda textos do dicionário (5 avisos da verdade de chão,
# a linha 'Estado e Municipio' e notas do ENSO), a versão e o cabeçalho. Confere:
#   1. toda linha diferente da 2026.11.5 é uma dessas mudanças (nada mais mudou sem querer);
#   2. o mesmo mapa e as mesmas propriedades da rotina do e-mail (sab_pedido.py 2026.12.01), como a K16 exige;
#   3. os textos do dicionário que a K16 compara são idênticos aos da rotina;
#   4. a busca (rodada no Node) acha as cidades sem ligar para acento, maiúscula, hífen ou apóstrofo.
# Rodar: python3 testes/teste_06_2026_12_1.py
import difflib
import hashlib
import json
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'automacao_email', 'sab_pedidos'))
import sab_pedido as sp  # noqa: E402

ler = lambda n: open(os.path.join(AQUI, '..', n), encoding='utf-8').read()
novo, velho = ler('06_painel_sab_2026_12_1.js'), ler('06_painel_sab_2026_11_5.js')
falhas = 0


def confere(c, m):
    global falhas
    print(('  ok   ' if c else '  FALHA ') + m)
    falhas += 0 if c else 1


# 1. só as mudanças combinadas
PERMITIDO = re.compile(r"\[2026\.12\.1\]|CFG\.gaul|'Variavel': '(Precipitacao_mm|Umidade_Relativa_Porc|Vento_ms|"
                       r"Radiacao_Solar_MJ_m2|Evapotranspiracao_Potencial_mm|Estado e Municipio|Fase_ENSO|RONI_Trimestre_C)'|"
                       r"cidades_disponiveis|box_busca_cidade|painel_achados_cidades|adicionarCidade|mostrarCidadesAchadas|"
                       r"normalizarBuscaCidade|removerAcentos\(String\(t|achadas|^//|^\s*$|^\s*[{}()\[\];,]*\s*$|lista_cidades_array|atualizarTextoListaMunis|"
                       r"logInfo\('Município adicionado|cid && cid !== |var q = |if \(!q\) return;|return;|"
                       r"painel_municipios\.add|ui\.Label\(|ia - ib|var ia = |GAUL/2025|"
                       # o lado antigo das trocas (linhas que saem da 2026.11.5)
                       r"ADM[012]_NAME|FAO/GAUL/2015|versao: '2026\.11\.5'|btn_add_cidade\.onClick|select_cidade\.getValue\(\)|"
                       # [2026.12.1] aviso de velocidade do ENSO (item A): texto novo
                       r"avisoForca|verboT|comSinal|nivA|correção 4|estimativa é menos segura|real tende a ser maior|"
                       r"tMax >= 0|°C em 5 meses|parecidos|igual no passado|o ponto de partida|força será maior")
cab = re.compile(r"// VERSÃO 2026\.12\.1 .*?(?=// VERSÃO 2026\.11\.5)", re.S)
diff = [l for l in difflib.unified_diff(cab.sub('', velho).splitlines(), cab.sub('', novo).splitlines(), lineterm='', n=0)
        if l[:1] in '+-' and not l.startswith(('+++', '---'))]
fora = [l for l in diff if not PERMITIDO.search(l[1:])]
confere(not fora, f'{len(diff)} linhas diferentes da 2026.11.5, todas mudanças combinadas' +
        ('' if not fora else ': ' + ' | '.join(x[:90] for x in fora[:6])))
confere("versao: '2026.12.1'" in novo and novo.count('// VERSÃO 2026.12.1 ') == 1, "versão '2026.12.1' e cabeçalho")

# 2. mesmo mapa da rotina do e-mail
codigo = '\n'.join(l for l in novo.splitlines() if not l.lstrip().startswith('//'))
confere("estados: '" + sp.GAUL_ESTADOS + "'" in novo and "municipios: '" + sp.GAUL_MUNICIPIOS + "'" in novo,
        f'mapa {sp.GAUL_ESTADOS} / {sp.GAUL_MUNICIPIOS}, o mesmo da rotina {sp.VERSAO_ROTINA}')
confere(f"gaul: {{pais: '{sp.GAUL_PAIS}', uf: '{sp.GAUL_UF}', mun: '{sp.GAUL_MUN}'}}" in novo, 'mesmas propriedades GAUL0/1/2_NAME')
confere('ADM0_NAME' not in codigo and 'ADM1_NAME' not in codigo and 'ADM2_NAME' not in codigo
        and 'GAUL/2015' not in codigo, 'nenhum ADM*_NAME nem GAUL 2015 no código (só nos comentários antigos)')
confere("neq(CFG.gaul.mun, 'Waterbody')" in novo and "neq(GAUL_MUN, 'Waterbody')" in ler(
    os.path.join('automacao_email', 'sab_pedidos', 'sab_pedido.py')), "a feição 'Waterbody' fica de fora nos dois")

# 3. textos do dicionário
# [nº 449] A rotina do e-mail mudou depois deste painel. A conferência texto a texto é com a que valia para ele, a 2026.12.01
# (commit 420c1480 da main): SHA-256 de cada descrição dela.
DA_EPOCA = {'Precipitacao_mm':
        'ea9c16a8923c84f2959c369db7ac2ae434c3ff939f68a1bf35941b7e4e20f387',
    'Umidade_Relativa_Porc':
        '2f272830be2999a414f7ef2e404903b945d6000d4e3454841d421e8142d77e65',
    'Vento_ms':
        '668940e7a96775f834c64c7a8ac54374291ea0eccb4e8576f1e9516f5c650624',
    'Radiacao_Solar_MJ_m2':
        '68f12feb8028ddf3be15f8b5277bfb4a7013edee67319515c1ae46bc509de98f',
    'Evapotranspiracao_Potencial_mm':
        'a6c4f0be1074e4dda71de94966b7029c3cf561705aecdab3ee055bda1ecd6cce',
    'Estado e Municipio':
        '62d6c9a9a009fb14861b750e982e4e1a255f421183cec6101ae40a4b9018e946'}
for v in DA_EPOCA:
    m = re.findall(r"ee\.Feature\(null, \{'Variavel': '" + re.escape(v) + r"', 'Descricao': '([^']*)'", novo)
    confere(len(m) == 1 and hashlib.sha256(m[0].encode()).hexdigest() == DA_EPOCA[v], f'{v}: texto idêntico ao da rotina 2026.12.01')

# 4. a busca, rodada no Node com as funções do próprio painel
ini = novo.index('function removerAcentos(')
fim = novo.index('\n}\n', ini) + 3
busca = novo[novo.index('function normalizarBuscaCidade('):novo.index('function mostrarCidadesAchadas(')]
casos = {'pato': ['Pato Branco', 'Pato Bragado'], 'SAO JOSE': ['São José Dos Pinhais'], 'sant ana': ["Sant'Ana Do Livramento"],
         'mogi': ['Mogi Das Cruzes', 'Mogi Guaçu'], 'xyz': []}
lista = ['Pato Branco', 'Pato Bragado', 'Clevelândia', 'São José Dos Pinhais', "Sant'Ana Do Livramento", 'Mogi Das Cruzes',
         'Mogi Guaçu', 'Itapuã Do Oeste']
js = (novo[ini:fim] + busca + f"\nvar L = {json.dumps(lista, ensure_ascii=False)}, C = {json.dumps(casos, ensure_ascii=False)}, r = {{}};\n"
      "Object.keys(C).forEach(function(q) { r[q] = L.filter(function(c) { return normalizarBuscaCidade(c).indexOf("
      "normalizarBuscaCidade(q)) !== -1; }); });\nconsole.log(JSON.stringify(r));")
saida = subprocess.run(['node', '-e', js], capture_output=True, text=True)
r = json.loads(saida.stdout) if saida.returncode == 0 else {}
for q, esperado in casos.items():
    confere(r.get(q) == esperado, f'busca "{q}" -> {esperado}')

print('\n' + (f'{falhas} FALHA(S)' if falhas else 'TODOS OS TESTES PASSARAM'))
sys.exit(1 if falhas else 0)
