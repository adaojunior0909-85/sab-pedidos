"""Controle de qualidade das estações da grade própria do SAB (D39, emenda 3): MÓDULO VAZIO.

[16/12/2026] Só a interface, sem nenhuma lógica. A função levanta NotImplementedError.

O que a função fará (quando o código for escrito, com "pode" próprio do responsável):
aplicar às séries diárias das estações o controle de qualidade da emenda 3 do D39, como está no
pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md com as escolhas do responsável (§1 a §9, a tabela
"Recomendação auditada" e os pontos (P1) a (P12), (P19), (Q1) a (Q6), (Q17) e (Q18)), na ordem fixa da
OT-1 em (P3) (l.391-396): faixas físicas (§4); consistência interna (§5: IG-1, teste iterativo da M-3 e
da 4a-2 com a V-1, amplitude defasada da 4b-1 e da AD-1, radiação solar > Ra, M-igual); status da ANA,
linha reta (LR-A) e acumulados (§6); QC com vizinhas (§7: precipitação diária pelo 4c-1, variáveis do ar
diárias, unidades trocadas, precipitação mensal, zeros falsos, e a verificação dos valores marcados pela
VV-1); homogeneidade (§8, Q18). O valor já reprovado não entra nos testes seguintes.

Interface fixada pela IT-1 em (P19) (RASCUNHO_EMENDA3_D39.md l.466-472; escolha do responsável de
16/12/2026 ~00h48 de Brasília, l.472). Como no precedente da decodificação, o teste
pesquisa/sab_v2/teste_qc_d39.py foi escrito ANTES deste código e é o oráculo: este módulo só entra com
todos os casos do teste passando e com a revisão item por item do decisor-sab (regra 9 do CLAUDE.md).
"""


def qc(diario, cadastro, regras):
    """Controle de qualidade da emenda 3 do D39 (IT-1, RASCUNHO_EMENDA3_D39.md l.467).

    Entrada (IT-1, item (a)):
      diario   -- a tabela longa (estação, rede, data, variável, valor, status da ANA, horas com dado),
                  já na janela do dia da variável.
      cadastro -- (estação, rede, latitude, longitude, altitude, UF, região, trocas de metadado com data).
      regras   -- um dicionário com cada número do RASCUNHO_EMENDA3_D39.md e das escolhas do responsável;
                  nada embutido no código.

    Saída (IT-1, item (a)):
      a tabela de marcas (estação, variável, data inicial, data final, teste, ação "reprovado",
      "verificação", "sem dado" ou "aviso", código do REPROVADOS.csv da D39 l.91-92, marcado por),
      na ordem do (P3).

    Formato das linhas e nomes das colunas usados pelo teste: ver o cabeçalho de
    pesquisa/sab_v2/teste_qc_d39.py (leitura declarada; a IT-1 não fixa o tipo do contêiner).
    """
    raise NotImplementedError(
        'qc_d39.qc ainda não foi escrita: o teste sintético (IT-1) vem antes do código; '
        'escrever o código pede "pode" próprio do responsável.')
