"""As métricas do autor do BR-DWGD (D39 §3, passo 6): R, viés, RMSE, MAE, CRE, PC, CSI, CSIL e CSIH.

[23/12/2026] Item (6) da fila de código do responsável. Definições lidas em Xavier, King e Scanlon (2017), "An update of Xavier,
King and Scanlon (2016) daily precipitation gridded data set for the Brazil", SBSR, tabela 1 e texto
(careyking.com/wp-content/uploads/2017/08/Xavier-et-al-2017-SBSR-Update-of-Brazil-precipitation-gridded-data-set.pdf):
  - CRE = Σ(medido − estimado)² / Σ(medido − média do medido)²; PC = (a + d) / (a + b + c + d); CSI = a / (a + b + c), com a
    acertos, b alarmes falsos, c perdas e d negativos certos; dia chuvoso com mais de 0,5 mm; CSIH = CSI dos dias acima do
    percentil 95; todos os pares de dias juntos.

Leituras declaradas (⚠; o artigo não diz; para o responsável rever):
  ⚠ o percentil 95 é o do medido no conjunto avaliado, com todos os dias (e não só os chuvosos), e o mesmo limite vale para o medido
    e para o estimado;
  ⚠ CSIL (extremos baixos) não está nesse artigo: [26/12/2026, nº 492] é o CSI dos dias abaixo do percentil 5 do medido (Xavier et al.
    2016, doi 10.1002/joc.4518, p. 2649, eq. 15). Na precipitação, com muitos dias sem precipitação, o percentil 5 é 0, nenhum dia fica
    abaixo dele e a coluna sai vazia;
  ⚠ PC e CSI só na precipitação; CSIH em todas as variáveis;
  ⚠ viés = média do estimado menos a do medido, na unidade da variável, e também em % da soma do medido.
Só numpy.
"""
import math

import numpy as np

P = 'precipitação'
CHUVOSO_ACIMA_MM = 0.5                                                                       # D39 l.119
PERCENTIL_ALTO = 95.0                                                                        # D39 l.119
PERCENTIL_BAIXO = 5.0                               # [26/12/2026, nº 492] CSIL: Xavier et al. 2016, doi 10.1002/joc.4518, p. 2649, eq. 15
NOMES = ('R', 'viés', 'viés %', 'RMSE', 'MAE', 'CRE', 'PC', 'CSI', 'CSIL', 'CSIH')


def _csi(o, s):
    a, b, c = int((o & s).sum()), int((~o & s).sum()), int((o & ~s).sum())
    return a / (a + b + c) if a + b + c else None


def metricas(medido, estimado, variavel, percentil_baixo=PERCENTIL_BAIXO):
    """{nome: valor ou None (não se aplica ou não dá para calcular)}."""
    o, s = np.asarray(medido, float), np.asarray(estimado, float)
    out = dict.fromkeys(NOMES)
    if not len(o):
        return out
    d = s - o
    var = float(((o - o.mean()) ** 2).sum())
    out.update({'viés': float(d.mean()), 'RMSE': math.sqrt(float((d * d).mean())), 'MAE': float(np.abs(d).mean())})
    if o.sum() != 0:
        out['viés %'] = float(100 * d.sum() / o.sum())
    if var > 0:
        out['CRE'] = float((d * d).sum()) / var
        if np.ptp(s) > 0:
            out['R'] = float(np.corrcoef(o, s)[0, 1])
    if variavel == P:
        co, cs = o > CHUVOSO_ACIMA_MM, s > CHUVOSO_ACIMA_MM
        out['PC'], out['CSI'] = float((co == cs).mean()), _csi(co, cs)
    alto = np.percentile(o, PERCENTIL_ALTO)
    out['CSIH'] = _csi(o > alto, s > alto)
    baixo = np.percentile(o, percentil_baixo)
    out['CSIL'] = _csi(o < baixo, s < baixo)
    return out
