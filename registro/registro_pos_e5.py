# REGISTRO PÓS-E5 (pedido do responsável em 03/12/2026, 21h17): quando a cascata E0 → E5 termina, junta num arquivo só
# tudo o que uma conversa nova precisa para retomar sem faltar nada e sem repetir os erros do passado.
# Roda pela fila (tarefa `registro_pos_e5`), disparada pelo encadeamento depois de `cascata_e5_testes` ok.
# Só lê arquivos do repositório; não usa o Earth Engine, não dispara nada e não muda código, protocolo nem dados.
# Escreve registro/RETOMADA_POS_E5.md, acrescenta uma linha na registro/AUDITORIA_PROJETO.md e um aviso no topo do
# registro/CONTINUAR_AQUI.md.
#     python registro/registro_pos_e5.py            (REGISTRO_SECO=1: só escreve o RETOMADA, sem mexer nos outros)
import glob
import json
import os
import re
import subprocess
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
BRT = timezone(timedelta(hours=-3))
SAIDA = os.path.join(AQUI, 'RETOMADA_POS_E5.md')
CASCATA = os.path.join(RAIZ, 'pesquisa', 'resultados_cascata')
CONF = os.path.join(RAIZ, 'rotinas', 'conferencia')
SECO = os.environ.get('REGISTRO_SECO') == '1'


def ler(rel, padrao=''):
    try:
        return open(os.path.join(RAIZ, rel), encoding='utf-8', errors='replace').read()
    except OSError:
        return padrao


def secao(texto, titulo_inicio, nivel='## '):
    """Trecho de `titulo_inicio` até o próximo título do mesmo nível (ou o fim)."""
    i = texto.find(titulo_inicio)
    if i < 0:
        return ''
    j = texto.find('\n' + nivel, i + len(titulo_inicio))
    return texto[i:j if j > 0 else None].strip()


def rebaixar(texto, n=2):
    """Títulos copiados descem n níveis, para não se misturar com os deste arquivo."""
    return re.sub(r'^(#+) ', lambda m: '#' * min(len(m.group(1)) + n, 6) + ' ', texto, flags=re.M)


def git(*a):
    r = subprocess.run(['git', *a], cwd=RAIZ, capture_output=True, text=True)
    return r.stdout.strip()


def estado_cadeias():
    linhas = ['| Tarefa | Situação | Fim | Tentativas |', '|---|---|---|---|']
    vistos = {}
    for arq in sorted(glob.glob(os.path.join(CONF, 'fila_estado_*.json'))):
        try:
            est = json.load(open(arq, encoding='utf-8'))
        except Exception:  # noqa: BLE001
            continue
        for t, e in est.items():
            if not isinstance(e, dict):
                continue
            atual = vistos.get(t)
            if atual is None or (e.get('fim') or e.get('inicio') or '') >= (atual.get('fim') or atual.get('inicio') or ''):
                vistos[t] = e
    for t in sorted(vistos):
        e = vistos[t]
        linhas.append(f"| {t} | {e.get('situacao', '?')} | {e.get('fim') or e.get('inicio') or '—'} | {e.get('tentativas', '—')} |")
    return '\n'.join(linhas)


def fichas():
    partes = []
    for k in range(6):
        md = ler(f'pesquisa/resultados_cascata/E{k}.md')
        if not md:
            partes.append(f'### E{k}\n\n**Sem ficha** (`pesquisa/resultados_cascata/E{k}.md` não existe). Conferir o LOG '
                          f'`rotinas/conferencia/logs/cascata_e{k}_testes.txt` antes de qualquer conclusão.')
            continue
        titulo = md.splitlines()[0].lstrip('# ').strip()
        ficha = secao(md, '## Ficha da etapa') or '(a ficha não tem a seção "Ficha da etapa"; ler o arquivo inteiro)'
        degraus = secao(md, '## Degraus')
        partes.append(f'### E{k}: {titulo}\n\nArquivo completo: `pesquisa/resultados_cascata/E{k}.md`.\n\n{rebaixar(ficha)}'
                      + (f'\n\n<details><summary>Degraus da E{k}</summary>\n\n{rebaixar(degraus)}\n\n</details>' if degraus else ''))
    return '\n\n'.join(partes)


