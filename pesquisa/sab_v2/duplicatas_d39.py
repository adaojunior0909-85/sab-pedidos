"""Etapa das duplicatas das estações da grade própria do SAB (D39 §2b.2 item 2, emenda 3): MÓDULO VAZIO.

[17/12/2026] Só a interface, sem nenhuma lógica. A função levanta NotImplementedError.

Origem: MF-1 em (Q20) do pesquisa/resultados_d39/RASCUNHO_EMENDA3_D39.md (l.581; escolha do responsável na l.585) de
17/12/2026 01:43:12 UTC (16/12 ~22h43 de Brasília; "As 11 recomendadas": MF-1, DE-1, CE-1, FI-1, VM-1, SR-1, PM-1,
OD-2, CN-1, TD-1 e RT-1), depois da LD-1 em (Q19) (l.568 e l.573: as duplicatas, dentro da mesma fonte e entre fontes,
em todas as variáveis, ficam numa etapa própria do §2b.2, antes de qc(), "com função e teste sintético próprios").
Escrito pelo "pode" do responsável de 17/12/2026 06:09:09 UTC (toque em "Escrever o teste"): o teste
pesquisa/sab_v2/teste_duplicatas_d39.py e este módulo só com a função duplicatas vazia; o mesmo "pode" NÃO roda o
teste, não escreve o código, não grava no protocolo, não dispara a fila nem vai ao Earth Engine.

O que a função fará (quando o código for escrito, com "pode" próprio do responsável e a revisão item por item do
decisor-sab, regra 9 do CLAUDE.md): achar os pares de estações a ≤ 1 km (haversine, raio de 6.371,0 km), por
variável (DA2-1, l.316), dentro da mesma fonte (DF-1, l.367) e entre fontes; decidir cada par pelo §1 (l.94-110:
365 dias em comum, 99% de idênticos, r ≥ 0,99 só na precipitação pela 2B, l.302), com as tolerâncias da ESP l.37
(l.303) e da TR-1 (l.453, radiação solar), o dia horário só com ≥ 22 horas (MH-1, l.460) e a velocidade do vento
medida (DA6-1, l.342); escolher a série que fica pela fonte original (§2, l.112-117; escolha 3, l.45; DA5-1, l.336)
ou, dentro da mesma fonte, pela DF-1 com o desempate da OC-1 (l.503); e devolver as tabelas da (c) da (Q20).
Como no precedente da IT-1 (l.467) e da IF-1, o teste foi escrito ANTES deste código e é o oráculo: este módulo só
entra com todos os casos do teste passando (TD-1, l.634).
"""


