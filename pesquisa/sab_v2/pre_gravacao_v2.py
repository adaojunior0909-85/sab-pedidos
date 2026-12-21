#!/usr/bin/env python3
"""Quadro de pré-requisitos para gravar o histórico 1961–2025 do SAB_V2 (só leitura).

[21/12/2026] Do rascunho de 13/12 (registro/rascunhos/pre_gravacao_v2.py.txt, que o decisor-sab barrou), com as
correções 1 a 11 da revisão de 13/12 (registro/PASSAGEM_2026-12-13_AUDITORIA.md §9), pelo "pode" do responsável de
21/12/2026 21:46:23 UTC, item (6): "pre_gravacao_v2: aplicar as correções 1 a 11 da revisão de 13/12 ao rascunho e,
com nova revisão do decisor-sab sem ❌, commitar como código; registro e diário". Escrito depois do teste
pesquisa/sab_v2/teste_pre_gravacao_v2.py (10 casos, rodado antes contra as funções vazias).

SÓ LEITURA. Não usa o Earth Engine, não baixa nada, não roda a fila e não grava nada. Lê arquivos do repositório
(rotinas/conferencia/fila_estado*.json, registro/SAB_V2_DECISOES.md, CLAUDE.md, pesquisa/sab_v2/) e imprime ✅, ❌
ou ℹ (informativo, fora do total) por item, com a evidência.

Mantido do rascunho, além das correções: a checagem da contradição do vento (RESOLVIDA × escolha 4 suspensa), aprovada
na revisão de 13/12, agora sobre a suspensão da correção 9 ([21/12/2026, depois da 1ª revisão]).
Correções aplicadas: (1) padrões do script de montagem; (2) fase 2 do D38 só ^d38_fase2 e ^d38_f2, mais o modo "fase2"
no d38.py; (3) teste sintético do D39 ^d39.*sintet, mais def sintetico/SINTETICO nos d39_*.py; (4) resolução
^d39.*resolu; (5) glob fila_estado*.json e o quando() do .claude/hooks/estado_sab.py; (6) arquivo ilegível vira ❌ com o
nome; (7) item informativo fora do total; (8) o registro inteiro, e cabeçalho com "RESOLVID" é resolvido; (9) vento
suspenso só enquanto o cabeçalho "escolha 4 SUSPENSA" não tiver "RESOLVID"; (10) regra 9 com 'juntadas num único' e
'só de texto' na mesma linha; (11) rastro_pacotes "antes de" 10/01/2027 (❌ com 0 dia ou menos).

Leituras declaradas (⚠, atualizações pelas decisões depois de 13/12; nenhuma muda número, margem ou classe):
  ⚠ a fase 2 do D38, o M7reg e o B8 saíram da primeira gravação (21/12, c34a0fd): o item da fase 2 e as tarefas
    m7reg_asset, m7reg_relatorio e d38_quadro_final ficam informativos.
  ⚠ o código e os testes do D39 escritos em 20 e 21/12 têm nomes <etapa>_d39.py e teste_<etapa>_d39.py e também contam
    nos itens do código e do teste sintético do D39.
  ⚠ o prazo do CEMADEN (21/12) foi decidido em 29c1136 (o CEMADEN do pedido entra pela rodada nova) e fica informativo;
    a trava de 31/12 vale só para o SAB_V1 e fica informativa.
[21/12/2026, nota datada] Pelo "pode" do responsável de 21/12/2026 22:27:00 UTC, item (1): "pre_gravacao_v2: a marca
"[RESOLVIDO…]" na mesma linha do título conta como resolvido; a nota que só cita um PENDENTE não conta; o teste de
resolução vira informativo, pela Emenda da resolução de 15/12, item 2; registro e diário (com 4335b7c na Parte 1)."
Escrito depois dos casos PG-4 (reescrito), PG-12, PG-13 e PG-14 do teste. O que muda:
  - a linha do registro com a marca em negrito "**[RESOLVID" (logo depois do título ou no fim, como as marcas de 13/12)
    conta como resolvida, para o PENDENTE e para a escolha 4 SUSPENSA; "RESOLVIDA" solto no corpo, sem a marca, não;
  - cabeçalho "DATA: NOTA" (ou "DATA HHhMM: NOTA") não conta como PENDENTE, mesmo citando um;
  - o teste de resolução 0,1° × 0,05° fica informativo: na etapa 2 da R1 todas as bandas saem a 0,1° e o teste da emenda 1
    fica para a etapa posterior (Emenda da resolução da etapa 2 da R1, 15/12/2026, itens 2 e 4; PROTOCOLO_D39 l.331-332).
  ⚠ a marca é procurada na linha inteira: uma entrada que copiasse em negrito a marca de outra também contaria como
    resolvida (não há hoje no registro; o decisor-sab confere o sentido).
Limites (o script não confere): o Drive, a cota do Earth Engine, os números de Durre et al. (2010) e o SENTIDO de uma
decisão (isso é do decisor-sab). O código é procurado POR NOME de arquivo em pesquisa/sab_v2/ (e, nos itens (2) e
(3), pelo conteúdo do d38.py e dos d39_*.py); arquivo com outro nome não é visto.

Uso (na raiz do repositório):  python3 pesquisa/sab_v2/pre_gravacao_v2.py
"""
import glob
import importlib.util
import json
import os
import re
import sys
from datetime import date, datetime

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_REAL = os.path.abspath(os.path.join(AQUI, '..', '..'))
OK, NAO, INFO = 'ok', 'não', 'info'
SIMBOLO = {OK: '✅', NAO: '❌', INFO: 'ℹ'}
C34 = 'fora da primeira gravação do SAB_V2 (decisão de 21/12/2026, c34a0fd)'
RESOLU = ('etapa posterior: na etapa 2 da R1 todas as bandas saem a 0,1° (Emenda da resolução da etapa 2 da R1, '
          '15/12/2026, itens 2 e 4)')
