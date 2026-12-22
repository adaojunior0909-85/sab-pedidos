"""Admissão da estação no D39: coordenada a até 50 km da divisa, altitude (AE-1, AV-1, AZ-1), ilhas (escolha 15) e
tamanho mínimo para a grade (item 10 da Emenda 3; DA4-1).

[21/12/2026] Item (5) da autorização do responsável de 21/12/2026 05:14:50 UTC; sem commit. Escrito depois do teste
pesquisa/sab_v2/teste_admissao_d39.py (11 casos, rodado antes contra as funções vazias).
[22/12/2026] "Pode" do responsável de 22/12/2026 18:51:46 UTC (altitudes, código): ALT-1A, ALT-2A e ALT-3A, com os
casos AL3 e AL5 a AL8 do teste escritos antes (15 casos).

Protocolo (PROTOCOLO_D39_GRADE_PROPRIA.md):
  - §2b.2 item 1 (l.56-58) e Emenda 3, item 2 (l.408): dentro do Brasil ou a até 50 km da divisa;
  - AE-1 (Emenda dos limites, item 11, l.667-668): SRTM 30 m no ponto; mais de 100 m de diferença vai para
    verificação (l.58); AV-1 e AZ-1 (Emenda 3, item 10, l.528-533): a marcada leva "altitude não verificada", sem troca
    nem reprovação automática, e segue com a altitude do cadastro; sem altitude no cadastro, o SRTM no ponto, com o
    aviso "altitude do modelo";
  - notas de 22/12/2026 no fim do protocolo, que completam a AV-1 e a AZ-1:
      ALT-1A: sem SRTM no ponto, segue com a altitude do cadastro e "altitude não verificada"; sem altitude também no
      cadastro, a rodada para (ValueError);
      ALT-2A: 0 no cadastro com SRTM acima do limite (100 m) conta como sem altitude (SRTM, "altitude do modelo");
      ALT-3A: cadastro maior que 0 e menor que 3 m com SRTM acima de 100 m conta como sem altitude (idem);
  - escolha 15 (l.533-534): as ilhas A302, 332000, A422 e 1738001 ficam fora da grade continental, só para conferência;
  - tamanho mínimo (l.534-536; §2b.2 item 5, l.69-71; DA4-1, l.417-420): ≥ 1 ano civil com ≥ 80% dos dias (≥ 292 em
    365 e ≥ 293 em 366), sem os dias reprovados (itens 5 a 9) e sem os status retirados (item 7), denominador o ano
    civil inteiro, por variável.
Cada número vem do `regras` (IT-1, l.547-550); nada embutido.

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ a distância à divisa e o "dentro do Brasil" chegam prontos (a geometria da divisa do IBGE não é desta função).
  ⚠ "mais de 100 m" = |altitude do cadastro − SRTM| > 100 m.
  ⚠ altitude None ou NaN no cadastro = sem altitude; SRTM None ou NaN = sem SRTM no ponto.
  ⚠ ALT-1A: a saída marca 'verificação' True (a altitude não foi conferida), como na estação marcada pela AV-1.
  ⚠ ALT-2A e ALT-3A: "acima de 100 m" = SRTM > 100 m; a estação trocada não leva a marca da AV-1.
  ⚠ coordenada e tamanho mínimo saem como booleanos, sem código do REPROVADOS.csv (o texto não fixa a ação nem o código
    da estação que não atinge o mínimo; teste_qc_d39.py l.53).
  ⚠ tamanho mínimo: as marcas de qc() com ação "reprovado" ou "sem dado" (lista no `regras`) tiram todos os dias de
    data_inicial a data_final daquela estação e variável; "verificação" e "aviso" não tiram; valor None ou NaN não conta;
    a mesma (estação, variável, data) repetida no diário conta uma vez.
  ⚠ ilhas: código comparado como texto exato (OC-1, l.426); saída na ordem OC-1 (bytes em UTF-8).
Só a biblioteca padrão. Sem Earth Engine, sem rede, sem gravar nada. Nenhuma função muda a entrada.
"""
import calendar
import math
from datetime import timedelta


def _falta(v):
    return v is None or (isinstance(v, float) and math.isnan(v))


