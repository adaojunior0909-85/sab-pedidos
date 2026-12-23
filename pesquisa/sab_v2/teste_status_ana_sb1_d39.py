"""Teste sintético da SB-1 do D39: o dia da ANA convencional sem status (0) no controle de qualidade.

[22/12/2026] Escrito antes do código, pelo "pode" do responsável de 22/12/2026 22:24:37 UTC ("Gravar a regra e o código").
Regra: emenda de 23/12/2026 (escolha de 22/12/2026) no fim do pesquisa/PROTOCOLO_D39_GRADE_PROPRIA.md (SB-1; muda a escolha 7, l.482):
  - principal com os status 0 (sem status) e 1; os status 2, 3 e 4 e qualquer outro código saem como "sem dado";
  - o dia sem status passa pelo controle inteiro e leva o aviso "sem status da ANA", contado por estação e por ano, fora da
    lista de marcas;
  - a conta de comparação é a mesma rodada com só o status 1, pedida pelo `regras`; a sensibilidade, com 0, 1 e 2.
Função nova, nas duas versões: dias_sem_status(diario, regras) no qc_d39.py e dias_sem_status(series, regras) no
qc_volume_d39.py; saída: lista de {'estação', 'rede', 'variável', 'ano', 'dias', 'aviso'}, em ordem, só dos dias com valor
que entram no principal. Chaves do `regras`: 'status_ana_aceitos_no_principal' (a que já existe) e 'status_ana_sem_status'
(o código que a leitura dá ao dia sem status).

O teste_qc_d39.py (SHA-256 fixado, D39 l.672) não muda: daqui só se usam as ajudas e o REGRAS dele.
Rodar: python3 pesquisa/sab_v2/teste_status_ana_sb1_d39.py. Só dados sintéticos; sem Earth Engine, rede ou gravação.
"""
import copy
import os
import random
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compacto_d39 as K  # noqa: E402
import qc_d39 as Q  # noqa: E402
import qc_volume_d39 as V  # noqa: E402
import teste_qc_d39 as T  # noqa: E402

P, ANA_C, ANA_T = T.P, 'ANA convencional', 'ANA telemétrica'


def regras(aceitos, **outras):
    return dict(copy.deepcopy(T.REGRAS), status_ana_aceitos_no_principal=aceitos, status_ana_sem_status=0, **outras)


PRINCIPAL, COMPARACAO, SENSIBILIDADE = regras([0, 1]), regras([1]), regras([0, 1, 2])


def est(cod, rede=ANA_C, lat=T.LAT0, lon=T.LON0):
    return {'estação': cod, 'rede': rede, 'latitude': lat, 'longitude': lon, 'altitude': 500.0, 'UF': 'MG',
            'região': 'Sudeste', 'trocas_de_metadado': [], 'guardada': False}


def roda(diario, cad, r):
    """As marcas das duas versões, que têm de ser iguais."""
    a = Q.qc(copy.deepcopy(diario), copy.deepcopy(cad), r)
    b = list(V.qc(K.compactar(diario), copy.deepcopy(cad), r).linhas())
    assert a == b, 'as duas versões do QC deram marcas diferentes'
    return a


def conta(diario, r):
    a = Q.dias_sem_status(diario, r)
    b = V.dias_sem_status(K.compactar(diario), r)
    assert a == b, f'as duas versões da contagem diferem: {a[:3]} × {b[:3]}'
    return a


def fora_status(marcas):
    return sorted(m['data_inicial'] for m in marcas if m['código'] == 'status da ANA')


STATUS = [1, 0, 2, 1, 3, 0, 4, 21, 1, 0]
DIAS = [date(2001, 3, 1) + timedelta(days=i) for i in range(len(STATUS))]
BASE = T.serie('A1', ANA_C, P, '2001-03-01', [2.0 + i for i in range(len(STATUS))], status=STATUS)


def s1_principal():
    m = roda(BASE, [est('A1')], PRINCIPAL)
    assert fora_status(m) == [d for d, s in zip(DIAS, STATUS) if s not in (0, 1)], m
    assert all(x['ação'] == Q.SEM_DADO for x in m if x['código'] == 'status da ANA')
    assert len(m) == 4, 'o dia sem status não pode gerar marca'


def s2_comparacao():
    assert fora_status(roda(BASE, [est('A1')], COMPARACAO)) == [d for d, s in zip(DIAS, STATUS) if s != 1]


def s3_sensibilidade():
    assert fora_status(roda(BASE, [est('A1')], SENSIBILIDADE)) == [d for d, s in zip(DIAS, STATUS) if s in (3, 4, 21)]


def s4_controle_inteiro():
    # faixa física: valor negativo sem status é reprovado, como o de status 1
    ruim = copy.deepcopy(BASE)
    ruim[1]['valor'] = -5.0
    m = [x for x in roda(ruim, [est('A1')], PRINCIPAL) if x['data_inicial'] == DIAS[1]]
    assert len(m) == 1 and m[0]['ação'] == Q.REPROVADO and m[0]['código'] == 'faixa', m
    # linha reta: 20 valores iguais seguidos, metade sem status, reprovam os 20; com 19, nenhum
    n = T.REGRAS['linha_reta_valores_iguais_seguidos']
    for quantos, esperado in ((n, n), (n - 1, 0)):
        d = T.serie('A1', ANA_C, P, '2001-03-01', [3.0] * 3 + [7.4] * quantos + [1.0], status=T.ciclo([1, 0], quantos + 4))
        m = roda(d, [est('A1')], PRINCIPAL)
        assert sum(x['código'] == 'linha reta' for x in m) == esperado, (quantos, len(m))
    # na comparação, os sem status saem antes e a sequência fica com menos de 20
    d = T.serie('A1', ANA_C, P, '2001-03-01', [3.0] * 3 + [7.4] * n + [1.0], status=T.ciclo([1, 0], n + 4))
    assert not any(x['código'] == 'linha reta' for x in roda(d, [est('A1')], COMPARACAO))