def duplicatas(diario, cadastro, fichas, vento_medido, regras):
    """Etapa das duplicatas da emenda 3 do D39 ((Q20), RASCUNHO_EMENDA3_D39.md l.577-650).

    Entrada ((Q20) (b) e "Comum às opções", l.578):
      diario       -- DE-1 (l.589): a tabela longa do `diario` da IT-1 (estação, rede, data, variável, valor, status
                      da ANA, horas com dado), com o valor diário na DATA NOMINAL do arquivo da fonte, ANTES da janela
                      do dia (escolha 1, l.22) e SEM o deslocamento do (P10) (DS-1, l.444). Nas séries horárias, o dia
                      só tem dado com ≥ 22 horas (MH-1, l.460; item 6 do §1, l.102-104; DA3-1, l.322; 4A, l.306).
      cadastro     -- CE-1 (l.594): o `cadastro` da IT-1 (estação, rede, latitude, longitude, altitude, UF, região,
                      trocas de metadado) com três colunas a mais, que qc() não lê: operadora (como no arquivo da
                      fonte; vazia se a fonte não a traz), código OMM e código ICAO (vazios se a fonte não os traz).
                      "Operadora INMET" é a que traz "INMET" no texto, como no controle de 11/12 (03_pares.py l.87).
      fichas       -- FI-1 (l.599): (rede, variável, unidade do valor diário no arquivo, passo de resolução do valor
                      diário na unidade do arquivo, vazio se a ficha não o dá), da ficha da fonte (§2b.4, D39 l.84).
                      O passo só se usa na radiação solar (TR-1, l.453: valores em MJ m⁻² d⁻¹; tolerância = metade do
                      maior dos dois passos; sem passo, o menor intervalo positivo entre valores distintos da
                      estação). Nas outras variáveis, a tolerância é o número do `regras` (ESP l.37; l.303).
      vento_medido -- VM-1 (l.604): (estação, rede, data, velocidade do vento medida em m/s como no arquivo, antes
                      da eq. 47, altura do anemômetro em m pelo metadado, vazia se não houver), no mesmo dia do
                      diário da etapa. "Idêntico" compara a velocidade medida (DA6-1, l.342); a altura só entra no
                      pareamento, como informação; a série que sai é a "velocidade do vento a 2 m" da estação.
      regras       -- o mesmo dicionário da IT-1 (l.467), com as chaves das duplicatas: 1 km, raio de 6.371,0 km,
                      365 dias, 99%, 0,05 mm, r ≥ 0,99 só na precipitação (2B), as tolerâncias provisórias da ESP
                      l.37 (l.303), 22 horas (MH-1) e os 3 pares da escolha 3, com o INMET como original (l.45);
                      nada embutido no código. "Idêntico" é |diferença| ≤ tolerância + 10⁻⁶ (03_pares.py l.72).

    Saída ((Q20) (c)): três tabelas.
      séries retiradas -- SR-1 (l.611): as colunas da tabela de marcas da IT-1 mais `rede`: estação, rede, variável,
                      data inicial e data final (a primeira e a última data da série retirada no diário da etapa: sai
                      a série inteira daquela variável, DF-1 e DA2-1), teste "duplicatas", ação "reprovado", código
                      "duplicata" (D39 l.92), marcado por "<rede>:<código>" da série que fica.
      pareamento   -- PM-1 (l.617): 23 colunas. As 16 do PAREAMENTOS.csv de 11/12, com os mesmos nomes: fonte_a,
                      codigo_a, fonte_b, codigo_b, operadora_b, dist_km, dias_comuns, r, frac_identicos,
                      r_info_A(t+1)xB(t), r_info_A(t)xB(t+1), decisao, fonte_original, observacao,
                      reprovada_por_este_par, regra_original; e mais sete: variavel (um par por variável, DA2-1),
                      tolerancia, mesma_fonte (DF-1), a fração de idênticos em +1 e em −1 dia (só informação, DA3-1;
                      ⚠ a PM-1 não dá o nome destas duas colunas), altura_a e altura_b (só na velocidade do vento,
                      VM-1). decisao: INCONCLUSIVO, DUPLICATA_IDENTICOS, DUPLICATA_R, NAO_DUPLICATA, e
                      VERIFICAR_COORDENADA no par ligado só pelo código OMM ou ICAO a mais de 1 km (3A, l.305). Todo
                      par não duplicado a ≤ 1 km leva na observacao "co-localizado, instrumentos diferentes". O r é
                      calculado em todas as variáveis, mas só decide na precipitação (2B).
      contagens    -- CN-1 (l.628): por rede e variável, os quatro números da ESP l.38 (duplicatas, inconclusivas,
                      co-localizadas e novas; nova é a estação sem nenhuma outra a ≤ 1 km naquela variável), as
                      faixas informativas da 1A (outra estação da ANA ou do INMET a ≤ 5 km e a ≤ 10 km, ESP l.33) e o
                      número de pares "A_DECIDIR".

    Par duplicado sem regra de fonte original (OD-2, l.623): o par sai no pareamento com fonte_original
    "A_DECIDIR" e nenhuma das duas séries sai. A FUNÇÃO NÃO PARA: devolve as tabelas; é QUEM A CHAMA que para a rodada
    antes de qc() enquanto houver par "A_DECIDIR", e os pares vão ao responsável.

    A função não muda a entrada: devolve as tabelas, e quem a chama tira as séries do diário pela chave (estação,
    rede, variável) antes da etapa seguinte ((Q20), "Comum às opções").

    ⚠ Tipo do retorno: a (Q20) fixa as três tabelas e as colunas, não o contêiner. Leitura declarada no cabeçalho do
    teste: um dicionário {'séries_retiradas': ..., 'pareamento': ..., 'contagens': ...}, cada tabela uma lista de
    dicionários (ou objeto com .to_dict('records')); o teste aceita também a tupla (séries retiradas, pareamento,
    contagens), nessa ordem. Nomes das chaves das entradas e das colunas não nomeadas pela (Q20): ver o cabeçalho de
    pesquisa/sab_v2/teste_duplicatas_d39.py.
    """
    raise NotImplementedError(
        'duplicatas_d39.duplicatas ainda não foi escrita: o teste sintético (TD-1) vem antes do código; '
        'escrever o código pede "pode" próprio do responsável.')
