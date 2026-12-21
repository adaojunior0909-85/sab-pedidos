# [21/12/2026] Teste sintético do quadro de pré-requisitos da gravação do SAB_V2 (pre_gravacao_v2.py), escrito ANTES do
# código (regra 5), pelo "pode" do responsável de 21/12/2026 21:46:23 UTC, item (6): "pre_gravacao_v2: aplicar as
# correções 1 a 11 da revisão de 13/12 ao rascunho e, com nova revisão do decisor-sab sem ❌, commitar como código;
# registro e diário". Cada caso monta um repositório falso num diretório temporário; nada lê o repositório de verdade.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_pre_gravacao_v2.py  (saída 0 só se todos passarem)
#
# As correções 1 a 11 (registro/PASSAGEM_2026-12-13_AUDITORIA.md §9): (1) padrões do script de montagem; (2) fase 2
# do D38 só [^d38_fase2, ^d38_f2] e o modo "fase2" no d38.py; (3) teste sintético do D39 [^d39.*sintet] e
# def sintetico/SINTETICO nos d39_*.py; (4) resolução [^d39.*resolu]; (5) glob fila_estado*.json e o quando() do
# estado_sab.py; (6) avisar arquivos ilegíveis; (7) item informativo fora do total; (8) ler o registro inteiro e tratar
# cabeçalho com "RESOLVID" como resolvido; (9) vento suspenso só enquanto o cabeçalho "escolha 4 SUSPENSA" não tiver
# "RESOLVID"; (10) regra 9: 'juntadas num único' e 'só de texto' na mesma linha; (11) rastro_pacotes "antes de"
# 10/01/2027 (❌ com 0 dia ou menos).
# Atualizações pelas decisões depois de 13/12 (leitura declarada, ⚠): fase 2 do D38, M7reg e B8 fora da primeira
# gravação (c34a0fd): os itens da fase 2 e das tarefas m7reg_* e d38_quadro_final viram informativos; o código e os
# testes do D39 de 20 e 21/12 têm nomes <etapa>_d39.py e teste_<etapa>_d39.py e também contam; o prazo do CEMADEN
# (21/12) foi decidido em 29c1136 e vira informativo.
# [21/12/2026, nota datada] PG-11 acrescentado depois da revisão do decisor-sab (1 ❌: a checagem da contradição do
# vento, aprovada em 13/12, tinha saído sem ser declarada), ANTES da correção do código.
# Depois do código, o PG-8 passou a procurar o item por "Escolha 4" (e não por "vento", que agora casa com dois itens);
# a conferência do PG-8 não mudou.
# [21/12/2026, nota datada] Pelo "pode" do responsável de 21/12/2026 22:27:00 UTC, item (1): "pre_gravacao_v2: a marca
# "[RESOLVIDO…]" na mesma linha do título conta como resolvido; a nota que só cita um PENDENTE não conta; o teste de
# resolução vira informativo, pela Emenda da resolução de 15/12, item 2; registro e diário (com 4335b7c na Parte 1)."
# Escritos ANTES do código: o PG-4 passa a esperar o item da resolução informativo (Emenda da resolução da etapa 2 da
# R1, PROTOCOLO_D39 l.331-332 e item 4); PG-12 (marca em negrito "**[RESOLVID…]**" na linha, logo depois do título
# ou no fim; "RESOLVIDA" solto no corpo não conta); PG-13 (cabeçalho "DATA: NOTA" que só cita um PENDENTE não conta);
# PG-14 (escolha 4 SUSPENSA com a marca em negrito no fim da linha: sem suspensão e sem contradição).
# Contrato (⚠): quadro(raiz, agora) -> [(estado, título, evidência)], estado 'ok', 'não' ou 'info'.
import json
import os
import shutil
import sys
import tempfile
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

AGORA = datetime(2026, 12, 21, 22, 0)
CLAUDE_OK = ('9. Sempre que precisar ... As autorizações de vários passos podem ser juntadas num único "pode" quando '
             'forem só de texto.\n')
REG_BASE = '# Registro\n\n**13/12/2026: PENDENTE do responsável: algo antigo (RESOLVIDO em 13/12/2026)**\n'


