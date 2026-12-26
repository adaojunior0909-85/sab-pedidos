# A 2026.12.7 do painel só muda o texto de 5 linhas do dicionário (textos do nº 434 e o aviso do vento no Sul), a versão
# e o cabeçalho. Pedido do responsável de 26/12/2026: a versão aparece na tela com a data primeiro, "25/12/2026, versão 7". Rodar (dentro da pasta montada da entrega): python3 testes/teste_06_2026_12_7.py
import os
import re
import shutil
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'automacao_email', 'sab_pedidos'))
import sab_pedido as sp  # noqa: E402

caminho = os.path.join(AQUI, '..', '06_painel_sab_2026_12_7_PRONTO.js')
ler = lambda n: open(os.path.join(AQUI, '..', n), encoding='utf-8').read()
novo, velho = ler('06_painel_sab_2026_12_7_PRONTO.js'), ler('06_painel_sab_2026_12_6_PRONTO.js')
falhas = 0


def confere(c, m):
    global falhas
    print(('  ok   ' if c else '  FALHA ') + m)
    falhas += 0 if c else 1


MUDAM = ('Precipitacao_mm', 'Umidade_Relativa_Porc', 'Vento_ms', 'Radiacao_Solar_MJ_m2', 'Evapotranspiracao_Potencial_mm')
DESC = r"(ee\.Feature\(null, \{'Variavel': '(%s)', 'Descricao': ')([^']*)(')" % '|'.join(MUDAM)


def neutro(src):
    src = re.sub(r"// 25/12/2026, VERSÃO 7 \(2026\.12\.7\).*?(?=// VERSÃO 2026\.12\.4 )", '', src, flags=re.S)
    src = re.sub(r"versao: '(2026\.12\.6|25/12/2026, versão 7)', // (\[2026\.12\.7\][^;]*; )?", "versao: 'X', // ", src)
    src = re.sub(r"painel\.add\(ui\.Label\('Versão do painel: ' \+ CFG\.versao,[^\n]*\n", '', src)
    return re.sub(DESC, r'\1<texto>\4', src)


confere(neutro(novo) == neutro(velho), 'fora do cabeçalho, da versão e das 5 linhas do dicionário, igual à 2026.12.6')
confere("versao: '25/12/2026, versão 7'" in novo, 'versão com a data primeiro: 25/12/2026, versão 7')
confere("painel.add(ui.Label('Versão do painel: ' + CFG.versao," in novo, 'a versão aparece na tela do painel')
confere(novo.split('\n')[2].startswith('// 25/12/2026, VERSÃO 7 (2026.12.7)'), 'o cabeçalho começa pela data')
rot = {v: d for v, d, u in sp.DICIONARIO}
painel = {m.group(2): m.group(3) for m in re.finditer(DESC, novo)}
for v in MUDAM:
    # o aviso do vento entra no painel aqui e na rotina no item 6 (nº 442); a comparação é sem os espaços do fim
    esperado = rot[v].rstrip()
    if v == 'Vento_ms' and '1969' not in esperado:
        esperado += ' No Sul, no historico (BR-DWGD), como o autor publica, ha degraus na serie em outubro de 1969 e em janeiro de 2006 que nao sao do clima: atencao a tendencias. O SAB nao publica a tendencia de 1961 a 2025 do vento no Sul que vem do BR-DWGD, nem a da evapotranspiracao de referencia que usa esse vento, por causa desses degraus. O valor diario continua.'
    confere(painel.get(v, '').rstrip() == esperado, f'{v}: texto igual ao da rotina {sp.VERSAO_ROTINA} (no vento, com o aviso)')
confere(not any('em teste' in painel.get(v, '') or 'gravados pela V1.7' in painel.get(v, '') for v in MUDAM), 'nenhum "em teste"')
confere('outubro de 1969' in painel.get('Vento_ms', '') and 'janeiro de 2006' in painel.get('Vento_ms', ''), 'aviso do vento no Sul')
if shutil.which('node'):
    confere(subprocess.run(['node', '--check', caminho]).returncode == 0, 'o Node lê o arquivo sem erro de sintaxe')
print('TODOS OS TESTES PASSARAM' if not falhas else f'{falhas} FALHA(S)')
sys.exit(1 if falhas else 0)
