"""Limites do §3 do D39 (Angström, conversão do vento, interpolação, rede guardada e regra de decisão): MÓDULO VAZIO.

[16/12/2026] Só a interface, sem nenhuma lógica. As seis funções levantam NotImplementedError.

O que as funções farão (quando o código for escrito, com "pode" próprio do responsável): aplicar o §3 do
pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md (passos 3 a 6, l.106-122) como está no
pesquisa/resultados_d39/RASCUNHO_LIMITES_S3_D39.md com as escolhas do responsável do §7 (l.221-277) e dos sub-itens
(a) a (ac) do §8 (linhas "Escolha do responsável"):
  - rede guardada: RG-1, RG-4, RG-6, RG-9, RG-11, RG-14, AR-3, OS-2, SD-1, RE-1, TS-1, EG-1 e TX-1;
  - dobras da validação cruzada: DB-3, BB-1 e GD-1;
  - Angström das convencionais: AN-1, AN-4, AN-6, AN-8, AN-10 e RA-1;
  - conferência da conversão do vento para 2 m: VC-1 e VC-4 (a conversão é a da escolha 7-1, eq. 47 da FAO-56);
  - interpolação da referência: IDW e ADW como o autor, com GE-1, CH-1, MN-1, EV-1, ZD-1, MP-1, DN-1, CD-1, ME-1,
    PQ-1 e a escolha de 16/12/2026 ~08h24 (IDW com altitude nas temperaturas máxima e mínima do ar);
  - regra de decisão: IN-2, IN-4, HF-1 e IH-1.

Interface fixada pela IF-1 em (ac) (Q16) (RASCUNHO_LIMITES_S3_D39.md, sub-item (ac); escolha do responsável de
16/12/2026 ~12h09 de Brasília, 15:09:24 UTC): módulo único, com o mesmo `cadastro` e o mesmo `regras` da IT-1 do QC
(pesquisa/sab_v2/qc_d39.py; RASCUNHO_EMENDA3_D39.md l.466-472), um `regras` com cada número do rascunho e das
escolhas, sementes inclusive, nada embutido no código. Como no precedente da IT-1 e da decodificação, o teste
pesquisa/sab_v2/teste_limites_d39.py foi escrito ANTES deste código e é o oráculo: este módulo só entra com todos os
casos do teste passando e com a revisão item por item do decisor-sab (regra 9 do CLAUDE.md; D39 l.232-233).

Formato das linhas e nomes das chaves usados pelo teste: ver o cabeçalho de pesquisa/sab_v2/teste_limites_d39.py
(leitura declarada; a IF-1 fixa as colunas, não o tipo do contêiner nem a grafia das chaves).
"""

_VAZIA = ('limites_d39.{} ainda não foi escrita: o teste sintético (IF-1) vem antes do código; '
          'escrever o código pede "pode" próprio do responsável.')


def rede_guardada(cadastro, regras):
    """Sorteio da rede guardada (D39 §2b.3, l.80, e §3, passo 6, l.121; IF-1 (a), primeira função).

    Entrada:
      cadastro -- o mesmo cadastro da IT-1 (estação, rede, latitude, longitude, altitude, UF, região, trocas de
                  metadado), a camada A da lista congelada antes do primeiro disparo (D39 l.263-265), com o que a
                  TS-1 conta (ver o cabeçalho do teste).
      regras   -- o dicionário com cada número do rascunho (fração, arredondamento, distância do sítio, redes fora
                  do sorteio, semente da rede guardada, tabela das UF...).

    Saída (IF-1 (a)): os 10 estratos (5 regiões × 2 tipos, EG-1) com n (sítios) e g (sítios guardados, AR-3) e os
    sítios guardados, cada um com as suas estações, o texto e o SHA-256 da chave (RG-4, OS-2, TX-1).
    """
    raise NotImplementedError(_VAZIA.format('rede_guardada'))


def dobras(cadastro, guardada, regras):
    """Dobras da validação cruzada por blocos de 1° (D39 l.118; DB-3, BB-1 e GD-1; IF-1 (a), segunda função).

    Entrada:
      cadastro -- o mesmo cadastro da IT-1.
      guardada -- a saída de rede_guardada() (as estações guardadas não entram na grade, D39 l.80 e l.121).
      regras   -- o mesmo dicionário.

    Saída (IF-1 (a)): o grupo de 0 a 9 de cada estação da grade (DB-3, com o bloco da BB-1) e os sítios da GD-1
    (estações a ≤ 1 km ligadas em cadeia, que saem juntas do treino ao prever uma delas).
    """
    raise NotImplementedError(_VAZIA.format('dobras'))


def angstrom(pares, guardada, regras):
    """Calibração de Angström das convencionais (D39 §3, passo 3, l.106-107; AN-1, AN-4, AN-6, AN-8, AN-10, RA-1).

    Entrada:
      pares    -- os dias em comum de cada par convencional × automática (ver o cabeçalho do teste).
      guardada -- a saída de rede_guardada() (estação guardada não é par, RG-11).
      regras   -- o mesmo dicionário.

    Saída (IF-1 (a)): (região, mês, a, b, pares, dias, aviso "Angström genérico") de cada célula região × mês e a
    tabela da AN-10 (viés e RMSE, em MJ m⁻² d⁻¹ e %, do coeficiente calibrado e do genérico, um par de fora).
    """
    raise NotImplementedError(_VAZIA.format('angstrom'))


def vento(pares, cadastro, guardada, regras):
    """Conferência da conversão da velocidade do vento para 2 m (D39 §3, passo 4, l.108-109; VC-1 e VC-4).

    Entrada:
      pares    -- os dias em comum de cada par com a velocidade do vento medida a 2 m e a outra altura.
      cadastro -- o mesmo cadastro da IT-1, com a altura do anemômetro (ver o cabeçalho do teste).
      guardada -- a saída de rede_guardada() (estação guardada não é par, RG-11).
      regras   -- o mesmo dicionário.

    Saída (IF-1 (a)): a razão medida e o fator da eq. 47 por região, com o IC 95% (VC-1), e as estações fora da
    velocidade do vento por falta de altura (VC-4).
    """
    raise NotImplementedError(_VAZIA.format('vento'))


def interpolar(valores, pontos, metodo, parametros, regras):
    """Interpolação de um dia e uma variável (D39 §3, passo 5, l.110-116; referência pelo (r) e (r1) a (r5)).

    Entrada (IF-1 (a)):
      valores    -- (estação, latitude, longitude, altitude, valor) de um dia e uma variável.
      pontos     -- os centros dos pixels de 0,1° com a altitude da RP-1 (PQ-1).
      metodo     -- o método (ver o cabeçalho do teste).
      parametros -- os parâmetros do método (ver o cabeçalho do teste).
      regras     -- o mesmo dicionário.

    Saída (IF-1 (a)): o valor de cada ponto (falta quando não há vizinha com dado, MN-1).
    """
    raise NotImplementedError(_VAZIA.format('interpolar'))


def decidir(erros, regras):
    """Regra de decisão da troca da referência (IN-2, IN-4, HF-1 e IH-1).

    Entrada (IF-1 (a)):
      erros  -- o erro de cada estação na validação de fora da VA-1 (ver o cabeçalho do teste).
      regras -- o mesmo dicionário.

    Saída (IF-1 (a)): por concorrente, a diferença no Brasil, o IC 95%, o p, o p de Holm e o veredito.
    """
    raise NotImplementedError(_VAZIA.format('decidir'))
