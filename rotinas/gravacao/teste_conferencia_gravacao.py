# Teste sintético das regras da conferência semanal da gravação (sem Earth Engine):
#     python rotinas/gravacao/teste_conferencia_gravacao.py
import os
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import regras_conferencia as R  # noqa: E402


def cenario(ult_era5, ult=R.FIM_SAB_V1, alg='V1.9'):
    dias = [date(2026, 1, 1) + timedelta(days=k) for k in range((ult - date(2026, 1, 1)).days + 1)]
    versoes = {d: ('provisoria_era5' if d <= ult_era5 else 'provisoria_gfs') for d in dias}
    return dias, versoes, {d: alg for d in dias}


# 1. situação de hoje (14/12/2026): previsão até 31/12, ERA5 até 04/12, tudo na V1.9: sem problema (antes falhava pela versão)
p, d = R.avaliar(*cenario(date(2026, 12, 4)), date(2026, 12, 14))
assert p == [] and not d['completo'], p
# 2. 28/12/2026: hoje + 10 passa de 31/12, e a meta é cortada no fim do SAB_V1: sem problema
p, d = R.avaliar(*cenario(date(2026, 12, 22)), date(2026, 12, 28))
assert p == [], p
# 3. previsão que acaba antes do que deveria (motor parado): problema
p, _ = R.avaliar(*cenario(date(2026, 12, 4), ult=date(2026, 12, 15)), date(2026, 12, 14))
assert len(p) == 1 and 'previsão' in p[0], p
# 4. 05/01/2027 com ERA5 parado em 25/12: atraso de 11 dias é problema
p, d = R.avaliar(*cenario(date(2026, 12, 25)), date(2027, 1, 5))
assert len(p) == 1 and 'ERA5' in p[0] and not d['completo'], p
# 5. 15/01/2027, ERA5 chegou a 31/12: SAB_V1 completo, sem problema, e a hora da última gravação não se confere mais
p, d = R.avaliar(*cenario(R.FIM_SAB_V1), date(2027, 1, 15))
assert p == [] and d['completo'] and not R.checar_hora_de_gravacao(date(2027, 1, 15), d['completo']), p
# 6. antes do fim, a hora da gravação continua conferida
assert R.checar_hora_de_gravacao(date(2026, 12, 14), False) and R.checar_hora_de_gravacao(date(2026, 12, 31), True)
# 7. versão fora da lista (V1.5) e buraco continuam sendo problema
p, _ = R.avaliar(*cenario(date(2026, 12, 4), alg='V1.5'), date(2026, 12, 14))
assert len(p) == 1 and 'versão' in p[0], p
dias, versoes, algs = cenario(date(2026, 12, 4))
dias.remove(date(2026, 6, 1))
p, _ = R.avaliar(dias, versoes, algs, date(2026, 12, 14))
assert len(p) == 1 and 'faltando' in p[0], p
print('teste_conferencia_gravacao: ok')
