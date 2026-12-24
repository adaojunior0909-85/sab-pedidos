"""Pares de Angström e radiação solar estimada das convencionais (D39; OQ-1, passos 2 e 3).

[23/12/2026] Escolha OQ-1 do responsável (23/12/2026, 04:33:25 UTC): "(1) o controle de qualidade da Emenda 3 (itens 4 a 9)
roda primeiro sem a radiação solar estimada; na radiação solar, só com os piranômetros; (2) com os dias aprovados dos
piranômetros e a insolação aprovada, é feita a calibração da AN-6; (3) a radiação solar das convencionais é estimada da
insolação aprovada, com os coeficientes da região e do mês (AN-1 e AN-8); (4) a estimada passa pelos testes que a Emenda 3 já
fixa para a radiação solar [...]". Código pela exceção de 23/12/2026 04:55:37 UTC. Escrito depois do teste
pesquisa/sab_v2/teste_angstrom_d39.py (rodado antes contra o módulo vazio).

Aqui: os pares (AN-4: convencional × automática a ≤ 1 km; AN-6: n da convencional, Rs do piranômetro, Ra e N pela FAO-56, só
os dias aprovados das duas; RG-11: sem a guardada), a calibração pela limites_d39.angstrom (AN-1, AN-4, AN-8, AN-10, RA-1) e a
estimada Rs = (a + b n/N) Ra em todos os dias com insolação aprovada, na região e no mês da estação.

Quem chama entrega: a insolação aprovada da insolacao_d39.controla (BI-1) e a radiação solar dos piranômetros já sem os dias
que o QC tirou (passo 1), as duas {(rede, estação): (dia ordinal, valor)}; o cadastro com 'região', 'latitude', 'longitude' e
'guardada'; e `dia_da_insolacao`: o resultado da conferência da AN-6 ('data nominal'). Outro valor para a rodada (BI-1: "Se a
conferência do dia da insolação (AN-6) mostrar que ela não é da data nominal, a rodada para e me mostra").

Leituras declaradas (⚠), "decidido pela recomendação" (exceção de 23/12), para o responsável rever:
  (1) o piranômetro é o das automáticas do INMET; o identificador do par é "rede|estação";
  (2) Ra e N com a latitude da convencional (a automática está a ≤ 1 km);
  (3) convencional sem região ou sem latitude: não é estimada e vai no resumo;
  (4) convencional com duas automáticas a ≤ 1 km conta como dois pares (AN-8). [24/12/2026] No cadastro gravado, o caso é o contrário: a
      automática A713 (Sudeste) tem duas convencionais no mesmo ponto (83204 e 83770) e pode contar como dois pares, se as duas tiverem
      365 dias de insolação em comum com ela (item 12 do código único: só declarado, a conta não muda);
⚠ O passo (4) (testes da Emenda 3 na estimada, com os piranômetros só como vizinhas, sem serem julgados de novo) ainda não tem
código; será feito em módulo novo, sem mudar o qc_d39. Sem ele, a radiação solar segue sem P7 e P8 no programa (SEM_CÓDIGO).
A conferência do dia da insolação (AN-6, l.683: não conferida) não tem código: quem chamar só passa 'data nominal' depois dela.
[23/12/2026, nota datada: os dois já têm código, o passo (4) no qc_rs_estimada_d39 (nº 351) e a conferência do dia no radiacao_d39
(item (5) da fila), que liga tudo no encadeamento.]
Só numpy e módulos do D39. Não lê arquivo, não grava nada; a entrada não muda.
"""
from datetime import date

import numpy as np

import grade_d39 as GR
import insolacao_d39 as IN
import leitura_volume_d39 as LV
import limites_d39 as LIM
import regras_producao_d39 as REG


def _cad(cadastro):
    return {(c['rede'], str(c['estação'])): c for c in cadastro}


def _lat(c):
    v = None if c is None else c.get('latitude')
    return None if v is None or v != v else float(v)


