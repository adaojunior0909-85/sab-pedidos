# ENCADEAMENTO AUTOMÁTICO DA FILA + PAINEL (roda no GitHub a cada 3 h pela rotina_encadear.yml; não depende do Claude).
#   1. Painel: registro/PAINEL_FILA.md com cada cadeia (arquivo fila_estado_<cadeia>.json), as tarefas DELA, a situação,
#      o fim e a última linha do LOG. Marcas antigas copiadas de outras cadeias não entram (só as tarefas do nome).
#   2. Encadeamento: rotinas/conferencia/encadeamento.json lista "quando estas tarefas estiverem ok nesta cadeia,
#      dispare esta outra cadeia". Só dispara análises já planejadas (só leitura no Earth Engine), uma vez cada uma
#      (rotinas/conferencia/encadeado.json guarda o que já foi disparado). Nunca grava no Earth Engine, nunca faz merge.
#      [30/11/2026, 20h] Regra 0 do CLAUDE.md: só dispara a linha que tem "autorizado" preenchido (a data do "pode" do
#      responsável); sem isso, o painel mostra "ESPERANDO AUTORIZAÇÃO".
#     python rotinas/conferencia/encadear.py          (ENCADEAR_SECO=1: só mostra o que faria, sem disparar)
import glob
import json
import os
import urllib.request
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
BRT = timezone(timedelta(hours=-3))
REPO = os.environ.get('GITHUB_REPOSITORY') or 'adaojunior0909-85/sab-pedidos'
ICONE = {'ok': '✅', 'rodando': '⏳', 'pendente': '⌛', 'falhou': '❌'}


def ler(arq, padrao):
    try:
        return json.load(open(arq, encoding='utf-8'))
    except Exception:  # noqa: BLE001
        return padrao


def cadeias():
    out = {}
    for arq in sorted(glob.glob(os.path.join(AQUI, 'fila_estado_*.json'))):
        nome = os.path.basename(arq)[len('fila_estado_'):-5]
        out[nome] = ler(arq, {})
    return out


def tarefas_da_cadeia(nome, estado):
    """As tarefas que a cadeia rodou de fato: as do nome (d12_treino_d14_d22 → d12_treino, d14_d22)."""
    return [t for t in estado if nome == t or nome.startswith(t + '_') or nome.endswith('_' + t) or f'_{t}_' in nome]


def ultima_linha(tarefa):
    arq = os.path.join(AQUI, 'logs', f'{tarefa}.txt')
    try:
        linhas = [l.strip() for l in open(arq, encoding='utf-8', errors='replace') if l.strip()]
        return linhas[-1][:140].replace('|', '/') if linhas else ''
    except OSError:
        return ''


def _quando(e, agora=None):
    """Momento da marca (dd/mm HH:MM do fim ou do início, sem ano: vale o ano de agora ou o anterior, o que não
    passar de 1 dia à frente); marca sem hora (cópia antiga) fica por último."""
    agora = (agora or datetime.now()).replace(tzinfo=None)
    t = e.get('fim') or e.get('inicio') or ''
    for ano in (agora.year, agora.year - 1):
        try:
            q = datetime.strptime(f"{ano}/{t}", '%Y/%d/%m %H:%M')
        except (ValueError, TypeError):
            continue
        if q <= agora + timedelta(days=1):              # [11/12/2026] marca sem ano: a mais recente até 1 dia à frente
            return q
    return datetime.min


def painel(cad):
    """Uma linha por tarefa, com a marca mais recente entre todas as cadeias (as cópias antigas de "rodando" que
    ficam nos arquivos de outras cadeias não contam)."""
    agora = datetime.now(BRT).strftime('%d/%m/%Y %H:%M')
    melhor = {}
    for nome, est in cad.items():
        for t in tarefas_da_cadeia(nome, est):
            e = est[t]
            if t not in melhor or _quando(e) > _quando(melhor[t][1]):
                melhor[t] = (nome, e)
    L = [f'# Painel da fila (atualizado sozinho a cada 3 h; último: {agora}, Brasília)', '',
         'Gerado por `rotinas/conferencia/encadear.py`. ✅ ok · ⏳ rodando · ⌛ pendente · ❌ falhou. Uma linha por tarefa '
         '(a marca mais recente).', '',
         '| Tarefa | Cadeia | Situação | Fim | Última linha do LOG |', '|---|---|---|---|---|']
    abertas = []
    for t, (nome, e) in sorted(melhor.items()):
        s = e.get('situacao', '?')
        L.append(f'| {t} | `{nome}` | {ICONE.get(s, s)} {s} | {e.get("fim") or "—"} | {ultima_linha(t)} |')
        if s != 'ok':
            abertas.append(f'{t} ({s})')
    L += ['', f'**Em aberto:** {", ".join(abertas) if abertas else "nada"}.', '']
    os.makedirs(os.path.join(RAIZ, 'registro'), exist_ok=True)
    open(os.path.join(RAIZ, 'registro', 'PAINEL_FILA.md'), 'w', encoding='utf-8').write('\n'.join(L))
    print(f'painel: {len(melhor)} tarefas; em aberto: {len(abertas)}')