def repo(arquivos):
    raiz = tempfile.mkdtemp(prefix='teste_pre_grav_')
    base = {'CLAUDE.md': CLAUDE_OK, 'registro/SAB_V2_DECISOES.md': REG_BASE,
            'rotinas/conferencia/fila_estado.json': '{}', 'pesquisa/sab_v2/pre_gravacao_v2.py': '# o próprio'}
    base.update(arquivos)
    for rel, txt in base.items():
        if txt is None:
            continue
        cam = os.path.join(raiz, rel)
        os.makedirs(os.path.dirname(cam), exist_ok=True)
        with open(cam, 'w', encoding='utf-8') as f:
            f.write(txt)
    return raiz


def achar(q, pedaco):
    xs = [x for x in q if pedaco in x[1]]
    assert len(xs) == 1, f'{pedaco!r}: {len(xs)} itens: {[x[1] for x in q]}'
    return xs[0]


CASOS = []


def caso(ident, pontos):
    def deco(fn):
        CASOS.append((ident, pontos, fn))
        return fn
    return deco


def roda(M, arquivos):
    raiz = repo(arquivos)
    try:
        return M.quadro(raiz, AGORA)
    finally:
        shutil.rmtree(raiz)


@caso('PG-1', '(1) montagem: "monta_x.py" não conta; "montagem_v2.py" conta')
def pg1(M):
    assert achar(roda(M, {'pesquisa/sab_v2/monta_x.py': ''}), 'montagem')[0] == 'não'
    assert achar(roda(M, {'pesquisa/sab_v2/montagem_v2.py': ''}), 'montagem')[0] == 'ok'


@caso('PG-2', '(2) fase 2 do D38: informativa (fora da primeira gravação, c34a0fd); "x_fase2.py" não casa; o modo fase2 do d38.py aparece')
def pg2(M):
    s = achar(roda(M, {'pesquisa/sab_v2/x_fase2.py': '', 'pesquisa/sab_v2/d38.py': "MODO = 'fase2'\n"}), 'fase 2')
    assert s[0] == 'info' and 'c34a0fd' in s[2] and 'x_fase2.py' not in s[2] and 'd38.py' in s[2], s


@caso('PG-3', '(3) teste sintético do D39: "sintetizar.py" não conta; "d39_sintetico.py", "def sintetico" num d39_*.py ou teste_*_d39.py contam')
def pg3(M):
    assert achar(roda(M, {'pesquisa/sab_v2/sintetizar.py': ''}), 'Teste sintético do D39')[0] == 'não'
    for arq in ({'pesquisa/sab_v2/d39_sintetico.py': ''}, {'pesquisa/sab_v2/d39_x.py': 'def sintetico():\n'},
                {'pesquisa/sab_v2/teste_qc_d39.py': ''}):
        assert achar(roda(M, arq), 'Teste sintético do D39')[0] == 'ok', arq
    assert achar(roda(M, {'pesquisa/sab_v2/qc_d39.py': ''}), 'Código do D39')[0] == 'ok'


@caso('PG-4', '(4) resolução: informativa pela Emenda da resolução de 15/12 (item 2); "resolucao_modis.py" não casa; '
              '"d39_resolucao.py" aparece na evidência  [21/12/2026, 22:27:00 UTC, item (1)]')
def pg4(M):
    r = achar(roda(M, {'pesquisa/sab_v2/resolucao_modis.py': ''}), 'resolução')
    assert r[0] == 'info' and 'Emenda da resolução' in r[2] and 'resolucao_modis.py' not in r[2], r
    r = achar(roda(M, {'pesquisa/sab_v2/d39_resolucao.py': ''}), 'resolução')
    assert r[0] == 'info' and 'd39_resolucao.py' in r[2], r
    ok, nao = M.totais(roda(M, {}))
    assert ok + nao == sum(1 for x in roda(M, {}) if x[0] != 'info'), (ok, nao)


@caso('PG-5', '(5) fila: lê fila_estado.json; a entrada mais recente vale (com ano); liberada à mão (pendente sem horário) é a mais nova')
def pg5(M):
    a = {'t1': {'situacao': 'falhou', 'fim': '20/12 10:00'}, 't2': {'situacao': 'rodando', 'inicio': '01/12 10:00'}}
    b = {'t1': {'situacao': 'ok', 'fim': '21/12 09:00'}, 't2': {'situacao': 'pendente', 'tentativas': 0}}
    q = roda(M, {'rotinas/conferencia/fila_estado.json': json.dumps(a),
                 'rotinas/conferencia/fila_estado_x.json': json.dumps(b)})
    assert achar(q, 'nada falhou')[0] == 'ok' and achar(q, 'nada rodando')[0] == 'ok', q
    assert 't2' in achar(q, 'pendentes')[2], q


