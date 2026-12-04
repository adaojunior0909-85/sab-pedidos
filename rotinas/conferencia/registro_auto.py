# REGISTRO AUTOMÁTICO, SEM IA (03/12/2026, pedido do responsável antes de desligar a conversa: "apos finalizar as coisas
# do github voce consegue atualizar as informações sem estar com a IA e gastar tokens?").
# Chamado pela fila (Action do GitHub) quando uma tarefa vigiada termina (ok ou falhou). Escreve, só por script:
#   1. uma linha no topo da tabela de registro/AUDITORIA_PROJETO.md, marcada "automático";
#   2. a mesma linha em registro/ESTADO_AUTOMATICO.md (só acrescenta; histórico completo);
#   3. o bloco entre <!-- AUTO-INICIO --> e <!-- AUTO-FIM --> no topo de registro/CONTINUAR_AQUI.md (as 15 mais novas).
# A fila sobe os três arquivos no commit seguinte. Nunca derruba a fila (erros só vão para o log).
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
REG = os.path.join(RAIZ, 'registro')
VIGIADAS = ('v18s_', 'metricas_', 'd36_', 'k17', 'k19', 'k1k7_', 'fim_sequencia', 'resolucao_modis',
            'resolucao_appeears', 'appeears_', 'solo_', 'sab_v2_', 'm2_pixels', 'd24_', 'gravar_v18', 'conferencia_v18')
INI, FIM = '<!-- AUTO-INICIO -->', '<!-- AUTO-FIM -->'


def ultima_linha(tid):
    try:
        ls = [l.strip() for l in open(os.path.join(AQUI, 'logs', f'{tid}.txt'), encoding='utf-8', errors='replace')
              if l.strip()]
        return ls[-1][:160].replace('|', '/') if ls else ''
    except OSError:
        return ''


def execucao():
    rid = os.environ.get('GITHUB_RUN_ID')
    return (f"{os.environ.get('GITHUB_SERVER_URL', 'https://github.com')}/"
            f"{os.environ.get('GITHUB_REPOSITORY', 'adaojunior0909-85/sab-pedidos')}/actions/runs/{rid}") if rid else 'local'


def linha(tid, e, resultado=''):
    sit = e.get('situacao')
    marca = '✅' if sit == 'ok' else '❌'
    quando = (e.get('fim') or '').replace(':', 'h')
    return (f"| {quando} BRT (automático, sem IA) | {marca} Tarefa `{tid}` terminou: **{sit}** (início {e.get('inicio', '?')}, "
            f"código {e.get('codigo', '?')}, {e.get('tentativas', '?')} tentativa(s)). Última linha do LOG: {ultima_linha(tid)} "
            f"| {('`' + resultado + '`, ') if resultado else ''}`rotinas/conferencia/logs/{tid}.txt` "
            f"| Sequência autorizada (pedido de 03/12 ~09h50 \"Deixa tudo atualizado no GitHub, tudo automatizado\"; "
            f"linhas de `encadeamento.json`) | {execucao()} |")


def registrar(tid, e, resultado=''):
    try:
        if not tid.startswith(VIGIADAS) or e.get('situacao') not in ('ok', 'falhou'):
            return
        L = linha(tid, e, resultado)
        # 1. auditoria: no topo da tabela (logo depois da linha |---|)
        arq = os.path.join(REG, 'AUDITORIA_PROJETO.md')
        if os.path.exists(arq):
            s = open(arq, encoding='utf-8').read()
            i = s.find('|---|')
            if i >= 0:
                j = s.index('\n', i) + 1
                s = s[:j] + L + '\n' + s[j:]
                open(arq, 'w', encoding='utf-8').write(s)
        # 2. histórico completo
        hist = os.path.join(REG, 'ESTADO_AUTOMATICO.md')
        if not os.path.exists(hist):
            open(hist, 'w', encoding='utf-8').write(
                '# Estado automático da fila (escrito pela Action, sem IA)\n\nUma linha por tarefa vigiada que terminou, '
                'a mais nova embaixo. Os resultados ficam nos arquivos citados.\n\n'
                '| Quando | O quê | Onde | Autorização | Execução |\n|---|---|---|---|---|\n')
        open(hist, 'a', encoding='utf-8').write(L + '\n')
        # 3. bloco no topo do CONTINUAR_AQUI
        arq = os.path.join(REG, 'CONTINUAR_AQUI.md')
        if os.path.exists(arq):
            linhas = [l for l in open(hist, encoding='utf-8') if l.startswith('| ') and 'automático' in l][-15:]
            bloco = (f'{INI}\n## Estado automático (atualizado pela Action, sem IA; histórico em `registro/ESTADO_AUTOMATICO.md`)\n\n'
                     '| Quando | O quê | Onde | Autorização | Execução |\n|---|---|---|---|---|\n'
                     + ''.join(reversed(linhas)) + f'{FIM}\n')
            s = open(arq, encoding='utf-8').read()
            if INI in s and FIM in s:
                s = s[:s.index(INI)] + bloco + s[s.index(FIM) + len(FIM) + 1:]
            else:
                k = s.index('\n') + 1          # logo depois do título
                s = s[:k] + '\n' + bloco + s[k:]
            open(arq, 'w', encoding='utf-8').write(s)
        print(f'registro automático: {tid} ({e.get("situacao")})', flush=True)
    except Exception as x:  # noqa: BLE001
        print('registro automático:', str(x)[:200], flush=True)


if __name__ == '__main__':
    registrar(sys.argv[1], {'situacao': sys.argv[2], 'fim': sys.argv[3] if len(sys.argv) > 3 else ''})
