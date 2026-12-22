# [22/12/2026] Teste sintético da regra (1-1) da precipitação repetida entre redes na etapa das duplicatas do D39, escrito
# ANTES do código (regra 5 do CLAUDE.md), pelo "pode" do responsável de 22/12/2026 10:13:33 UTC (07h13 de Brasília),
# item (24): "Código, com teste antes: a regra (1-1) nas duplicatas."
#
# Regra (PROTOCOLO_D39_GRADE_PROPRIA.md, emenda de 22/12/2026, item 1): no par duplicado da precipitação entre o
# GHCN-Daily e o INMET (convencional ou automática) ou a ANA (convencional ou telemétrica), fica a série do INMET ou da ANA
# e sai a do GHCN-Daily, com o código "duplicata". Qualquer outro par sem regra segue "A_DECIDIR" (OD-2, l.435).
#
# Arquivo à parte: o teste_duplicatas_d39.py (18 casos, SHA-256 890a238b…732a, fixado na nota datada de 20/12 do protocolo)
# não muda e continua valendo. Daqui se importam só as ajudas que montam os dados e comparam a saída (formato, colunas e
# tolerâncias descritos no cabeçalho dele). A saída esperada está escrita à mão. Sem semente, sem Earth Engine, sem rede,
# sem dado real, sem gravar nada.
#
# ⚠ leitura (contrato): regras['duplicatas']['redes_de_cópia_na_precipitação'] = ['GHCN-Daily']. Sem a chave, vale a regra
# de antes (o par sai "A_DECIDIR" e a rodada para): é o que os 18 casos antigos conferem, com o `regras` deles.
#
# Rodar: cd / && python3 -I -B <caminho>/pesquisa/sab_v2/teste_duplicatas_d39_precipitacao.py  (saída 0 só se todos passarem)
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import teste_duplicatas_d39 as T                                                      # noqa: E402
from teste_duplicatas_d39 import (ANA_C, ANA_T, A_DECIDIR, D_0005, GHCN_D, GHCNH, INMET_A, INMET_C, LAT0, LAT1, P, PAR, SR,  # noqa: E402
                                  TX, _ano_ciclo, _c10, ciclo, estacao, rot, serie)

REGRAS = copy.deepcopy(T.REGRAS)
REGRAS['duplicatas']['redes_de_cópia_na_precipitação'] = [GHCN_D]
G = (GHCN_D, 'BR000000001')
CASOS = []


def caso(ident, pontos, diario, cadastro, series, pares, contagens=None, regras=REGRAS):
    CASOS.append({'id': ident, 'pontos': pontos, 'diario': diario, 'cadastro': cadastro, 'fichas': T.FICHAS, 'vento': [],
                  'series': set(series), 'pares': list(pares), 'contagens': dict(contagens or {}), 'regras': regras})


def ghcn(ano=2001, extra=True, soma=0.0):
    """A cópia no GHCN-Daily: 365 dias iguais (ou com soma nos dias com precipitação) e, com extra, janeiro do ano seguinte
    (396 dias): tem MAIS dias que a original, e mesmo assim sai."""
    d = _ano_ciclo(G[1], P, _c10, ano=ano, rede=GHCN_D, soma=soma, so_dias_com_precipitacao=True)
    return d + (serie(G[1], GHCN_D, P, f'{ano + 1}-01-01', ciclo(_c10, 31)) if extra else [])


# PR-1 a PR-4: uma rede de origem de cada vez × GHCN-Daily, a 0,555975 km, 365 dias em comum, 100% idênticos: fica a de
# origem; a do GHCN-Daily sai inteira, de 2001-01-01 a 2002-01-31.
for i, (rede, cod, status, horas) in enumerate([(INMET_C, '83001', None, None), (INMET_A, 'A001', None, 24),
                                                (ANA_C, '2045001', 1, None), (ANA_T, '2045002', None, 24)], 1):
    o = (rede, cod)
    caso(f'PR-{i}', f'(1-1): {rede} × GHCN-Daily, idênticas: fica a {rede}, embora a cópia tenha mais dias',
         _ano_ciclo(cod, P, _c10, rede=rede, status=status, horas=horas) + ghcn(),
         [estacao(cod, rede, LAT0), estacao(G[1], GHCN_D, LAT1)],
         [SR(G[1], GHCN_D, P, '2001-01-01', '2002-01-31', o)],
         [PAR(o, G, P, dist_km=D_0005, dias_comuns=365, r=1.0, frac_identicos=1.0, decisao='DUPLICATA_IDENTICOS',
              fonte_original=rot(o), reprovada_por_este_par=rot(G), tolerancia=0.05, mesma_fonte=False)],
         {(GHCN_D, P): {'duplicatas': 1, 'pares_A_DECIDIR': 0}, (rede, P): {'duplicatas': 1, 'pares_A_DECIDIR': 0}})

