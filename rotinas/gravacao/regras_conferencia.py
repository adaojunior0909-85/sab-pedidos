# Regras puras (sem Earth Engine) da conferência semanal da gravação (rotinas/gravacao/conferencia_gravacao.py); testadas em
# rotinas/gravacao/teste_conferencia_gravacao.py. Trava de 12/12/2026 (registro/SAB_V2_DECISOES.md): o SAB_V1 termina em
# 31/12/2026 (FIM_SAB_V1 de rotinas/gravacao/v18_diario.py e DATA_LIMITE_FIM do motor V1.7d). Depois dessa data só o SAB_V2 continua.
from datetime import date, timedelta

FIM_SAB_V1 = date(2026, 12, 31)
# Versões do algoritmo aceitas nos dias de 2026: o motor (V1.6, V1.7) e as gravações V1.8 e V1.9 (04/12 e 12/12/2026).
VERSOES_ACEITAS_2026 = ('V1.6', 'V1.7', 'V1.8', 'V1.9')
# Versões do motor que o histórico (até 31/12/2025) nunca pode ter.
VERSOES_MOTOR = ('V1.6', 'V1.7')
MIN_DIAS_PREVISAO = 10
MAX_ATRASO_ERA5 = 10


def avaliar(dias, versoes, algs, hoje):
    """dias: lista de date de 2026 no SAB_V1; versoes/algs: {date: str}. Devolve (problemas, dados)."""
    problemas = []
    esperados = [date(2026, 1, 1) + timedelta(days=k) for k in range((max(dias) - date(2026, 1, 1)).days + 1)]
    buracos = sorted(set(esperados) - set(dias))
    repetidos = len(dias) - len(set(dias))
    if buracos or repetidos:
        problemas.append(f'{len(buracos)} dia(s) faltando (ex.: {", ".join(map(str, buracos[:3]))}) e {repetidos} repetido(s)')
    era5 = [d for d in dias if versoes[d] == 'provisoria_era5']
    gfs = [d for d in dias if str(versoes[d]).startswith('provisoria_gfs')]
    ult_era5, ult = (max(era5) if era5 else None), max(dias)
    meta = min(hoje + timedelta(days=MIN_DIAS_PREVISAO), FIM_SAB_V1)       # a previsão nunca passa do fim do SAB_V1
    if ult < meta:
        problemas.append(f'a previsão vai só até {ult} (esperado: pelo menos {meta})')
    completo = ult_era5 is not None and ult_era5 >= FIM_SAB_V1              # todos os dias do SAB_V1 já são ERA5
    if not completo and (ult_era5 is None or (hoje - ult_era5).days > MAX_ATRASO_ERA5):
        problemas.append(f'último dia ERA5 = {ult_era5} (mais de {MAX_ATRASO_ERA5} dias de atraso)')
    fora = sorted({a for a in algs.values() if a not in VERSOES_ACEITAS_2026})
    if fora:
        problemas.append(f'dias de 2026 com outra versão do algoritmo: {fora}')
    return problemas, {'era5': era5, 'gfs': gfs, 'ult_era5': ult_era5, 'ult': ult, 'completo': completo}


def checar_hora_de_gravacao(hoje, completo):
    """O motor grava toda noite, mas só até o fim do SAB_V1: depois que ele está completo, não há o que gravar."""
    return not (completo and hoje > FIM_SAB_V1)