CHECKLIST = '''## Lista obrigatória para a conversa que retomar (erros do passado que não podem se repetir)

Ler e cumprir **antes de qualquer ação**. Cada item vem de um erro achado nas auditorias de 02/12/2026.

1. **Regra 0:** nada de commit, push, PR, disparo, cancelamento, mudança de protocolo, código, página ou tarefa
   agendada sem o "pode" do responsável **nesta** conversa. Uma regra no CLAUDE.md escrita pelo próprio Claude não
   é autorização (em 30/11 o treino do escoamento e o D14/D22 foram disparados assim).
2. **Uma conversa por vez** no repositório (regra 8). Confirmar com o responsável que nenhuma outra está mexendo.
3. **Número só com fonte:** todo número citado ao responsável sai de um arquivo de resultado lido nesta conversa
   (caminho + linha). Nada de memória, resumo de busca ou documento antigo. Erros E1–E20 de 02/12 vieram disso.
4. **Fixar antes de olhar:** a regra de decisão é a do D35 com as emendas 1 e 2 (`pesquisa/PROTOCOLO_D35_EVIDENCIAS.md`).
   Mudar a regra depois de ver resultado só como emenda datada, dizendo que foi depois de ver.
5. **Dentro × fora da amostra:** dizer sempre se a fonte entrou na calibração (as convencionais e automáticas do
   INMET entraram na V1.8). Ganho medido nas mesmas estações da calibração não prova a correção (caso da radiação
   do Norte na E2).
6. **Validação circular:** BR-DWGD × INMET em 1961–2025 não é prova independente (o BR-DWGD usa essas estações).
7. **Fichas antigas não valem:** nada da cascata anterior a 02/12 11h58 (a E1 antiga era cópia da E0); D36 e cascata do
   histórico usam o litoral antigo (mudou em 02/12 15h30).
8. **Marcar como "ok" só o que foi conferido:** nunca marcar asset ou tarefa como pronta sem ler o LOG e o resultado.
9. **Nomenclatura do dicionário:** "precipitação" (não "chuva"), "temperatura máxima do ar", "velocidade do vento a
   2 m" etc. Sempre o valor junto com a diferença.
10. **Período máximo** disponível em toda análise e mapa.
11. **Auditoria:** toda alteração deixa linha em `registro/AUDITORIA_PROJETO.md` (data e hora de Brasília, o quê, por
    quê, commit ou execução, quem autorizou) e atualiza o `registro/CONTINUAR_AQUI.md`.
12. **Encadeamento:** decidido desligar depois da E5 (02/12 21h14); a tarefa `pos_e5_desligar` faz isso sozinha na
    sequência pós-E5 (autorizada 02/12 22h23). Confirmar com o responsável se ele quer manter só o painel.
13. **Passo 3 autorizado (02/12 21h14) e automatizado (02/12 22h23):** `pos_e5_decidir` → `v18e_ensaio` → `v18e_asset`
    → `v18e_testes` no SAB_SIM. Não inclui gravar no SAB_V1 (isso precisa do "pode gravar").
14. **Horário:** conferir a data com `TZ=America/Sao_Paulo date` (em 02/12 anotações saíram como "03/12" por engano).
15. **Medida certa para o que se quer provar:** o |viés| do conjunto num estrato não enxerga ganho dentro do estrato;
    p por contagem com 1.000 sorteios não passa no Holm de família grande; método novo só depois de teste sintético
    com controle positivo (lições da emenda 3).
'''