# PR-5: duplicata pelo r ≥ 0,99 (2B: só na precipitação). A cópia tem +0,3 mm nos 254 dias com precipitação: diferença de 0,3
# > 0,05, e os 111 dias com zero são idênticos: frac = 111/365 = 0,304110; r ≥ 0,99 (só o lado é conferido).
_o = (ANA_C, '2045001')
caso('PR-5', '(1-1): duplicata pelo r ≥ 0,99: também fica a ANA',
     _ano_ciclo(_o[1], P, _c10, rede=ANA_C, status=1) + ghcn(extra=False, soma=0.3),
     [estacao(_o[1], ANA_C, LAT0), estacao(G[1], GHCN_D, LAT1)],
     [SR(G[1], GHCN_D, P, '2001-01-01', '2001-12-31', _o)],
     [PAR(_o, G, P, dias_comuns=365, r=('>=', 0.99), frac_identicos=111 / 365, decisao='DUPLICATA_R',
          fonte_original=rot(_o), reprovada_por_este_par=rot(G))])

# PR-6: o GHCNh não é o GHCN-Daily: sem regra na precipitação, segue "A_DECIDIR" e nada sai (OD-2).
_i, _h = (INMET_C, '83001'), (GHCNH, 'BRI0000X')
caso('PR-6', 'INMET × GHCNh na precipitação: sem regra, segue "A_DECIDIR" (OD-2)',
     _ano_ciclo(_i[1], P, _c10) + _ano_ciclo(_h[1], P, _c10, rede=GHCNH, horas=24),
     [estacao(_i[1], INMET_C, LAT0), estacao(_h[1], GHCNH, LAT1)], [],
     [PAR(_i, _h, P, decisao='DUPLICATA_IDENTICOS', fonte_original=A_DECIDIR, reprovada_por_este_par='')],
     {(INMET_C, P): {'pares_A_DECIDIR': 1}})

# PR-7: a regra é só da precipitação: ANA × GHCN-Daily na temperatura máxima do ar segue "A_DECIDIR" (a DA5-1 só fala do
# INMET), e INMET × GHCN-Daily na temperatura máxima do ar segue a DA5-1 (fica o INMET).
_t = [28.1, 29.4, 30.2, 27.5, 31.0]
caso('PR-7a', 'ANA × GHCN-Daily na temperatura máxima do ar: segue "A_DECIDIR"',
     _ano_ciclo(_o[1], TX, _t, rede=ANA_C) + _ano_ciclo(G[1], TX, _t, rede=GHCN_D),
     [estacao(_o[1], ANA_C, LAT0), estacao(G[1], GHCN_D, LAT1)], [],
     [PAR(_o, G, TX, decisao='DUPLICATA_IDENTICOS', fonte_original=A_DECIDIR, reprovada_por_este_par='')])
caso('PR-7b', 'DA5-1 sem mudança: INMET × GHCN-Daily na temperatura máxima do ar, fica o INMET',
     _ano_ciclo(_i[1], TX, _t) + _ano_ciclo(G[1], TX, _t, rede=GHCN_D),
     [estacao(_i[1], INMET_C, LAT0), estacao(G[1], GHCN_D, LAT1)],
     [SR(G[1], GHCN_D, TX, '2001-01-01', '2001-12-31', _i)],
     [PAR(_i, G, TX, decisao='DUPLICATA_IDENTICOS', fonte_original=rot(_i), reprovada_por_este_par=rot(G))])

