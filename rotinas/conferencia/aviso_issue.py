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
VIGIADAS = ('cascata_', 'registro_pos_e5', 'pos_e5_', 'v18e_', 'v18s_', 'd36_', 'k17', 'k19', 'k1k7_',
            'fim_sequencia', 'metricas_', 'resolucao_modis', 'resolucao_appeears')                                                          # prefixos das tarefas vigiadas
# [03/12 ~09h50, pedido do responsável: "avisar somente se der erro e ou terminar"] os avisos de meio de caminho
# (v18e_testes, v18s_testes, d36) saíram: a sequência pós-V18E avisa só falha ou o fim (fim_sequencia.py comenta o resumo)
FIM = {'d38_quadro_final': 'O D37 terminou e o D38 refez a não inferioridade com todos os quadros '
                           '(`pesquisa/resultados_d38/NAO_INFERIORIDADE.md`). Peça ao Claude: "verificar o resultado '
                           'final do D37 e do D38" para o quadro único das decisões.',
       'cascata_e5_testes': 'A cascata terminou a E5 (fichas em `pesquisa/resultados_cascata/`).',
       'resolucao_modis': 'A resolução nativa do MODIS Terra e do MOD16 terminou (exportação em lote e quadrados de 2°): '
                          '`pesquisa/resultados_resolucao/RESULTADOS.md`, seção do fim, e `MODIS_METODO.csv`.',
       'resolucao_appeears': 'O AppEEARS (3ª forma do MODIS Terra e do MOD16) terminou: '
                             '`pesquisa/resultados_resolucao/APPEEARS.md` e `APPEEARS.csv`.'}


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


# [06/12 19h00, D37 emenda 6] quando TODAS estas terminarem bem, um aviso só de "tudo pronto" (uma vez)
D37_FINAIS = ['d37_a0', 'd37_p1', 'd37_p2', 'd37_m1_analise', 'd37_u_analise', 'd37_t4', 'd37_t5', 'd37_s', 'd37_b5', 'd37_d1', 'd37_u_tarde', 'd37_e13']


def d37_completo():
    import glob
    est = {}
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fila_estado_*.json')):
        try:
            for k, v in json.load(open(f)).items():
                if k in D37_FINAIS and (est.get(k, {}).get('situacao') != 'ok'):
                    est[k] = v
        except Exception:  # noqa: BLE001
            pass
    return all(est.get(k, {}).get('situacao') == 'ok' for k in D37_FINAIS)


def disparar_fila(so):
    tok = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    if not tok:
        print('aviso: sem token, fila não disparada', flush=True)
        return False
    req = urllib.request.Request(f'https://api.github.com/repos/{REPO}/actions/workflows/rotina_conferencia.yml/dispatches',
                                 data=json.dumps({'ref': 'validacoes-2', 'inputs': {'so': so}}).encode(), method='POST',
                                 headers={'Authorization': f'Bearer {tok}', 'Accept': 'application/vnd.github+json',
                                          'Content-Type': 'application/json'})
    try:
        urllib.request.urlopen(req, timeout=60).read()
        print('aviso: fila disparada com so=' + so, flush=True)
        return True
    except Exception as x:  # noqa: BLE001
        comentar(f'❌ Não consegui disparar `{so}` depois do D37 ({x}). Precisa de disparo à mão.')
        return False


def depois_da_tarefa(tid, e):
    """Chamado pela fila depois de cada tarefa. Avisa só falha de tarefa vigiada ou o fim de uma sequência."""
    try:
        # [03/12 ~19h55, pedido do responsável: "qualquer falha ou termino quero que me avise"] todas as tarefas avisam
        # falha e término (não só as vigiadas), mencionando o responsável (e-mail e celular pelo GitHub)
        s = e.get('situacao')
        if s == 'falhou':
            comentar(f'❌ **{tid} falhou** ({e.get("fim", "")}, Brasília; código {e.get("codigo")}, '
                     f'{e.get("tentativas")} tentativa(s)). As etapas seguintes ficam paradas. '
                     f'LOG: `rotinas/conferencia/logs/{tid}.txt`.')
        elif s == 'ok' and tid in FIM:
            comentar(f'✅ {FIM[tid]} ({e.get("fim", "")}, Brasília)')
        # [07/12 ~15h, pedido do responsável ("Pode fazer essa correção"): menos e-mails] o término de cada tarefa
        # não avisa mais; avisam só a falha, os marcos do FIM e o D37 inteiro (abaixo). O término segue no
        # registro/PAINEL_FILA.md e no registro/ESTADO_AUTOMATICO.md.
        marca = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'aviso_d37_completo.txt')
        if e.get('situacao') == 'ok' and tid in D37_FINAIS and not os.path.exists(marca) and d37_completo():
            if comentar('🎉 **Todos os testes do D37 (aprovação do SAB_V2) terminaram.** Resultados em '
                        '`pesquisa/resultados_d37/` (A0, P1, P2, M1, U, T4, S, B5, D1). Abra uma conversa com o Claude e '
                        'peça: "verificar o resultado final do D37".'):
                open(marca, 'w').write(e.get('fim', '') + '\n')
                # [09/12, "Pode segurar o disparo automático do d38_quadro_final"] o d38_quadro_final NÃO dispara mais
                # sozinho: é disparado à mão, com "pode" próprio, depois das pendências da emenda 1 do D38 (antes, de
                # 07/12 ~03h50: com o D37 inteiro, a fila disparava o D38 §1; só lê arquivos, sem Earth Engine)
    except Exception as x:  # noqa: BLE001   o aviso nunca derruba a fila
        print('aviso:', x, flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['teste']:
        sys.exit(0 if comentar('🔔 Teste do aviso automático: se você recebeu esta notificação, os avisos de falha e '
                               'de conclusão da cascata e da sequência pós-E5 chegam do mesmo jeito.') else 1)