@caso('PG-6', '(6) arquivo ilegível vira ❌ com o nome; (7) item informativo fora do total')
def pg6(M):
    q = roda(M, {'rotinas/conferencia/fila_estado_ruim.json': '{não é json'})
    r = achar(q, 'ilegíveis')
    assert r[0] == 'não' and 'fila_estado_ruim.json' in r[2], r
    assert any(x[0] == 'info' for x in q)
    ok, nao = M.totais(q)
    assert ok + nao == sum(1 for x in q if x[0] != 'info'), (ok, nao)


@caso('PG-7', '(8) registro inteiro: PENDENTE aberto depois da linha 80 aparece; com "RESOLVID" no cabeçalho, não')
def pg7(M):
    reg = REG_BASE + '\n' * 100 + '**14/12/2026: PENDENTE do responsável: novo aberto**\n'
    assert achar(roda(M, {'registro/SAB_V2_DECISOES.md': reg}), 'PENDENTE')[0] == 'não'
    assert achar(roda(M, {'registro/SAB_V2_DECISOES.md': REG_BASE}), 'PENDENTE')[0] == 'ok'


@caso('PG-8', '(9) vento: suspenso só enquanto o cabeçalho "escolha 4 SUSPENSA" não tem "RESOLVID"')
def pg8(M):
    s = REG_BASE + '**13/12/2026: PENDENTE do responsável: vento; escolha 4 SUSPENSA até a resposta**\n'
    assert achar(roda(M, {'registro/SAB_V2_DECISOES.md': s}), 'Escolha 4')[0] == 'não'
    r = REG_BASE + '**13/12/2026: PENDENTE do responsável: vento; escolha 4 SUSPENSA (RESOLVIDO em 15/12/2026)**\n'
    assert achar(roda(M, {'registro/SAB_V2_DECISOES.md': r}), 'Escolha 4')[0] == 'ok'


@caso('PG-9', '(10) regra 9: só com "juntadas num único" e "só de texto" na mesma linha')
def pg9(M):
    assert achar(roda(M, {}), 'Regra 9')[0] == 'ok'
    assert achar(roda(M, {'CLAUDE.md': '9. Um pode por ação; juntar é texto único.\n'}), 'Regra 9')[0] == 'não'


@caso('PG-10', '(11) rastro_pacotes "antes de" 10/01/2027: com 0 dia ou menos, ❌; CEMADEN e M7reg informativos')
def pg10(M):
    import pre_gravacao_v2 as P
    raiz = repo({})
    try:
        assert achar(P.quadro(raiz, datetime(2027, 1, 10, 9, 0)), 'rastro_pacotes')[0] == 'não'
        assert achar(P.quadro(raiz, datetime(2027, 1, 9, 9, 0)), 'rastro_pacotes')[0] == 'ok'
        q = P.quadro(raiz, AGORA)
        assert achar(q, 'CEMADEN')[0] == 'info' and achar(q, 'm7reg_asset')[0] == 'info', q
    finally:
        shutil.rmtree(raiz)


@caso('PG-11', 'contradição do vento (item do rascunho aprovado em 13/12): linha que marca a velocidade do vento a 2 m como '
               'RESOLVIDA com a escolha 4 suspensa dá ❌; sem a suspensão, ✅')
def pg11(M):
    susp = '**13/12/2026: PENDENTE do responsável: vento; escolha 4 SUSPENSA até a resposta**\n'
    contra = 'Nota: a velocidade do vento a 2 m ficou RESOLVIDA pela escolha 4.\n'
    q = roda(M, {'registro/SAB_V2_DECISOES.md': REG_BASE + susp + contra})
    r = achar(q, 'contradição')
    assert r[0] == 'não' and 'linha' in r[2], r
    assert achar(roda(M, {'registro/SAB_V2_DECISOES.md': REG_BASE + contra}), 'contradição')[0] == 'ok'