# PR-8: duas séries do GHCN-Daily iguais (mesma rede): a DF-1 não muda (fica a com mais dias).
_g2 = (GHCN_D, 'BR000000002')
caso('PR-8', 'DF-1 sem mudança: GHCN-Daily × GHCN-Daily, fica a série com mais dias com dado',
     ghcn() + _ano_ciclo(_g2[1], P, _c10, rede=GHCN_D),
     [estacao(G[1], GHCN_D, LAT0), estacao(_g2[1], GHCN_D, LAT1)],
     [SR(_g2[1], GHCN_D, P, '2001-01-01', '2001-12-31', G)],
     [PAR(G, _g2, P, decisao='DUPLICATA_IDENTICOS', reprovada_por_este_par=rot(_g2), mesma_fonte=True)])

# PR-9: três séries iguais no mesmo lugar: INMET, ANA com operadora INMET e GHCN-Daily. §2: INMET × ANA, fica o INMET;
# (1-1): o GHCN-Daily sai por qualquer das duas, uma vez só. A ordem dos pares é a das redes em UTF-8 (ANA, GHCN, INMET): o
# primeiro par que tira o GHCN-Daily é o da ANA.
caso('PR-9', 'INMET, ANA com operadora INMET e GHCN-Daily iguais: fica só o INMET; o GHCN-Daily sai uma vez',
     _ano_ciclo(_i[1], P, _c10) + _ano_ciclo(_o[1], P, _c10, rede=ANA_C, status=1) + ghcn(extra=False),
     [estacao(_i[1], INMET_C, LAT0), estacao(_o[1], ANA_C, LAT0, operadora='INMET'), estacao(G[1], GHCN_D, LAT1)],
     [SR(_o[1], ANA_C, P, '2001-01-01', '2001-12-31', _i), SR(G[1], GHCN_D, P, '2001-01-01', '2001-12-31', _o)],
     [PAR(_i, _o, P, fonte_original=rot(_i), reprovada_por_este_par=rot(_o)),
      PAR(_o, G, P, fonte_original=rot(_o), reprovada_por_este_par=rot(G)),
      PAR(_i, G, P, fonte_original=rot(_i), reprovada_por_este_par=rot(G))])

# PR-10: não duplicata não muda: 365 dias em comum, r < 0,99 e poucos idênticos: as duas ficam ("co-localizado").
_inv = [0.0, 7.0, 0.0, 0.0, 12.0, 0.0, 1.0, 20.0, 0.0, 3.0]
caso('PR-10', 'INMET × GHCN-Daily perto, mas não duplicadas: as duas ficam',
     _ano_ciclo(_i[1], P, _c10) + _ano_ciclo(G[1], P, _inv, rede=GHCN_D),
     [estacao(_i[1], INMET_C, LAT0), estacao(G[1], GHCN_D, LAT1)], [],
     [PAR(_i, G, P, decisao='NAO_DUPLICATA', reprovada_por_este_par='', observacao=T.COLOC)])

# PR-11: sem a chave nova no `regras`, vale o de antes: "A_DECIDIR", nada sai.
caso('PR-11', 'sem a chave da (1-1) no regras: "A_DECIDIR", como antes (a rodada para)',
     _ano_ciclo(_i[1], P, _c10) + ghcn(), [estacao(_i[1], INMET_C, LAT0), estacao(G[1], GHCN_D, LAT1)], [],
     [PAR(_i, G, P, decisao='DUPLICATA_IDENTICOS', fonte_original=A_DECIDIR, reprovada_por_este_par='')],
     regras=T.REGRAS)


def main():
    from duplicatas_d39 import duplicatas                                             # noqa: E402
    print(f'Teste sintético da regra (1-1) na etapa das duplicatas do D39: {len(CASOS)} casos\n')
    falhas = []
    for c in CASOS:
        ent = [copy.deepcopy(c[k]) for k in ('diario', 'cadastro', 'fichas', 'vento', 'regras')]
        try:
            probs = T.compara(c, duplicatas(*ent))
            if ent != [c[k] for k in ('diario', 'cadastro', 'fichas', 'vento', 'regras')]:
                probs.append('a função alterou a entrada')
        except (Exception, SystemExit) as e:                                          # noqa: BLE001
            probs = [f'{type(e).__name__}: {e}']
        print(f'{"FALHOU" if probs else "PASSOU"}  [{c["id"]}] {c["pontos"]}')
        for p in probs:
            print(f'        {p}')
        if probs:
            falhas.append(c['id'])
    print(f'\nCasos: {len(CASOS)}; passaram: {len(CASOS) - len(falhas)}; falharam: {len(falhas)}')
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
