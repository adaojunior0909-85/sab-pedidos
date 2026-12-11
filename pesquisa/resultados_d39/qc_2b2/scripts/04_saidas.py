# QC D39 §2b.2 parcial, passo 4: junta os passos 1–3 e grava em <saida>:
#   REPROVADOS_PARCIAL.csv, PAREAMENTOS.csv, NAO_ATENDE_TAMANHO_PROVISORIO.csv, PENDENTES_DIVISA.csv, contagens.json
#     python3 -I 04_saidas.py <pasta dados> <pasta saida>
import json
import os
import sys

import numpy as np
import pandas as pd

DADOS, SAIDA = sys.argv[1], sys.argv[2]
TRAB = os.path.join(DADOS, 'trab')
FONTES = ('INMET_CONV', 'INMET_AUT', 'ANA_CONV', 'ANA_TELE')


def main():
    M = pd.concat([pd.read_csv(os.path.join(TRAB, f'est_{f}.csv'), dtype={'codigo': str}) for f in FONTES],
                  ignore_index=True)
    fb = pd.read_csv(os.path.join(TRAB, 'fora_br.csv'), dtype={'codigo': str})
    M = M.merge(fb, on=['fonte', 'codigo'], how='left')
    P = pd.read_csv(os.path.join(TRAB, 'pares.csv'), dtype={'codigo_a': str, 'codigo_b': str})
    M['chave'] = M.fonte + ':' + M.codigo
    info = M.set_index('chave')

    # --- critério 1: fora do Brasil > 50 km. A máscara do SAB é só o continente (sem ilhas oceânicas). Reprova-se
    # só a estação > 50 km da máscara E fora da caixa que o próprio repositório usa para o Brasil (lat -34 a 6,
    # lon -74 a -28; pesquisa/cascata/v19r.py, lista_ana). As demais > 50 km (dentro da caixa: possíveis ilhas
    # oceânicas) ficam PENDENTES de conferência com a divisa oficial.
    fora = M[M.dist_km > 50].copy()
    fora['na_caixa'] = fora.lat.between(-34, 6) & fora.lon.between(-74, -28)
    pend = fora[fora.na_caixa]
    rep_fora = fora[~fora.na_caixa]
    R = [{'fonte': r.fonte, 'codigo': r.codigo, 'nome': r.nome if isinstance(r.nome, str) else '', 'lat': r.lat,
          'lon': r.lon, 'motivo': 'FORA_BR50KM',
          'detalhe': f'dist_km={r.dist_km} até o centro do pixel válido mais próximo da máscara do SAB; fora da caixa lat -34..6, lon -74..-28'}
         for r in rep_fora.itertuples()]

    # --- critério 2: duplicatas com fonte original definida → reprova a cópia (lado B, ANA)
    dup = P[P.decisao.str.startswith('DUPLICATA') & P.fonte_original.str.startswith('INMET', na=False)].copy()
    dup['copia'] = dup.fonte_b + ':' + dup.codigo_b
    for chave, g in dup.sort_values('dias_comuns', ascending=False).groupby('copia', sort=False):
        g0 = g.iloc[0]
        r = info.loc[chave]
        det = f'dist_km={g0.dist_km}; r={g0.r}; frac_identicos={g0.frac_identicos}; dias_comuns={g0.dias_comuns}; ' \
              f'criterio={"identicos" if g0.decisao == "DUPLICATA_IDENTICOS" else "r>=0,99"}'
        if len(g) > 1:
            det += '; tambem duplicata de: ' + ', '.join(g.fonte_original.iloc[1:])
        R.append({'fonte': r.fonte, 'codigo': r.codigo, 'nome': r.nome if isinstance(r.nome, str) else '',
                  'lat': r.lat, 'lon': r.lon, 'motivo': f'DUPLICATA_DE:{g0.fonte_original}', 'detalhe': det})
    REP = pd.DataFrame(R)
    REP.to_csv(os.path.join(SAIDA, 'REPROVADOS_PARCIAL.csv'), index=False)

    # --- pareamentos
    rep_set = set(REP.fonte + ':' + REP.codigo)
    P['reprovada_por_este_par'] = np.where(
        P.decisao.str.startswith('DUPLICATA') & P.fonte_original.str.startswith('INMET', na=False),
        P.fonte_b + ':' + P.codigo_b, '')
    P['regra_original'] = np.select(
        [P.fonte_original.str.startswith('INMET', na=False), P.fonte_original.eq('A_DECIDIR')],
        ['INMET e a original de posto com operadora INMET na Hidroweb/telemetria',
         'sem regra fixada para a fonte original deste tipo de par: nenhuma das duas reprovada'], '')
    P.to_csv(os.path.join(SAIDA, 'PAREAMENTOS.csv'), index=False)
    pend[['fonte', 'codigo', 'nome', 'uf', 'lat', 'lon', 'operadora', 'dias_com_dado', 'dist_km']].to_csv(
        os.path.join(SAIDA, 'PENDENTES_DIVISA.csv'), index=False)

    # --- tamanho mínimo provisório, nas que ficam
    M['reprovada'] = M.chave.isin(rep_set)
    fica = M[~M.reprovada]
    fica[fica.anos_80 < 1][['fonte', 'codigo', 'nome', 'lat', 'lon', 'dias_com_dado', 'primeiro', 'ultimo', 'anos_80']] \
        .to_csv(os.path.join(SAIDA, 'NAO_ATENDE_TAMANHO_PROVISORIO.csv'), index=False)

    C = {'por_fonte': {}, 'pares': {}}
    for f in FONTES:
        m = M[M.fonte == f]
        rf = REP[REP.fonte == f]
        k = fica[fica.fonte == f]
        C['por_fonte'][f] = {
            'no_cadastro_ou_arquivo': int(len(m)), 'com_1_dia_ou_mais': int((m.dias_com_dado > 0).sum()),
            'fora_br50km_reprovadas': int((rf.motivo == 'FORA_BR50KM').sum()),
            'fora_mascara_pendentes_divisa': int((pend.fonte == f).sum()),
            'duplicata_reprovadas': int(rf.motivo.str.startswith('DUPLICATA').sum()),
            'ficam': int(len(k)), 'ficam_com_1_dia_ou_mais': int((k.dias_com_dado > 0).sum()),
            'ficam_tamanho_ok': int((k.anos_80 >= 1).sum()), 'ficam_tamanho_nao': int((k.anos_80 < 1).sum())}
    for (a, b), g in P.groupby(['fonte_a', 'fonte_b']):
        C['pares'][f'{a} x {b}'] = {
            'pares_ate_1km': int(len(g)), **{d: int((g.decisao == d).sum()) for d in
                                              ('DUPLICATA_IDENTICOS', 'DUPLICATA_R', 'INCONCLUSIVO', 'NAO_DUPLICATA')},
            'duplicata_original_A_DECIDIR': int((g.fonte_original == 'A_DECIDIR').sum()),
            'reprovacoes_geradas': int((g.reprovada_por_este_par != '').sum())}
    C['totais'] = {'reprovadas': int(len(REP)), 'reprovadas_unicas': int(len(rep_set)), 'pares': int(len(P))}
    json.dump(C, open(os.path.join(SAIDA, 'contagens.json'), 'w'), indent=1, ensure_ascii=False)
    print(json.dumps(C, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
