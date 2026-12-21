"""Laço da validação cruzada do D39: blocos de 1° (DB-3) com a escolha de dentro aninhada (VA-1, RC-1, RB-1), uma
estação de fora (§3 passo 6), sítio fora do treino (GD-1).

[21/12/2026] Item (5) da autorização do responsável de 21/12/2026 05:14:50 UTC; sem commit. Escrito depois do teste
pesquisa/sab_v2/teste_cv_d39.py (10 casos, rodado antes contra a função vazia).

Protocolo (PROTOCOLO_D39_GRADE_PROPRIA.md):
  - §3 passo 6 (l.117-121): deixa uma estação de fora, e também blocos de 1°; a rede guardada nunca entra;
  - DB-3 (l.608): grupos de dobras()['grupo'] (limites_d39.dobras, que já tira a rede guardada e as redes fora);
  - VA-1 (l.605): de fora, cada grupo previsto pelos outros; de dentro, só com as estações das outras dobras e pelos
    mesmos grupos menos o de fora, escolhe o candidato; o valor da grade é o que a mesma escolha dá com todas as
    estações da grade; o valor de cada dobra sai só como leitura ('escolhas');
  - RC-1 (l.606) e RB-1 (l.607): menor mediana dos RMSE das estações na validação de dentro, sem significância;
    empate pela ordem da lista;
  - GD-1 (l.610): ao prever uma estação, saem do treino as estações do mesmo sítio (de fora, de dentro, uma de fora);
  - erro = estimado − medido (PC-1 (L, (af)), l.590); saída no formato de decidir() (teste_limites_d39.py l.63-64).

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ [21/12/2026] "RMSE no Brasil": entram todas as estações da saída, inclusive as de fora do Brasil a até 50 km da
    divisa, que recebem a região da estação com UF mais próxima pela RE-1 (D39 l.57 e l.640-641; limites_d39.py l.21-22).
  ⚠ só entram (treino e alvo) as estações de dobras()['grupo'], dia a dia, com valor no dia (None/NaN = sem dado).
  ⚠ os grupos percorridos são os que têm estação (DB-3 dá 0 a 9; grupo vazio não gera dobra).
  ⚠ RMSE da estação na de dentro: todos os dias em que ela foi prevista naquela escolha; estação sem previsão fica
    fora da mediana; candidato sem nenhuma estação com RMSE, ou nenhum candidato com RMSE: ValueError (não fixado).
  ⚠ cada (estação, dia) é previsto numa chamada própria de prever(), com o treino daquele alvo (a GD-1 muda o treino
    por alvo); é lento em dados reais e só a forma está conferida aqui.
  ⚠ "uma estação de fora" com mais de um candidato: ValueError (o protocolo só fixa a escolha de dentro para os blocos,
    VA-1; depende de escolha do responsável). [Superado pela nota datada abaixo; sem apagar texto.]

[21/12/2026, nota datada] Ajustado pela escolha (E) do responsável (registro/SAB_V2_DECISOES.md, entrada de 21/12,
item (E); commit e6d085a) e pelo "pode" de 21/12/2026 21:26:23 UTC ("Ajustar o cv"), com os casos CV10 e CV11 do
teste_cv_d39.py escritos antes: em "uma estação de fora" com mais de um candidato, cada estação é prevista pelas outras
da grade (sem o próprio sítio, GD-1) com o candidato que a validação de dentro escolheu (RC-1, RB-1) na dobra de fora
de blocos de 1° que contém a estação (VA-1), sem validação de dentro nova por estação; a estação nunca entra na escolha
do candidato com que é prevista. 'escolhas' e 'candidato_da_grade' saem como no modo 'blocos'.
  ⚠ leitura declarada da escolha (E): "a validação de dentro" é a da dobra de blocos que contém a estação, e não a
    escolha com todas as estações (o valor da grade).
Só a biblioteca padrão (e limites_d39.interpolar quando prever é None). Sem Earth Engine, sem rede, sem gravar nada.
A função não muda a entrada.
"""
import math
import statistics


def _sem_dado(v):
    return v is None or (isinstance(v, float) and math.isnan(v))


def _oc1(c):
    return str(c).encode('utf-8')