def coordenada(estacoes, regras):
    """[{'estação', 'dentro_do_brasil', 'distância_à_divisa_km'}] → [{'estação', 'admitida'}] (§2b.2 item 1)."""
    lim = float(regras['distância_máxima_fora_do_brasil_km'])
    return [{'estação': e['estação'],
             'admitida': bool(e['dentro_do_brasil']) or float(e['distância_à_divisa_km']) <= lim}
            for e in estacoes]


def altitude(cadastro, srtm, regras):
    """cadastro [{'estação', 'altitude'}], srtm {estação: altitude do SRTM no ponto (m)} →
    [{'estação', 'altitude', 'verificação', 'aviso'}] (AE-1, AV-1, AZ-1; ALT-1A, ALT-2A, ALT-3A)."""
    lim = float(regras['diferença_máxima_de_altitude_m'])
    zero_srtm = float(regras['altitude_zero_sem_altitude_se_srtm_acima_de_m'])          # ALT-2A
    baixa = float(regras['altitude_baixa_menor_que_m'])                                  # ALT-3A
    baixa_srtm = float(regras['altitude_baixa_sem_altitude_se_srtm_acima_de_m'])         # ALT-3A

    def linha(st, z, verificar, aviso):
        return {'estação': st, 'altitude': float(z), 'verificação': verificar, 'aviso': aviso}

    out = []
    for e in cadastro:
        st = e['estação']
        z, z_srtm = e.get('altitude'), srtm.get(st)
        if _falta(z_srtm):                                                  # ALT-1A
            if _falta(z):
                raise ValueError(f'estação sem altitude no cadastro e sem SRTM no ponto: {st}; a rodada para')
            out.append(linha(st, z, True, 'altitude não verificada'))
            continue
        sem = (_falta(z)                                                    # AZ-1
               or (float(z) == 0.0 and float(z_srtm) > zero_srtm)           # ALT-2A
               or (0.0 < float(z) < baixa and float(z_srtm) > baixa_srtm))  # ALT-3A
        if sem:
            out.append(linha(st, z_srtm, False, 'altitude do modelo'))
        elif abs(float(z) - float(z_srtm)) > lim:                           # l.58, AE-1, AV-1
            out.append(linha(st, z, True, 'altitude não verificada'))
        else:
            out.append(linha(st, z, False, ''))
    return out


def ilhas(cadastro, regras):
    """Códigos do cadastro que são ilhas fora da grade continental (escolha 15), na ordem OC-1."""
    lista = {str(c) for c in regras['ilhas_fora_da_grade']}
    return sorted({str(e['estação']) for e in cadastro if str(e['estação']) in lista},
                  key=lambda c: c.encode('utf-8'))


def tamanho_minimo(diario, marcas, regras):
    """diario [{'estação', 'variável', 'data', 'valor'}], marcas de qc() →
    [{'estação', 'variável', 'anos_civis_válidos', 'entra_na_grade'}] por (estação, variável)."""
    rt = regras['tamanho_mínimo']
    minimos = {int(k): int(v) for k, v in rt['dias_mínimos_no_ano'].items()}
    tiram = set(rt['ações_que_tiram_o_dia'])
    fora = set()
    for m in marcas:
        if m['ação'] not in tiram:
            continue
        d = m['data_inicial']
        while d <= m['data_final']:
            fora.add((m['estação'], m['variável'], d))
            d += timedelta(days=1)
    contagem = {}
    chaves = set()
    vistos = set()
    for r in diario:
        k = (r['estação'], r['variável'])
        chaves.add(k)
        d = r['data']
        if _falta(r['valor']) or (k[0], k[1], d) in fora or (k, d) in vistos:
            continue
        vistos.add((k, d))
        contagem[(k, d.year)] = contagem.get((k, d.year), 0) + 1
    out = []
    for k in sorted(chaves, key=lambda x: (str(x[0]).encode('utf-8'), str(x[1]))):
        anos = sum(1 for (kk, ano), n in contagem.items()
                   if kk == k and n >= minimos[366 if calendar.isleap(ano) else 365])
        out.append({'estação': k[0], 'variável': k[1], 'anos_civis_válidos': anos,
                    'entra_na_grade': anos >= int(rt['anos_civis_mínimos'])})
    return out