def s5_contagem():
    d = (T.serie('A1', ANA_C, P, '2000-12-30', [1.0, 2.0, 3.0, 4.0, 5.0], status=[0, 0, 0, 1, 0])
         + T.serie('A0', ANA_C, P, '2001-01-01', [0.0, 2.0, 3.0], status=[0, 2, 1])
         + T.serie('A2', ANA_C, P, '2001-01-01', [1.0, 2.0], status=[1, 3])
         + T.serie('T1', ANA_T, P, '2001-01-01', [1.0, 2.0]))
    d.append({'estação': 'A1', 'rede': ANA_C, 'data': date(2001, 5, 1), 'variável': P, 'valor': None, 'status_ana': 0,
              'horas_com_dado': None})                                     # sem valor: não conta
    antes = copy.deepcopy(d)
    certo = [{'estação': e, 'rede': ANA_C, 'variável': P, 'ano': a, 'dias': n, 'aviso': 'sem status da ANA'}
             for e, a, n in (('A0', 2001, 1), ('A1', 2000, 2), ('A1', 2001, 2))]
    assert conta(d, PRINCIPAL) == certo, conta(d, PRINCIPAL)
    random.Random(3).shuffle(d)
    assert conta(d, PRINCIPAL) == certo, 'a ordem das linhas mudou a contagem'
    assert conta(d, SENSIBILIDADE) == certo
    assert conta(d, COMPARACAO) == [], 'na comparação o dia sem status não entra, e não há aviso'
    assert sorted(map(str, d)) == sorted(map(str, antes)), 'a entrada mudou'


def s6_ausente_nao_e_sem_status():
    # status ausente (redes sem status) não é o 0 da ANA: não sai e não conta
    for aus in (None, float('nan'), '', 'nan'):
        d = T.serie('T1', ANA_T, P, '2001-03-01', [1.0, 2.0, 3.0], status=[aus] * 3)
        assert conta(d, PRINCIPAL) == [] and roda(d, [est('T1', ANA_T)], PRINCIPAL) == []


def s7_codigo_vem_das_regras():
    d = T.serie('A1', ANA_C, P, '2001-03-01', [1.0, 2.0, 3.0], status=[9, 0, 1])
    r = regras([9, 1])
    r['status_ana_sem_status'] = 9
    assert [x['dias'] for x in conta(d, r)] == [1]
    sem = regras([0, 1])
    del sem['status_ana_sem_status']
    for f, x in ((Q.dias_sem_status, d), (V.dias_sem_status, K.compactar(d))):
        try:
            f(x, sem)
        except KeyError:
            continue
        raise AssertionError('sem a chave no regras a contagem tem de parar')


def s8_vizinhas_e_volume():
    # rede de 6 postos com status sorteado: marcas iguais nas duas versões, com e sem os dias sem status
    rng = random.Random(20261222)
    d, cad = [], []
    for i in range(6):
        cad.append(est(f'R{i}', lat=T.LAT0 + 0.12 * i))
        vals = [round(rng.choice([0.0, 0.0, rng.uniform(0, 40)]), 1) for _ in range(800)]
        d += T.serie(f'R{i}', ANA_C, P, '2000-01-01', vals, status=[rng.choice([0, 0, 1, 1, 1, 2]) for _ in vals])
    dia = date(2001, 6, 10)
    for l in d:                       # erro grosso num dia sem status; vizinhas em 0 mm nos três dias (limite de 269,24 mm)
        if l['data'] == dia and l['estação'] == 'R2':
            l['valor'], l['status_ana'] = 290.0, 0
        elif abs((l['data'] - dia).days) <= 1:
            l['valor'], l['status_ana'] = 0.0, 1
    a, b = roda(d, cad, PRINCIPAL), roda(d, cad, COMPARACAO)
    assert any(m['estação'] == 'R2' and m['data_inicial'] == dia and m['código'] == 'vizinhas' for m in a), \
        'o dia sem status não passou pelo teste das vizinhas'
    assert any(m['estação'] == 'R2' and m['data_inicial'] == dia and m['código'] == 'status da ANA' for m in b)
    assert sum(x['dias'] for x in conta(d, PRINCIPAL)) == sum(l['status_ana'] == 0 for l in d) == \
        len(fora_status(b)) - len(fora_status(a))


CASOS = [s1_principal, s2_comparacao, s3_sensibilidade, s4_controle_inteiro, s5_contagem, s6_ausente_nao_e_sem_status,
         s7_codigo_vem_das_regras, s8_vizinhas_e_volume]


def main():
    falhas = 0
    for f in CASOS:
        try:
            f()
            print(f'PASSOU  {f.__name__}')
        except Exception as e:                                             # noqa: BLE001
            falhas += 1
            print(f'FALHOU  {f.__name__}: {type(e).__name__}: {e}')
    print(f'{len(CASOS) - falhas} de {len(CASOS)} casos passaram')
    print('RESULTADO: ' + ('PASSOU' if not falhas else 'NÃO PASSOU'))
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