def disparar(so):
    tok = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    # [03/12 19h50] a rodada da fila toda pode ter desligado o workflow; religa antes (idempotente; 204 se já ligado)
    try:
        urllib.request.urlopen(urllib.request.Request(
            f'https://api.github.com/repos/{REPO}/actions/workflows/rotina_conferencia.yml/enable', method='PUT',
            headers={'Authorization': f'Bearer {tok}', 'Accept': 'application/vnd.github+json'}), timeout=60).read()
    except Exception as x:  # noqa: BLE001
        print('religar o workflow:', str(x)[:150], flush=True)
    req = urllib.request.Request(
        f'https://api.github.com/repos/{REPO}/actions/workflows/rotina_conferencia.yml/dispatches',
        data=json.dumps({'ref': 'validacoes-2', 'inputs': {'so': so}}).encode(), method='POST',
        headers={'Authorization': f'Bearer {tok}', 'Accept': 'application/vnd.github+json'})
    urllib.request.urlopen(req, timeout=60).read()


def encadear(cad, so_quando=None):
    """Dispara as linhas autorizadas e prontas; devolve a lista do que disparou. so_quando=<tarefa>: só as linhas que
    esperam essa tarefa (gancho da fila no fim de cada tarefa ok, [03/12]); nesse modo o painel não é mexido."""
    regras = ler(os.path.join(AQUI, 'encadeamento.json'), [])
    disparados = []
    arq_feito = os.path.join(AQUI, 'encadeado.json')
    feito = ler(arq_feito, {})
    seco = os.environ.get('ENCADEAR_SECO') == '1'
    aguardando = []
    for r in regras:
        alvo = r['disparar']
        if so_quando and so_quando not in r['quando']:
            continue
        if alvo in feito or os.path.exists(os.path.join(AQUI, f'fila_estado_{alvo.replace(",", "_")}.json')):
            continue
        est = cad.get(r['cadeia'], {})
        prontas = all(est.get(t, {}).get('situacao') == 'ok' for t in r['quando'])
        autorizado = bool(str(r.get('autorizado') or '').strip())      # regra 0: só com o "pode" do responsável
        situ = ('esperando ' + ', '.join(r['quando']) if not prontas
                else 'pronto para disparar' if autorizado else 'pronto, ESPERANDO AUTORIZAÇÃO do responsável')
        print(f'{alvo}: {situ}')
        aguardando.append(f'{alvo}: {situ}')
        if prontas and autorizado and not seco:
            disparar(alvo)
            feito[alvo] = {'disparado_em': datetime.now(BRT).strftime('%d/%m/%Y %H:%M'), 'motivo': r.get('motivo', '')}
            disparados.append(alvo)
            print(f'   ✅ disparado: {alvo}')
    if not seco and (disparados or not so_quando):
        json.dump(feito, open(arq_feito, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if aguardando and not so_quando:                                    # o painel mostra o que espera
        p = os.path.join(RAIZ, 'registro', 'PAINEL_FILA.md')
        open(p, 'a', encoding='utf-8').write('**Próximos passos planejados:** ' + '; '.join(aguardando) + '.\n')
    return disparados


def resumo_resultados():
    """registro/RESUMO_RESULTADOS.md: a decisão de cada teste de todas as variáveis (seção "## Decisão" de cada arquivo
    de pesquisa/resultados_*/), para o responsável e o Claude só lerem. Gerado sozinho; nada é decidido aqui."""
    import re
    L = ['# Resumo de todos os resultados (gerado sozinho a cada 3 h; só leitura)', '',
         f'Atualizado em {datetime.now(BRT).strftime("%d/%m/%Y %H:%M")} (Brasília). Cada linha é a seção "Decisão" de um '
         'arquivo de resultado, pela regra fixada antes de rodar. Detalhes no arquivo de cada linha.', '',
         '| Teste | Arquivo | Decisão |', '|---|---|---|']
    n = 0
    for arq in sorted(glob.glob(os.path.join(RAIZ, 'pesquisa', 'resultados_*', '*.md'))):
        txt = open(arq, encoding='utf-8', errors='replace').read()
        m = re.search(r'^## Decis[^\n]*\n+(.+?)(?:\n\n|\Z)', txt, re.S | re.M)
        if not m:
            continue
        dec = ' '.join(m.group(1).split()).replace('|', '/')[:400]
        teste = os.path.basename(os.path.dirname(arq)).replace('resultados_', '').upper()
        L.append(f'| {teste} | `{os.path.relpath(arq, RAIZ)}` | {dec} |')
        n += 1
    open(os.path.join(RAIZ, 'registro', 'RESUMO_RESULTADOS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(f'resumo: {n} decisões')


if __name__ == '__main__':
    try:                                   # dispara à mão a capa se o GitHub pulou o horário
        import vigia_agendamentos
        vigia_agendamentos.vigiar()
    except Exception as e:
        print('vigia:', e)
    try:                                   # [03/12] vigia das cadeias: parada ou travada → rodada so=vigia avisa e religa
        import vigia_fila
        if any(p[0] == 'parada' for p in vigia_fila.problemas()):   # [07/12] travada não chama mais o vigia (sem aviso)
            disparar('vigia')
            print('vigia: problema achado; rodada so=vigia disparada', flush=True)
    except Exception as e:
        print('vigia das cadeias:', e)
    c = cadeias()
    painel(c)
    encadear(c)
    resumo_resultados()
