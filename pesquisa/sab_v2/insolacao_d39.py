"""Controle da insolação das convencionais (BI-1), antes dos pares da AN-6 e da radiação solar estimada (D39).

[23/12/2026] Escolha BI-1 do responsável (23/12/2026, 04:33:25 UTC): "a insolação do dia passa por dois testes, nesta ordem:
(1) valor menor que 0 ou maior que a duração do dia N (FAO-56, eq. 34, na latitude da estação e na data nominal) é reprovado;
(2) 20 ou mais valores iguais seguidos são reprovados, como na LR-A, pulando a falta, o valor já reprovado e o 0, que nunca é
reprovado por este teste. O dia reprovado fica sem insolação: não entra em par, não gera radiação solar estimada e vai ao
REPROVADOS.csv com o motivo. Vale também para a estação guardada. Se a conferência do dia da insolação (AN-6) mostrar que ela
não é da data nominal, a rodada para e me mostra." Código pela exceção de 23/12/2026 04:55:37 UTC. Escrito depois do teste
pesquisa/sab_v2/teste_insolacao_d39.py (rodado antes contra o módulo vazio).

O limite de 20 é o regras['linha_reta_valores_iguais_seguidos'] (o mesmo da LR-A, qc_d39). Códigos do REPROVADOS: 'faixa' e
'linha reta' (l.87), etapa 'insolação', uma linha por dias de calendário seguidos.

Leituras declaradas (⚠), "decidido pela recomendação" (exceção de 23/12), para o responsável rever:
  (1) "seguidos" é a ordem das datas sem a falta, o reprovado e o 0, como na LR-A (um dia sem linha não quebra a sequência);
  (2) estação sem latitude no cadastro: não há N; a insolação dela não é aprovada, sem linha no REPROVADOS (a estação sem
      coordenada já sai por 'metadado'), e ela vai no resumo 'sem_latitude'.
⚠ A conferência do dia da insolação (AN-6), que para a rodada, é da etapa dos pares (OQ-1, angstrom_d39); a conferência em si
segue sem código. [23/12/2026, nota datada: está no radiacao_d39.confere_dia.]
Só numpy. Não lê arquivo, não grava nada; a entrada não muda.
"""
import math
from datetime import date

import numpy as np

import leitura_volume_d39 as LV
import saidas_d39 as SA

VARIÁVEL = 'insolação'


def _duracoes(latitude, dias):
    """N (h) de cada dia (ordinal), FAO-56, eq. 34 (com as eq. 24 e 25)."""
    d = (np.asarray(dias, 'int64') - date(1970, 1, 1).toordinal()).astype('datetime64[D]')
    j = (d - d.astype('datetime64[Y]').astype('datetime64[D]')).astype(int) + 1
    delta = 0.409 * np.sin(2 * np.pi * j / 365 - 1.39)
    return 24 / np.pi * np.arccos(np.clip(-math.tan(math.radians(latitude)) * np.tan(delta), -1.0, 1.0))


def duracao_do_dia(latitude, data):
    """N (h) da data."""
    return float(_duracoes(latitude, [data.toordinal()])[0])


def controla(insolacao, cadastro, regras):
    """(aprovada {(rede, estação): Insolacao}, linhas do REPROVADOS, resumo) da insolação {(rede, estação): Insolacao}."""
    n_lr = regras['linha_reta_valores_iguais_seguidos']
    lat = {(c['rede'], str(c['estação'])): c.get('latitude') for c in cadastro}
    aprovada, linhas, sem = {}, [], []
    for k, s in insolacao.items():
        rede, est = k[0], str(k[1])
        fi = lat.get((rede, est))
        if fi is None or (isinstance(fi, float) and math.isnan(fi)):
            sem.append(k)
            continue
        dia, v = np.asarray(s.dia), np.asarray(s.valor, float)
        if len(dia) > 1 and not (np.diff(dia) > 0).all():
            raise ValueError(f'insolação de {rede} {est}: datas fora de ordem ou repetidas')
        n = _duracoes(fi, dia)
        faixa = ~np.isnan(v) & ((v < 0) | (v > n))
        reta = np.zeros(len(v), bool)
        q = np.flatnonzero(~np.isnan(v) & ~faixa & (v != 0))
        if len(q):
            x = v[q]
            cortes = np.flatnonzero(np.diff(x) != 0) + 1
            for grupo in np.split(q, cortes):
                if len(grupo) >= n_lr:
                    reta[grupo] = True
        for mascara, codigo, motivo in ((faixa, 'faixa', 'insolação menor que 0 ou maior que a duração do dia (BI-1)'),
                                        (reta, 'linha reta', f'{n_lr} ou mais valores iguais seguidos (BI-1)')):
            if mascara.any():
                for ini, fim, m in SA._faixas(dia[mascara]):
                    linhas.append({'rede': rede, 'estação': est, 'variável': VARIÁVEL, 'data_inicial': ini, 'data_final': fim,
                                   'dias': m, 'etapa': 'insolação', 'código': codigo, 'motivo': motivo})
        fica = ~(faixa | reta)
        aprovada[k] = LV.Insolacao(dia[fica], v[fica])
    linhas.sort(key=lambda r: (r['rede'], r['estação'], r['data_inicial'], r['código']))
    return aprovada, linhas, {'sem_latitude': sorted(sem)}