def validacao_cruzada(diario, cadastro, dobras, variavel, nome, metodo, candidatos, regras, modo='blocos',
                      prever=None):
    """Saída: {'erros': [{'variável', 'método', 'estação', 'latitude', 'longitude', 'região', 'data', 'erro'}] em
    ordem de (estação, data), 'escolhas': [{'dobra', 'candidato'}], 'candidato_da_grade'}."""
    if prever is None:
        from limites_d39 import interpolar as prever       # noqa: E402
    if not candidatos:
        raise ValueError('nenhum candidato')
    grupo = dict(dobras['grupo'])
    cad = {c['estação']: c for c in cadastro if c['estação'] in grupo}
    faltam = sorted(set(grupo) - set(cad), key=_oc1)
    if faltam:
        raise ValueError(f'estações de dobras sem cadastro: {faltam}')
    sitio = {}
    for s in dobras.get('sítios', []):                       # GD-1
        for x in s:
            sitio[x] = set(s)
    por_dia = {}
    for r in diario:
        if r['variável'] != variavel or r['estação'] not in grupo or _sem_dado(r['valor']):
            continue
        por_dia.setdefault(r['data'], {})[r['estação']] = float(r['valor'])
    dias = sorted(por_dia)
    grupos = sorted(set(grupo.values()))

    def preve(alvos, treino_base, parametros):
        """{(estação, dia): erro} dos alvos, cada um previsto pelo treino_base sem o próprio sítio (GD-1)."""
        out = {}
        for dia in dias:
            vd = por_dia[dia]
            for st in alvos:
                if st not in vd:
                    continue
                fora = sitio.get(st, set()) | {st}
                treino = [x for x in sorted(treino_base, key=_oc1) if x not in fora and x in vd]
                valores = [{'estação': x, 'latitude': cad[x]['latitude'], 'longitude': cad[x]['longitude'],
                            'altitude': cad[x].get('altitude'), 'valor': vd[x]} for x in treino]
                ponto = [{'ponto': st, 'latitude': cad[st]['latitude'], 'longitude': cad[st]['longitude'],
                          'altitude': cad[st].get('altitude')}]
                res = prever(valores, ponto, metodo, dict(parametros), regras)
                v = res[0]['valor'] if res else None
                if not _sem_dado(v):
                    out[(st, dia)] = float(v) - vd[st]                         # estimado − medido
        return out

    def escolhe(gs):
        """RC-1 + RB-1: validação por grupos só com os grupos gs; menor mediana dos RMSE; empate pela ordem."""
        melhor = None
        for i, c in enumerate(candidatos):
            erros = {}
            for h in gs:
                alvos = [x for x in grupo if grupo[x] == h]
                base = [x for x in grupo if grupo[x] in gs and grupo[x] != h]
                erros.update(preve(alvos, base, c))
            por_est = {}
            for (st, _d), e in erros.items():
                por_est.setdefault(st, []).append(e)
            rmses = [math.sqrt(math.fsum(e * e for e in es) / len(es)) for es in por_est.values()]
            if not rmses:
                raise ValueError(f'candidato {i} sem estação prevista na validação de dentro')
            med = statistics.median(rmses)
            if melhor is None or med < melhor[1]:
                melhor = (i, med)
        return melhor[0]

    escolhas = []
    erros = {}
    if modo == 'blocos':
        for g in grupos:
            alvos = [x for x in grupo if grupo[x] == g]
            base = [x for x in grupo if grupo[x] != g]
            if len(candidatos) > 1:                                             # VA-1
                k = escolhe([h for h in grupos if h != g])
                escolhas.append({'dobra': g, 'candidato': k})
            else:
                k = 0
            erros.update(preve(alvos, base, candidatos[k]))
        grade = escolhe(grupos) if len(candidatos) > 1 else 0
    elif modo == 'uma estação':
        # [21/12/2026] escolha (E): o candidato da validação de dentro da dobra de blocos que contém a estação
        k_dobra = {}
        for g in grupos:
            if len(candidatos) > 1:
                k_dobra[g] = escolhe([h for h in grupos if h != g])
                escolhas.append({'dobra': g, 'candidato': k_dobra[g]})
            else:
                k_dobra[g] = 0
        for st in sorted(grupo, key=_oc1):
            erros.update(preve([st], [x for x in grupo if x != st], candidatos[k_dobra[grupo[st]]]))
        grade = escolhe(grupos) if len(candidatos) > 1 else 0
    else:
        raise ValueError(f'modo desconhecido: {modo!r}')
    linhas = []
    for (st, dia) in sorted(erros, key=lambda t: (_oc1(t[0]), t[1])):
        c = cad[st]
        linhas.append({'variável': variavel, 'método': nome, 'estação': st, 'latitude': c['latitude'],
                       'longitude': c['longitude'], 'região': c.get('região'), 'data': dia, 'erro': erros[(st, dia)]})
    return {'erros': linhas, 'escolhas': escolhas, 'candidato_da_grade': grade}
