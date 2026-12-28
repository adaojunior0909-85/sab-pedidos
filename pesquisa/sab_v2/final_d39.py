"""[26/12/2026, nº 493] A rodada final da fase 1 do D39, num arquivo que nenhum módulo da conta importa (por isso não muda conta_sha, e o teste
das camadas e os pedaços da validação cruzada continuam valendo).

Ela junta o que a fila da validação cruzada (P7) devolveu e roda o programa até o fim. Se faltar um pedaço, para antes de qualquer conta da P7.
Teste pesquisa/sab_v2/teste_final_d39.py. O pedido, a fila e o que sai da máquina (nº 489) estão no fila_final_d39.py."""
import fila_p7_d39 as F
import programa_fase1_d39 as PG
import rodada_fase1_d39 as RO


def esperadas(ondas):
    """ondas: as de fila_p7_d39.trabalhos. Os nomes das partes da P7 que a fila tem de ter devolvido."""
    return sorted({PG._nome_da_parcela(p) for onda in ondas for trab in onda for p in trab['parcelas']})


def rodar_final(rodar, extras, pasta, trazidas, nomes, antes=None):
    """rodar(extras, pasta): o PG.rodar; `antes`(pasta): traz o que veio de outros trabalhos da rodada final, depois da P7 conferida. Refaz até as normais, junta os pedaços das pastas `trazidas` (marca dos dados conferida, pelo valor
    e pela chave), confere que não falta nenhum dos `nomes` e roda o resto."""
    F.um_trabalho(rodar, extras, pasta, trazidas, [])
    linhas = RO._partes(pasta)
    if len({x['chave'] for x in linhas if x['parte'] == PG.MARCA_DOS_DADOS}) != 1:      # a chave da marca muda com a conta (chave_da_conta)
        raise ValueError('os pedaços da validação cruzada foram feitos com outro código da conta ou outras entradas; nada da P7 foi calculado')
    tem = {x['parte'] for x in linhas}
    falta = [n for n in nomes if n not in tem]
    if falta:
        raise ValueError(f'faltam {len(falta)} parte(s) da validação cruzada, por exemplo {falta[:3]}; nada da P7 foi calculado')
    if antes is not None:
        antes(pasta)
    return rodar(extras, pasta)
