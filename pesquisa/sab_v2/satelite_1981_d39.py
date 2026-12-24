"""O satélite (CHIRPS) depois da decisão da precipitação: o teste da quebra de 1981 (IN-8, SH-1) com os erros da validação
cruzada de fora, D39.

[23/12/2026] Item (3) da fila de código do responsável (23/12/2026, 16h18 de Brasília): "Satélite como concorrente no programa e
o teste da quebra de 1981." O satélite já é um concorrente do krigagem_d39 (nome 'satélite', o CHIRPS somado às covariáveis) e a
MS-1 já está no limites_d39._nucleo; aqui ficam as entradas da SH-1 (satelite_hom_d39.decide) e a escolha do método sem satélite.
Escrito depois do teste pesquisa/sab_v2/teste_satelite_1981_d39.py (rodado antes contra o módulo vazio).

Regras (PROTOCOLO_D39_GRADE_PROPRIA.md; nenhuma nova):
  - MS-1: o satélite entra só com o veredito 'troca' na linha dele (contra o adversário);
  - 4-A (IN-4): o método sem satélite é o concorrente sem satélite que entraria na grade, ou a referência, se nenhum passou. Não é
    o adversário da MS-1, que pode ser um método que não passou;
  - SH-1: em cada estação da grade, (a) = método sem satélite até 31/12/1980 e o satélite desde 01/01/1981; (b) = método sem
    satélite no período inteiro; total mensal da prevista na validação cruzada de fora (por blocos) e da medida;
  - VZ-1: os estação × mês marcados saem das duas contas.

Leituras declaradas (⚠, para a revisão):
  ⚠ dia de 1981 em diante em que o satélite não prevê (01/01/1981, que não tem CHIRPS pela JD-1; dia sem o produto; estação sem
    uma das covariáveis): em (a) vale a previsão do método sem satélite, como a PS-1 manda fora da cobertura ("antes de 1981 e
    depois dessa data, o método sem satélite"), e o dia é contado. A SH-1 deixou este ponto "a resolver no código";
  ⚠ mês válido da medida: precipitação com todos os dias (regra do D6, a do item 9; [24/12/2026] a normal da NA-1 passou a aceitar até 3 dias faltando, e esta conta não); o mês em que algum dia medido
    não tem nenhuma previsão sai das duas contas;
  ⚠ a prevista é a medida mais o erro gravado; se der negativa por arredondamento, segue como está;
  ⚠ os erros de fora são os do modo por blocos, o mesmo da decisão (P8); a SH-1 diz só "validação cruzada de fora";
  ⚠ a contagem dos dias sem o satélite é de todos os dias medidos desde 1981, também os de meses que saem da conta;
  ⚠ só as estações das dobras (a guardada não está nelas); o mesmo código em duas redes é erro.
Só numpy e módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
from datetime import date

import numpy as np

import satelite_hom_d39 as SH

P = 'precipitação'
REFERENCIA = 'referência'
EPOCA = date(1970, 1, 1).toordinal()
INICIO_DO_SATELITE = date(1981, 1, 1).toordinal()                              # SH-1: "de 01/01/1981 em diante"


def sem_satelite(quadro, variavel):
    """O método que iria para a grade sem o satélite (4-A), pelo quadro da P8; a referência, se nenhum concorrente passou."""
    passam = [x['concorrente'] for x in quadro if x['variável'] == variavel and 'adversário' not in x
              and x['veredito'] == 'troca']
    if len(passam) > 1:
        raise ValueError(f'{variavel}: mais de um concorrente com troca no quadro (4-A): {passam}')
    return passam[0] if passam else REFERENCIA


def satelite_que_passou(quadro, variavel):
    """O nome do satélite, se passou pela MS-1; senão, None."""
    nomes = [x['concorrente'] for x in quadro if x['variável'] == variavel and 'adversário' in x and not x.get('leitura')
             and x['veredito'] == 'troca']
    return nomes[0] if nomes else None


def _meses(dias):
    """ano × 12 + mês − 1 de cada dia (ordinal)."""
    return (np.asarray(dias, np.int64) - EPOCA).astype('datetime64[D]').astype('datetime64[M]').astype(np.int64) + 1970 * 12


def _dias_do_mes(m):
    return (date((m + 1) // 12, (m + 1) % 12 + 1, 1) - date(m // 12, m % 12 + 1, 1)).days


def _na_ordem(dias, erros, quais):
    """Os erros nos `quais` dias (NaN onde não há previsão)."""
    out = np.full(len(quais), np.nan)
    _d, i, j = np.intersect1d(quais, dias, assume_unique=True, return_indices=True)
    out[i] = erros[j]
    return out


def mensais(limpo, erros_sem, erros_sat, variavel):
    """(medida, prevista_a, prevista_b, contagem): {estação: {mês: total}} das estações previstas pelo método sem satélite, e
    {'total', 'em_1981_01_01', 'estações'} dos dias de 1981 em diante em que (a) usou o método sem satélite."""
    series = {}
    for (_r, st, var), s in limpo.items():
        if var != variavel:
            continue
        if st in series:
            raise ValueError(f'a estação {st} tem {var} em duas redes')
        series[st] = s
    medida, prev_a, prev_b = {}, {}, {}
    n = {'total': 0, 'em_1981_01_01': 0, 'estações': 0}
    nada = (np.zeros(0, np.int32), np.zeros(0))
    for st, (d_sem, e_sem) in erros_sem.por_estacao.items():
        s = series[st]
        ha = ~np.isnan(s.valor)
        dias, med = s.dia[ha].astype(np.int64), s.valor[ha]
        sem = _na_ordem(np.asarray(d_sem, np.int64), e_sem, dias)
        d_sat, e_sat = erros_sat.por_estacao.get(st, nada)
        sat = _na_ordem(np.asarray(d_sat, np.int64), e_sat, dias)
        depois = dias >= INICIO_DO_SATELITE
        troca = depois & np.isnan(sat) & ~np.isnan(sem)
        n['total'] += int(troca.sum())
        n['em_1981_01_01'] += int(troca[dias == INICIO_DO_SATELITE].sum())
        n['estações'] += bool(troca.any())
        a = med + np.where(depois & ~np.isnan(sat), sat, sem)
        b = med + sem
        meses, qual, conta = np.unique(_meses(dias), return_inverse=True, return_counts=True)
        qual = np.asarray(qual).reshape(-1)
        cheio = np.array([c == _dias_do_mes(m) for m, c in zip(meses.tolist(), conta.tolist())], bool)

        def total(x, fica):
            soma = np.bincount(qual, np.where(np.isnan(x), 0.0, x), minlength=len(meses))
            return {m: float(v) for m, v, f in zip(meses.tolist(), soma.tolist(), fica.tolist()) if f}
        sem_furo = cheio & (np.bincount(qual, np.isnan(a) | np.isnan(b), minlength=len(meses)) == 0)
        medida[st] = total(med, cheio)
        prev_a[st], prev_b[st] = total(a, sem_furo), total(b, sem_furo)
    return medida, prev_a, prev_b, n


def testar(fase, erros, quadro, regras, variavel=P):
    """A SH-1 com a saída do encadeamento até as dobras (`fase`: limpo, cadastro, marcados), os erros de fora por blocos
    {nome: Erros} e o quadro da P8. None se o satélite não passou pela MS-1 (não há o que testar). Senão, a saída do
    satelite_hom_d39.decide com 'satélite', 'sem_satélite' e 'dias_sem_satélite'."""
    sat = satelite_que_passou(quadro, variavel)
    if sat is None:
        return None
    sem = sem_satelite(quadro, variavel)
    medida, a, b, n = mensais(fase['limpo'], erros[sem], erros[sat], variavel)
    antes = SH.JANEIRO_1981
    if any(a[st].get(t) != v for st in b for t, v in b[st].items() if t < antes):
        raise ValueError('SH-1: as duas contas diferem antes de 1981')
    marcados = {(st, ano * 12 + mes - 1) for st, (ano, mes) in fase['marcados'] or []}
    return dict(SH.decide(medida, a, b, marcados, fase['cadastro'], regras), satélite=sat, sem_satélite=sem,
                dias_sem_satélite=n)