@caso('PG-12', 'PENDENTE com a marca em negrito "**[RESOLVID…]**" na mesma linha (logo depois do título ou no fim) conta '
               'como resolvido; "RESOLVIDA" solto no corpo, sem a marca, não  [21/12/2026, 22:27:00 UTC, item (1)]')
def pg12(M):
    depois = ('**13/12/2026: PENDENTE do responsável: opções A e B (só texto).** **[RESOLVIDO em 13/12/2026 por a decisão '
              'de 13/12; marca acrescentada em 13/12, sem apagar texto.]** Autorização: "Pode registrar como PENDENTE".\n')
    fim = ('**13/12/2026: PENDENTE do responsável: outra coisa (só texto).** Autorização: "Pode". Até a resposta valem os '
           'textos anteriores. **[RESOLVIDA em 13/12/2026 pela opção (a); ver a entrada de topo.]**\n')
    for linha in (depois, fim):
        assert achar(roda(M, {'registro/SAB_V2_DECISOES.md': REG_BASE + linha}), 'PENDENTE')[0] == 'ok', linha
    solto = ('**12/12/2026 03h33: SAB_V2, o que adiantar (proposta; PENDENTE de resposta).** Nota: esta entrada fica '
             'RESOLVIDA, respondida pela escolha 6A.\n')
    r = achar(roda(M, {'registro/SAB_V2_DECISOES.md': REG_BASE + solto}), 'PENDENTE')
    assert r[0] == 'não' and '03h33' in r[2], r


@caso('PG-13', 'cabeçalho de NOTA ("DATA: NOTA, sem decisão") que só cita um PENDENTE não conta como PENDENTE aberto  '
               '[21/12/2026, 22:27:00 UTC, item (1)]')
def pg13(M):
    nota = ('**15/12/2026: NOTA, sem decisão (item 17): na entrada de 13/12, o conflito do Sul que ela dá como PENDENTE foi '
            'resolvido no mesmo dia** Palavras do responsável: "Pode".\n')
    assert achar(roda(M, {'registro/SAB_V2_DECISOES.md': REG_BASE + nota}), 'PENDENTE')[0] == 'ok'
    nao_nota = '**15/12/2026: PENDENTE do responsável: NOTA de rodapé a decidir**\n'
    assert achar(roda(M, {'registro/SAB_V2_DECISOES.md': REG_BASE + nao_nota}), 'PENDENTE')[0] == 'não'


@caso('PG-14', 'escolha 4 SUSPENSA com a marca em negrito "**[RESOLVIDA…]**" no fim da linha: sem suspensão aberta e sem '
               'contradição do vento  [21/12/2026, 22:27:00 UTC, item (1)]')
def pg14(M):
    susp = ('**13/12/2026: PENDENTE do responsável: vento; escolha 4 SUSPENSA até a resposta (só texto).** Autorização: '
            '"Pode". **[RESOLVIDA em 13/12/2026 pela opção (a) do vento; ver a entrada de topo.]**\n')
    contra = 'Nota: a velocidade do vento a 2 m ficou RESOLVIDA pela escolha 4.\n'
    q = roda(M, {'registro/SAB_V2_DECISOES.md': REG_BASE + susp + contra})
    assert achar(q, 'Escolha 4')[0] == 'ok' and achar(q, 'contradição')[0] == 'ok', q
    assert achar(q, 'PENDENTE')[0] == 'ok', q


def main():
    try:
        import pre_gravacao_v2 as M              # noqa: E402
    except (Exception, SystemExit) as ex:
        print(f'FALHOU  import pre_gravacao_v2: {type(ex).__name__}: {ex}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético do pre_gravacao_v2: {len(CASOS)} casos\n')
    falhas = []
    for ident, pontos, fn in CASOS:
        try:
            fn(M)
            print(f'PASSOU  [{ident}] {pontos}')
        except Exception as ex:                  # noqa: BLE001
            falhas.append(ident)
            print(f'FALHOU  [{ident}] {pontos}\n        {type(ex).__name__}: {str(ex)[:300]}')
    print(f'\nCasos: {len(CASOS)}; passaram: {len(CASOS) - len(falhas)}; falharam: {len(falhas)}')
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
