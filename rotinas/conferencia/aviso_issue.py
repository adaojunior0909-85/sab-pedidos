# [03/12/2026, pedido do responsável] AVISO SEM GASTAR TOKENS DO CLAUDE: quando uma etapa vigiada falha ou quando a
# sequência chega ao fim, a própria fila comenta na issue #25 como github-actions[bot], mencionando o responsável.
# Comentário da conta do responsável não gera notificação para ele; o do bot gera (e-mail e app do GitHub).
# Só escreve no GitHub (comentário na issue); nada no Earth Engine.
#     python rotinas/conferencia/aviso_issue.py teste      (comentário de teste)
import json
import os
import sys
import urllib.request

REPO = os.environ.get('GITHUB_REPOSITORY') or 'adaojunior0909-85/sab-pedidos'
ISSUE = 25
QUEM = 'adaojunior0909-85'
VIGIADAS = ('cascata_', 'registro_pos_e5', 'pos_e5_', 'v18e_', 'v18s_', 'd36_')      # prefixos das tarefas vigiadas
FIM = {'cascata_e5_testes': 'A cascata terminou a E5 (fichas em `pesquisa/resultados_cascata/`).',
       'v18e_testes': 'A sequência automática terminou o item 4 (rodada estratificada da V1.8 no SAB_SIM). '
                      'O próximo passo (gravar no SAB_V1) espera o seu "pode gravar".',
       'v18s_testes': 'A V1.8 estratificada com transição suave nas divisas (D26) terminou os testes '
                      '(`pesquisa/resultados_cascata/V18S.md`). Gravar no SAB_V1 continua esperando o seu "pode gravar".',
       'd36_fator_clima': 'O D36 foi refeito com o litoral novo (só registro; `pesquisa/resultados_d36/`).'}


def comentar(texto):
    tok = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if not tok:
        print('aviso: sem token, comentário não enviado', flush=True)
        return False
    corpo = f'@{QUEM} {texto}\n\n---\n_Aviso automático da fila (`rotinas/conferencia/aviso_issue.py`)_'
    req = urllib.request.Request(f'https://api.github.com/repos/{REPO}/issues/{ISSUE}/comments',
                                 data=json.dumps({'body': corpo}).encode(), method='POST',
                                 headers={'Authorization': f'Bearer {tok}', 'Accept': 'application/vnd.github+json',
                                          'Content-Type': 'application/json'})
    for i in range(3):
        try:
            urllib.request.urlopen(req, timeout=60).read()
            print('aviso: comentário enviado na issue', ISSUE, flush=True)
            return True
        except Exception as e:  # noqa: BLE001
            print(f'aviso: falhou ({e}); tentativa {i + 1}', flush=True)
    return False


def depois_da_tarefa(tid, e):
    """Chamado pela fila depois de cada tarefa. Avisa só falha de tarefa vigiada ou o fim de uma sequência."""
    try:
        if not tid.startswith(VIGIADAS):
            return
        s = e.get('situacao')
        if s == 'falhou':
            comentar(f'❌ **{tid} falhou** ({e.get("fim", "")}, Brasília; código {e.get("codigo")}, '
                     f'{e.get("tentativas")} tentativa(s)). As etapas seguintes ficam paradas. '
                     f'LOG: `rotinas/conferencia/logs/{tid}.txt`.')
        elif s == 'ok' and tid in FIM:
            comentar(f'✅ {FIM[tid]} ({e.get("fim", "")}, Brasília)')
    except Exception as x:  # noqa: BLE001   o aviso nunca derruba a fila
        print('aviso:', x, flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['teste']:
        sys.exit(0 if comentar('🔔 Teste do aviso automático: se você recebeu esta notificação, os avisos de falha e '
                               'de conclusão da cascata e da sequência pós-E5 chegam do mesmo jeito.') else 1)