def pares(insolacao, rs_piranometro, cadastro, regras):
    """Os registros que a limites_d39.angstrom lê, um por par e por dia com as duas séries aprovadas."""
    ra_regras = regras['angstrom']
    cad = _cad(cadastro)
    autos = [(k, c) for k, c in cad.items()
             if k[0] == REG.INMET_A and (k in {(r, str(e)) for r, e in rs_piranometro}) and not c.get('guardada')
             and _lat(c) is not None and c.get('longitude') is not None]
    rs = {(r, str(e)): s for (r, e), s in rs_piranometro.items()}
    out = []
    for (rede, est), s in sorted(insolacao.items(), key=lambda kv: (kv[0][0], str(kv[0][1]))):
        k = (rede, str(est))
        c = cad.get(k)
        fi = _lat(c)
        if rede != REG.INMET_C or fi is None or c.get('longitude') is None or c.get('guardada') or not c.get('região'):
            continue
        for ka, ca in sorted(autos):
            dist = float(LIM._haversine((fi, float(c['longitude'])), (_lat(ca), float(ca['longitude'])),
                                        regras['raio_da_terra_km']))
            if dist > ra_regras['distância_máxima_do_par_km']:
                continue
            a = rs[ka]
            dia_n, n = np.asarray(s.dia), np.asarray(s.valor, float)
            dia_r, v = np.asarray(a.dia), np.asarray(a.valor, float)
            comum, i, j = np.intersect1d(dia_n, dia_r, return_indices=True)
            ok = ~np.isnan(n[i]) & ~np.isnan(v[j])
            comum, i, j = comum[ok], i[ok], j[ok]
            nn = IN._duracoes(fi, comum)
            for d, h, total, medida in zip(comum, n[i], nn, v[j]):
                data = date.fromordinal(int(d))
                out.append({'convencional': f'{k[0]}|{k[1]}', 'automática': f'{ka[0]}|{ka[1]}', 'distância_km': dist,
                            'qc_convencional': True, 'qc_automática': True, 'data': data, 'região': c['região'],
                            'insolação_h': float(h), 'N_h': float(total), 'Rs_MJ_m2_d': float(medida),
                            'Ra_MJ_m2_d': float(GR.ra(fi, data.timetuple().tm_yday))})
    return out


def estima(insolacao, cadastro, celulas, regras):
    """({(rede, estação): Insolacao(dia, Rs estimada)}, sem região ou latitude)."""
    cad = _cad(cadastro)
    coef = {(c['região'], c['mês']): (c['a'], c['b']) for c in celulas}
    out, sem = {}, []
    for k, s in insolacao.items():
        rede, est = k[0], str(k[1])
        c = cad.get((rede, est))
        fi = _lat(c)
        if fi is None or not c.get('região'):
            sem.append((rede, est))
            continue
        dia, n = np.asarray(s.dia), np.asarray(s.valor, float)
        datas = [date.fromordinal(int(d)) for d in dia]
        a = np.array([coef[(c['região'], d.month)][0] for d in datas])
        b = np.array([coef[(c['região'], d.month)][1] for d in datas])
        ra = np.array([GR.ra(fi, d.timetuple().tm_yday) for d in datas])
        nn = IN._duracoes(fi, dia)
        out[k] = LV.Insolacao(dia, (a + b * n / nn) * ra)
    return out, sorted(sem)


def calibra_e_estima(insolacao, rs_piranometro, cadastro, regras, dia_da_insolacao):
    """Passos (2) e (3) da OQ-1: {'estimada', 'células', 'conferência', 'resumo'}."""
    if dia_da_insolacao != 'data nominal':
        raise ValueError('a conferência do dia da insolação (AN-6) não mostrou a data nominal; a rodada para (BI-1)')
    cal = LIM.angstrom(pares(insolacao, rs_piranometro, cadastro, regras), None, regras)
    estimada, sem = estima(insolacao, cadastro, cal['células'], regras)
    return {'estimada': estimada, 'células': cal['células'], 'conferência': cal['conferência'],
            'resumo': {'sem_região': sem}}
