# FIM DA SEQUÊNCIA AUTOMÁTICA PÓS-V18E (pedido do responsável em 03/12/2026, ~09h50: "Deixa tudo atualizado no GitHub,
# tudo automatizado lá tbm, avisar somente se der erro e ou terminar"). Última tarefa da cadeia SEQ_V18S da fila
# (rotinas/conferencia/fila.py): V18S (ensaio, asset, testes) → métricas completas → D36 com o litoral novo → K17 → K19 → K1–K7 (5 partes).
#   1. junta o resultado de cada passo (V18E e V18S do VEREDITOS.md; D36; quadro final da K17 e da K19; quantos números
#      de cada K1–K7 batem) em registro/FIM_SEQUENCIA_V18S.md;
#   2. comenta o resumo na issue #25 (github-actions[bot], mencionando o responsável);
#   3. desliga de novo o encadeamento a cada 3 h (rotina_encadear.yml), que foi religado só para esta sequência.
# Só lê o repositório e escreve no GitHub (arquivo, comentário, desligar a rotina). Nada no Earth Engine.
#     python rotinas/conferencia/fim_sequencia.py          (FIM_SECO=1: só escreve o arquivo, sem comentar nem desligar)
import csv
import glob
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
BRT = timezone(timedelta(hours=-3))
MAX_SECAO = 6000                     # caracteres por passo no comentário (o GitHub aceita até 65 mil no total)
ESPERA_PODE = ('gravar a V1.8 no SAB_V1 ("pode gravar")',
               'o PR do sab_pedido (precipitação; decisão 10; rascunho no branch precipitacao-v18, falta o painel)',
               'as rodadas do SAB_V2')
# [03/12 14h37] a resolução foi fechada (ficha 11); o MODIS Terra e o MOD16 entram depois desta sequência (resolucao_modis)


def ler(rel):
    try:
        return open(os.path.join(RAIZ, rel), encoding='utf-8', errors='replace').read()
    except OSError:
        return ''


def secao_vereditos(etapa):
    """A seção '## <etapa>...' do VEREDITOS.md da cascata."""
    m = re.search(rf'^## {etapa}\b[^\n]*\n(.*?)(?=^## |\Z)', ler('pesquisa/resultados_cascata/VEREDITOS.md'), re.S | re.M)
    return m.group(0).strip() if m else f'(sem a seção {etapa} em pesquisa/resultados_cascata/VEREDITOS.md)'


def d36():
    txt = ler('pesquisa/resultados_d36/FATOR_CLIMA.md')
    if not txt:
        return '(sem pesquisa/resultados_d36/FATOR_CLIMA.md)'
    sec = re.search(r'^## Precipita[^\n]*\n(.*?)(?=^## |\Z)', txt, re.S | re.M)
    linhas = (sec.group(0) if sec else txt).splitlines()
    cab = [l for l in linhas if l.startswith('| Estrato') or l.startswith('|---')][:2]
    sel = [l for l in linhas if l.startswith('| Brasil') or l.startswith('| costa')]
    return '\n'.join([linhas[0]] + [''] + cab + sel) if sel else '(quadro da precipitação não encontrado)'


def metricas():
    txt = ler('pesquisa/resultados_cascata/METRICAS_COMPLETAS.md')
    m = re.search(r'^## Resumo \(Brasil\)\n(.*?)(?=^## |\Z)', txt, re.S | re.M)
    return (m.group(1).strip()[:MAX_SECAO * 2] + '\n\nPor região: `pesquisa/resultados_cascata/METRICAS_COMPLETAS.md`.'
            if m else '(sem pesquisa/resultados_cascata/METRICAS_COMPLETAS.md)')


def ultima_pasta(qual):
    ps = sorted(p for p in glob.glob(os.path.join(RAIZ, 'rotinas', 'resultados', qual, '*')) if os.path.isdir(p))
    return ps[-1] if ps else None


def quadro_k(qual, log, marca):
    p = ultima_pasta(qual)
    if not p:
        return f'(sem rotinas/resultados/{qual}/)'
    txt = open(os.path.join(p, log), encoding='utf-8', errors='replace').read() if os.path.exists(
        os.path.join(p, log)) else ''
    i = txt.find(marca)
    corpo = txt[i:].strip() if i >= 0 else '(o LOG não chegou ao quadro final)'
    return f'`{os.path.relpath(p, RAIZ)}/{log}`\n\n```\n{corpo[:MAX_SECAO]}\n```'