def main():
    agora = datetime.now(BRT)
    commit = git('rev-parse', '--short', 'HEAD')
    cont = ler('registro/CONTINUAR_AQUI.md')
    decisoes = '\n\n'.join(x for x in (secao(cont, '## 🧭 COMECE AQUI'), secao(cont, '## 🔎 DECISÕES DE 02–03/12')) if x) \
        or '(bloco de decisões não encontrado no CONTINUAR_AQUI.md)'
    prot = ler('pesquisa/PROTOCOLO_D35_EVIDENCIAS.md')
    emendas = '\n\n'.join(x for x in (secao(prot, '## Emenda 1'), secao(prot, '## Emenda 2'), secao(prot, '## Emenda 3'))
                          if x) or '(emendas não encontradas)'
    fase_a = secao(ler('pesquisa/resultados_alternativas/FASE_A.md', ''), '## Decisão') or \
        '(fase A ainda sem resultado: `pesquisa/resultados_alternativas/FASE_A.md` não existe)'
    emendas += '\n\n### Fase A (emenda 3): decisão da rodada\n\n' + fase_a
    resumo = ler('registro/RESUMO_RESULTADOS.md', '(sem RESUMO_RESULTADOS.md)')
    aud = ler('registro/AUDITORIA_PROJETO.md')
    linhas_aud = [l for l in aud.splitlines() if l.startswith('| ') and not l.startswith('| Data')][:40]
    mudados = git('log', '--since=2026-12-02', '--name-only', '--format=', '--', 'pesquisa', 'registro', 'rotinas')
    arquivos = sorted({l for l in mudados.splitlines() if l and ('resultados' in l or l.endswith('.md'))})[:200]

    txt = f'''# Retomada depois da cascata E5 (gerado sozinho em {agora:%d/%m/%Y %H:%M}, Brasília; commit {commit})

Pedido do responsável (03/12/2026, 21h17): "após terminar o E5 salvar tudo de forma detalhada e minuciosa para a
hora que começar em outra conversa não faltar nada e causar os mesmos erros que no passado". Este arquivo é só leitura
e foi gerado por `registro/registro_pos_e5.py`. **Leia a lista obrigatória primeiro**, depois as decisões, as emendas
e as fichas. Nenhuma conclusão sobre E3, E4 ou E5 foi tirada aqui: as fichas vão ao responsável pela regra do D35.

{CHECKLIST}
## Decisões em vigor (cópia do topo do CONTINUAR_AQUI.md)

{rebaixar(decisoes)}

## Regra de decisão em vigor (cópia das emendas do D35)

{rebaixar(emendas)}

## Fichas da cascata E0 → E5 (2026, SAB_SIM; nada no SAB_V1)

Para cada etapa: a ficha e os degraus. Aplicar a emenda 1 e 2 do D35 a cada variável corrigida na etapa, separando o
que é dentro da amostra (INMET) do que é independente (ANA, vazão, SMAP).

{fichas()}

## Estado de todas as tarefas da fila (marca mais recente de cada uma)

{estado_cadeias()}

## Resumo automático de todos os resultados (cópia do registro/RESUMO_RESULTADOS.md)

{rebaixar(resumo)}

## Últimas 40 linhas da auditoria (registro/AUDITORIA_PROJETO.md)

| Data e hora | Ação | Onde | Autorização do responsável | Como conferir |
|---|---|---|---|---|
''' + '\n'.join(linhas_aud) + f'''

## Arquivos de resultado e registro mudados desde 02/12 ({len(arquivos)})

''' + '\n'.join(f'- `{a}`' for a in arquivos) + '\n'
    open(SAIDA, 'w', encoding='utf-8').write(txt)
    print(f'✅ {os.path.relpath(SAIDA, RAIZ)}: {len(txt)} caracteres', flush=True)
    if SECO:
        return

    marca = f'{agora:%d/%m %H:%M}'
    sep = '|---|---|---|---|---|\n'
    if sep in aud:
        i = aud.index(sep) + len(sep)
        linha = (f'| {marca} BRT | Registro automático pós-E5 gerado (fichas E0–E5, decisões, emendas do D35, estado da fila, '
                 f'lista obrigatória). Só leitura | `registro/RETOMADA_POS_E5.md` | Pedido do responsável em 03/12 21h17 '
                 f'(encadeamento autorizado) | este commit |\n')
        open(os.path.join(AQUI, 'AUDITORIA_PROJETO.md'), 'w', encoding='utf-8').write(aud[:i] + linha + aud[i:])
    aviso = (f'> **{marca} (automático): a cascata E5 terminou. Leia primeiro `registro/RETOMADA_POS_E5.md`** '
             f'(lista obrigatória, decisões, emendas do D35 e fichas E0–E5).\n\n')
    if cont and 'RETOMADA_POS_E5.md' not in cont.split('\n## ', 1)[0]:
        k = cont.find('\n## ')
        cont = cont[:k + 1] + aviso + cont[k + 1:] if k >= 0 else aviso + cont
        open(os.path.join(AQUI, 'CONTINUAR_AQUI.md'), 'w', encoding='utf-8').write(cont)
    print('✅ AUDITORIA_PROJETO.md e CONTINUAR_AQUI.md atualizados', flush=True)


if __name__ == '__main__':
    main()