MARCA = '**[RESOLVID'                                                    # [21/12/2026, 22:27:00 UTC, item (1)]
NOTA = re.compile(r'^\*\*[0-9/]{10}(?: [0-9]{1,2}h[0-9]{2})?: NOTA\b')


def _quando_estado_sab():
    """quando() do .claude/hooks/estado_sab.py (correção 5)."""
    cam = os.path.join(RAIZ_REAL, '.claude', 'hooks', 'estado_sab.py')
    spec = importlib.util.spec_from_file_location('estado_sab_pre_gravacao', cam)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.quando


def quadro(raiz, agora=None):
    """[(estado, título, evidência)], estado 'ok', 'não' ou 'info'."""
    agora = agora or datetime.now()
    hoje = agora.date() if isinstance(agora, datetime) else agora
    quando = _quando_estado_sab()
    itens, ilegiveis = [], []

    def item(estado, titulo, evidencia=''):
        itens.append((estado, titulo, evidencia))

    def ler(rel):
        try:
            with open(os.path.join(raiz, rel), encoding='utf-8') as f:
                return f.read()
        except (OSError, UnicodeDecodeError):
            ilegiveis.append(rel)
            return None

    def arquivos(pasta='pesquisa/sab_v2'):
        return [p for p in sorted(glob.glob(os.path.join(raiz, pasta, '*.py')))
                if os.path.basename(p).lower() != 'pre_gravacao_v2.py']

    def achar(padroes):
        return [os.path.basename(p) for p in arquivos()
                if any(re.search(pad, os.path.basename(p).lower()) for pad in padroes)]

    def contem(padrao_nome, textos):
        out = []
        for p in arquivos():
            if not re.search(padrao_nome, os.path.basename(p).lower()):
                continue
            t = ler(os.path.relpath(p, raiz))
            if t is not None and any(x in t for x in textos):
                out.append(os.path.basename(p))
        return out

    # 1. código e testes (por nome; nos itens 2 e 3 também pelo conteúdo)
    a = achar([r'^montar?_?sab_v2', r'^montagem', r'sab_v2_hist', r'^construir_sab_v2'])          # correção 1
    item(OK if a else NAO, 'Script de montagem do SAB_V2', ', '.join(a) or 'nenhum arquivo com esse nome')
    a = achar([r'^d39_(grade|qc|fase1|homog|interp|sab_e)', r'^(?!teste_)[a-z0-9]+_d39\.py$'])     # ⚠ nomes de 20-21/12
    item(OK if a else NAO, 'Código do D39 fase 1 (grade própria)', ', '.join(a) or 'nenhum arquivo com esse nome')
    a = achar([r'^d38_fase2', r'^d38_f2']) + contem(r'^d38\.py$', ["'fase2'", '"fase2"'])          # correção 2
    item(INFO, 'Código da fase 2 do D38', f'{C34}; achados: {", ".join(a) or "nenhum"}')
    a = sorted(set(achar([r'^d39.*sintet', r'^teste_.*_d39\.py$']) +                             # correção 3 e ⚠
                   contem(r'^d39_.*\.py$', ['def sintetico', 'SINTETICO'])))
    item(OK if a else NAO, 'Teste sintético do D39', ', '.join(a) or 'nenhum arquivo com esse nome ou conteúdo')
    a = achar([r'^d39.*resolu'])                                                  # correção 4; informativo em 21/12
    item(INFO, 'Teste de resolução 0,1° × 0,05° (emenda 1 do D39)', f'{RESOLU}; achados: {", ".join(a) or "nenhum"}')

    # 2. fila (correção 5: fila_estado*.json e quando() do estado_sab.py)
    estado = {}
    for f in sorted(glob.glob(os.path.join(raiz, 'rotinas', 'conferencia', 'fila_estado*.json'))):
        rel = os.path.relpath(f, raiz)
        t = ler(rel)
        if t is None:
            continue
        try:
            d = json.loads(t)
        except ValueError:
            ilegiveis.append(rel)
            continue
        if isinstance(d, dict):
            for k, v in d.items():
                if isinstance(v, dict) and (k not in estado or quando(v, agora) >= quando(estado[k], agora)):
                    estado[k] = v
    sit = {}
    for k, v in estado.items():
        sit.setdefault(v.get('situacao', '?'), []).append(k)
    rod, fal, pend = sorted(sit.get('rodando', [])), sorted(sit.get('falhou', [])), sorted(sit.get('pendente', []))
    item(NAO if rod else OK, 'Fila: nada rodando', ', '.join(rod) or f'{len(estado)} tarefas lidas')
    item(NAO if fal else OK, 'Fila: nada falhou', ', '.join(fal) or 'nenhuma com situação "falhou"')
    item(INFO, 'Fila: pendentes sem disparo', ', '.join(pend) or 'nenhuma')
    for tid in ('d39_cota_ee', 'd39_teste_bandas'):
        v = estado.get(tid)
        item(OK if v and v.get('situacao') == 'ok' else NAO, f'Tarefa {tid} ok',
             f"{v.get('situacao')} ({v.get('fim', '?')})" if v else 'sem entrada nos fila_estado')
    for tid in ('m7reg_asset', 'm7reg_relatorio', 'd38_quadro_final'):
        v = estado.get(tid)
        item(INFO, f'Tarefa {tid}', f"{C34}; {v.get('situacao') if v else 'sem entrada nos fila_estado'}")

    # 3. registro inteiro (correção 8) e vento (correção 9)
    reg = ler('registro/SAB_V2_DECISOES.md')
    if reg is not None:
        abertas, suspensa = [], False
        for l in reg.split('\n'):
            if not l.startswith('**'):
                continue
            fim = l.find('**', 2)
            cab = l[:fim + 2] if fim > 0 else l
            resolvida = 'RESOLVID' in cab or MARCA in l                    # [21/12/2026] marca em negrito na linha
            if ('PENDENTE' in cab and not resolvida and 'resolve o PENDENTE' not in l[:400]
                    and not NOTA.match(cab)):                               # [21/12/2026] NOTA que só cita não conta
                abertas.append(cab[:150])
            if 'escolha 4 SUSPENSA' in cab and not resolvida:
                suspensa = True
        item(NAO if abertas else OK, 'Registro: sem PENDENTE do responsável aberto',
             f'{len(abertas)} aberta(s): ' + ' | '.join(abertas) if abertas else 'nenhuma')
        item(NAO if suspensa else OK, 'Escolha 4 (vento) sem suspensão em aberto',
             'escolha 4 SUSPENSA sem "RESOLVID" no cabeçalho nem a marca "**[RESOLVID" na linha' if suspensa else 'sem suspensão aberta')
        # [21/12/2026, 1ª revisão] contradição do vento, como no rascunho (aprovada em 13/12), sobre a suspensão acima
        contra = [i + 1 for i, l in enumerate(reg.split('\n'))
                  if 'velocidade do vento a 2 m' in l and 'RESOLVIDA' in l and 'ITEM 4 SUSPENSO' not in l
                  and not l.startswith('**13/12/2026: DECISÃO DO RESPONSÁVEL: seis escolhas')]
        item(NAO if (suspensa and contra) else OK, 'Sem contradição RESOLVIDA × suspensa (vento)',
             'linha(s) ' + ', '.join(map(str, contra)) + ' marcam o vento como RESOLVIDA com a escolha 4 suspensa'
             if (suspensa and contra) else 'sem contradição')

    # 4. CLAUDE.md: exceção na regra 9 (correção 10)
    cl = ler('CLAUDE.md')
    if cl is not None:
        tem = any(l.startswith('9.') and 'juntadas num único' in l and 'só de texto' in l for l in cl.split('\n'))
        item(OK if tem else NAO, 'Regra 9 do CLAUDE.md traz a exceção de juntar "pode" de texto (decisão de 13/12)',
             'exceção presente' if tem else 'sem "juntadas num único" e "só de texto" na linha da regra 9')

    # 5. prazos (correção 11)
    d = (date(2027, 1, 10) - hoje).days
    item(OK if d > 0 else NAO, 'Prazo: rodar rastro_pacotes antes de 10/01/2027 (pede "pode")',
         f'faltam {d} dia(s)' if d > 0 else 'o prazo passou ou é hoje')
    d = (date(2027, 1, 11) - hoje).days
    item(OK if d >= 0 else NAO, 'Prazo 11/01/2027: conferência semanal falha se a defasagem do ERA5 passar de 10 dias',
         f'faltam {d} dia(s)' if d >= 0 else f'passou há {-d} dia(s)')
    item(INFO, 'Prazo 21/12/2026: resposta do CEMADEN', 'decidido em 29c1136: o CEMADEN do pedido entra pela rodada nova')
    item(INFO, 'Prazo 31/12/2026: trava do SAB_V1', 'vale só para o SAB_V1')

    # 6. arquivos ilegíveis (correção 6)
    item(NAO if ilegiveis else OK, 'Arquivos lidos sem erro (ilegíveis listados)',
         ', '.join(sorted(set(ilegiveis))) or 'todos legíveis')
    return itens


def totais(itens):
    """(nº de ✅, nº de ❌), sem os informativos (correção 7)."""
    return sum(1 for e, _, _ in itens if e == OK), sum(1 for e, _, _ in itens if e == NAO)


def main():
    agora = datetime.now()
    itens = quadro(RAIZ_REAL, agora)
    print(f'Pré-requisitos da gravação do histórico do SAB_V2 ({agora:%d/%m/%Y}); só leitura')
    for e, t, ev in itens:
        print(f'{SIMBOLO[e]} {t}' + (f': {ev}' if ev else ''))
    ok, nao = totais(itens)
    print(f'\n{ok} ✅ e {nao} ❌ (os ℹ ficam fora do total). O script não confere o Drive, a cota do EE, Durre et al. '
          'nem o sentido das decisões.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