def k1k7():
    L = ['| Parte | K | Batem | Não batem | Outros |', '|---|---|---|---|---|']
    for n in ('grade', 'k4', 'k2k5', 'k3', 'k7'):
        arq = os.path.join(RAIZ, 'rotinas', 'resultados', 'k1_k7', n, 'K1_K7_esperado_x_obtido.csv')
        if not os.path.exists(arq):
            L.append(f'| {n} | — | — | — | sem resultado |')
            continue
        cont = {}
        with open(arq, encoding='utf-8-sig') as f:
            for r in csv.DictReader(f, delimiter=';'):
                b = str(r.get('bate', '')).strip().lower()
                tipo = 'sim' if b in ('true', 'sim', '1', 'ok', '✅') else 'nao' if b in ('false', 'não', 'nao', '0', '❌') else 'outro'
                c = cont.setdefault(r.get('K', '?'), {'sim': 0, 'nao': 0, 'outro': 0})
                c[tipo] += 1
        for k, c in sorted(cont.items()):
            L.append(f'| {n} | {k} | {c["sim"]} | {c["nao"]} | {c["outro"]} |')
    return '\n'.join(L)


def situacoes():
    sys.path.insert(0, AQUI)
    import fila
    st = fila.ler()
    return '\n'.join(f'- {t}: {st.get(t, {}).get("situacao", "?")} (fim {st.get(t, {}).get("fim", "—")})'
                     for t in fila.SEQ_V18S if t != 'fim_sequencia_v18s')


def montar():
    agora = datetime.now(BRT).strftime('%d/%m/%Y %H:%M')
    partes = [
        f'# Fim da sequência automática pós-V18E ({agora}, Brasília)', '',
        'Pedido do responsável em 03/12/2026 (~09h50): tudo automatizado no GitHub, aviso só em erro ou no fim. '
        'Nada foi gravado no SAB_V1; K17, K19 e K1–K7 só leram o Earth Engine.', '',
        '## Situação de cada passo', '', situacoes(), '',
        '## V1.8 estratificada (V18E) contra a E0', '', secao_vereditos('V18E')[:MAX_SECAO], '',
        '## V1.8 estratificada com transição suave nas divisas (V18S, D26) contra a E0', '',
        secao_vereditos('V18S')[:MAX_SECAO], '',
        '## Métricas completas, Brasil: hoje (E0) × V18E × V18S (viés, |viés|, MAE, RMSE, ubRMSE, r, KGE, NSE)', '',
        metricas(), '',
        '## D36 refeito com o litoral novo (só registro): linhas Brasil e costa da precipitação', '', d36(), '',
        '## K17 (como está, motor V1.0–V1.5)', '', quadro_k('k17', 'LOG_K17.txt', 'RESULTADO FINAL K17'), '',
        '## K19 (como está)', '', quadro_k('k19', 'LOG_K19.txt', 'RESULTADO K19'), '',
        '## K1–K7 reconstruídas: quantos números do roteiro batem', '', k1k7(), '',
        '## Continua esperando o "pode" do responsável', ''] + [f'- {x}' for x in ESPERA_PODE] + ['']
    return '\n'.join(partes)


def main():
    texto = montar()
    open(os.path.join(RAIZ, 'registro', 'FIM_SEQUENCIA_V18S.md'), 'w', encoding='utf-8').write(texto)
    print(texto)
    if os.environ.get('FIM_SECO') == '1':
        return 0
    sys.path.insert(0, AQUI)
    import aviso_issue
    corpo = ('✅ **A sequência automática terminou** (V18S → métricas completas → D36 → K17 → K19 → K1–K7). Resumo completo em '
             '`registro/FIM_SEQUENCIA_V18S.md`.\n\n' + texto.split('\n', 2)[2])
    ok = aviso_issue.comentar(corpo[:60000])
    r = subprocess.run(['gh', 'workflow', 'disable', 'rotina_encadear.yml'], cwd=RAIZ)
    print('encadeamento a cada 3 h desligado' if r.returncode == 0 else f'gh workflow disable: código {r.returncode}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
