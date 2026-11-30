# D19: a série COMPLETA da estimativa do SAB (OISST) × CPC, inclusive os meses em que o OISST ainda é provisório (os
# que a operação usa e que a auditoria mensal deixa de fora). Roda o 02_auditoria_roni_cpc.py SEM MUDANÇA, em modo
# teste (GRAVAR_ASSET = False, como o rodar_roni.py com ROTINA_TESTE=1: nada é gravado no Earth Engine), numa pasta
# temporária, e guarda sab × oficial sem o filtro de provisório.
# Saída: rotinas/resultados/roni/d19_serie_completa.csv (mesmas colunas da auditoria, separador ';' e vírgula decimal).
#     python rotinas/roni/d19_dados.py
import os
import sys
import tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
SCRIPT = os.path.join(AQUI, '02_auditoria_roni_cpc.py')
SAIDA = os.path.join(RAIZ, 'rotinas', 'resultados', 'roni', 'd19_serie_completa.csv')


def main():
    src = open(SCRIPT, encoding='utf-8').read()
    assert src.count('GRAVAR_ASSET = True ') == 1
    src = src.replace('GRAVAR_ASSET = True ', 'GRAVAR_ASSET = False', 1)
    g = {'__name__': '__main__'}
    antes = os.getcwd()
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            exec(compile(src, SCRIPT, 'exec'), g)
        finally:
            os.chdir(antes)
    sab, oficial = g['sab'], g['oficial']
    comp = (sab[['ano', 'mes', 'RONI_SAB', 'RONI_SAB_2c', 'provisorio_tri']]
            .merge(oficial[['ano', 'mes', 'RONI', 'RONI_2c']], on=['ano', 'mes'])).sort_values(['ano', 'mes'])
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    comp.to_csv(SAIDA, index=False, sep=';', decimal=',')
    print(f'{len(comp)} trimestres ({comp.provisorio_tri.sum()} com OISST provisório) em {SAIDA}')


if __name__ == '__main__':
    sys.exit(main())
