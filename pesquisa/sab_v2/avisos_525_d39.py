"""Os dois avisos do nº 525 (PROTOCOLO_D39, nota datada de 27/12/2026), para o quadro final. Só aviso e lista: nada sai da grade, nenhuma conta muda.

(1) Os nove postos da ANA com a coordenada em dúvida (COD-1, item 6; nº 313) ficam com a coordenada da ANA; a lista, com as duas distâncias do
    protocolo, sai cifrada, e o QUADRO_AVISOS leva a contagem.
(3) Cópia com um dia de diferença: entre os pares a até 1 km comparados na etapa das duplicatas, com 365 dias ou mais em comum e "não duplicata" na
    mesma data, os que têm, em +1 ou em −1 dia, 99% ou mais de dias idênticos ou, só na precipitação, correlação de 0,99 ou mais.
As listas têm código de estação: o nome não começa por QUADRO_, e só saem da máquina cifradas. Módulo fora da conta (conta_sha)."""
import csv
import os

PRECIPITACAO = 'precipitação'
DISTANCIA_KM, DIAS_EM_COMUM, IDENTICOS, CORRELACAO = 1.0, 365, 0.99, 0.99
# posto: (km da coordenada da ANA até a borda do quadrado de 1° do código, km até a coordenada do GHCN-Daily), como na nota do nº 525
EM_DUVIDA = {'1556007': (92, 106), '1063001': (27, 67), '2152000': (22, 33), '1249002': (18, 21), '2056007': (3.5, 11), '2856006': (2.0, 7),
             '344011': (0.9, 3), '969001': (0.7, 54), '1954004': (0.3, 6)}
COLUNAS_POSTOS = ('posto', 'km_até_o_quadrado_do_código', 'km_até_o_GHCN-Daily', 'situação')
COLUNAS_COPIA = ('variável', 'rede_a', 'estação_a', 'rede_b', 'estação_b', 'distância_km', 'dias_em_comum', 'idênticos_+1', 'idênticos_-1', 'r_+1', 'r_-1',
                 'da_rede_guardada')
ASSUNTO_POSTOS = 'postos da ANA com a coordenada em dúvida (nº 525)'
ASSUNTO_COMPARADOS = 'pares a até 1 km comparados para cópia com um dia de diferença (nº 525)'
ASSUNTO_COPIA = 'pares com cópia com um dia de diferença (nº 525)'
ASSUNTO_GUARDADA = 'pares com cópia com um dia de diferença e estação da rede guardada (nº 525)'


def _chave(rede, nome):
    """O nome único ('rede|código' nos códigos repetidos entre redes) volta ao código."""
    rede, nome = str(rede), str(nome)
    return rede, nome[len(rede) + 1:] if nome.startswith(f'{rede}|') else nome


def _guardadas(cadastro):
    return {_chave(c['rede'], c['estação']) for c in cadastro if c.get('guardada')}


def coordenada_em_duvida(cadastro, limpo, redes_da_ana):
    ficaram = {_chave(r, e) for r, e, v in limpo if v == PRECIPITACAO}
    guard, ana = _guardadas(cadastro), {str(r) for r in redes_da_ana}
    out = []
    for posto, (quadrado, ghcn) in EM_DUVIDA.items():
        ks = [k for k in ficaram if k[0] in ana and k[1] == posto]
        situacao = 'fora da rodada' if not ks else 'na rede guardada' if any(k in guard for k in ks) else 'na grade'
        out.append(dict(zip(COLUNAS_POSTOS, (posto, quadrado, ghcn, situacao))))
    return out


def copias_um_dia(cadastro, pareamento):
    """(linhas de COLUNAS_COPIA, {variável: pares comparados})."""
    guard, linhas, comparados = _guardadas(cadastro), [], {}
    for p in pareamento:
        if p['decisao'] != 'NAO_DUPLICATA' or p['dist_km'] > DISTANCIA_KM or (p['dias_comuns'] or 0) < DIAS_EM_COMUM:
            continue
        var = p['variavel']
        comparados[var] = comparados.get(var, 0) + 1
        fr = [p.get(f'frac_identicos_{s}') for s in ('A(t+1)xB(t)', 'A(t)xB(t+1)')]
        r = [p.get(f'r_info_{s}') for s in ('A(t+1)xB(t)', 'A(t)xB(t+1)')]
        if not (any(x is not None and x >= IDENTICOS for x in fr) or (var == PRECIPITACAO and any(x is not None and x >= CORRELACAO for x in r))):
            continue
        a, b = (str(p['fonte_a']), str(p['codigo_a'])), (str(p['fonte_b']), str(p['codigo_b']))
        n = sum(_chave(*k) in guard for k in (a, b))
        linhas.append(dict(zip(COLUNAS_COPIA, (var, *a, *b, round(float(p['dist_km']), 3), p['dias_comuns'], *fr, *r, ('nenhuma', 'uma', 'as duas')[n]))))
    return linhas, comparados


def _grava(pasta, nome, colunas, linhas):
    with open(os.path.join(pasta, nome), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, colunas, lineterminator='\n')
        w.writeheader()
        w.writerows(linhas)


def avisos_e_listas(fase, redes_da_ana, pasta):
    """Grava as duas listas e devolve as linhas do QUADRO_AVISOS (só contagens)."""
    postos = coordenada_em_duvida(fase['cadastro'], fase['limpo'], redes_da_ana)
    dup = fase['etapas'].get('duplicatas')
    linhas, comparados = copias_um_dia(fase['cadastro'], dup['pareamento'] if dup else ())
    _grava(pasta, 'LISTA_COORDENADA_EM_DUVIDA.csv', COLUNAS_POSTOS, postos)
    _grava(pasta, 'LISTA_COPIA_UM_DIA.csv', COLUNAS_COPIA, linhas)
    out = []

    def conta(assunto, conjunto, n):
        out.append({'assunto': assunto, 'conjunto': conjunto, 'contagem': n, 'valor': ''})
    for s in ('na grade', 'na rede guardada', 'fora da rodada'):
        conta(ASSUNTO_POSTOS, s, sum(x['situação'] == s for x in postos))
    for var in sorted(comparados):
        do_par = [x for x in linhas if x['variável'] == var]
        conta(ASSUNTO_COMPARADOS, var, comparados[var])
        conta(ASSUNTO_COPIA, var, len(do_par))
        conta(ASSUNTO_GUARDADA, var, sum(x['da_rede_guardada'] != 'nenhuma' for x in do_par))
    if not dup:
        out.append({'assunto': ASSUNTO_COMPARADOS, 'conjunto': '', 'contagem': '', 'valor': 'a etapa das duplicatas não veio: não contado'})
    return out
