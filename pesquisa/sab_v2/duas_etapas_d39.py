"""Concorrente do D39 na precipitação: ocorrência e quantidade em duas etapas (PO-1), na validação cruzada e na grade.

[23/12/2026] Escolha PO-1 do responsável (23/12/2026, 04:33:25 UTC): "nas duas etapas, a probabilidade de ocorrência em cada
ponto é a média ponderada de 0 e 1 das estações vizinhas com dado no dia (1 quando o dia passa de 0,5 mm), com as mesmas
vizinhas e os mesmos pesos do método do autor na precipitação. Há precipitação quando a probabilidade é maior ou igual ao limiar
da LC-1 (iv); senão, o ponto fica com 0 mm. Onde há, a quantidade é interpolada pelo método do autor na precipitação, só com as
estações que passaram de 0,5 mm naquele dia." Código pela exceção de 23/12/2026 04:55:37 UTC ("o código das escolhas que colei
hoje"). Escrito depois do teste pesquisa/sab_v2/teste_duas_etapas_d39.py (rodado antes contra o módulo vazio).

Candidatos (LC-1 (iv), l.603): limiar {0,4; 0,5; 0,6}, escolhido por dentro (VA-1, RC-1, RB-1) pelo cv_volume_d39.

Leituras declaradas (⚠; "decidido pela recomendação" onde for escolha; para a revisão):
  ⚠ "maior ou igual" com folga de 1e-12, para a conta em ponto flutuante de uma probabilidade igual ao limiar [decidido pela
    recomendação];
  ⚠ a segunda etapa usa as 5 mais próximas entre as que passaram de 0,5 mm naquele dia (a mesma regra de vizinhança, só
    nesse conjunto);
  ⚠ dia sem nenhuma vizinha com dado: sem previsão (MN-1), como na referência.
Só a biblioteca padrão, numpy e os módulos do D39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import numpy as np

import cv_volume_d39 as CV

P = 'precipitação'
LIMIARES = (0.4, 0.5, 0.6)                                                     # LC-1 (iv), D39 l.603
CHUVOSO_ACIMA_MM = 0.5                                                         # D39 l.119 ("dia chuvoso > 0,5 mm")
FOLGA = 1e-12
MÉTODO = 'ADW'                                                                 # o do autor na precipitação


def candidatos(regras, variavel):
    if variavel != P:
        raise ValueError('a ocorrência em duas etapas é só da precipitação (PO-1)')
    if regras['interpolação']['método_da_referência'][P] != MÉTODO:
        raise ValueError(f'o método do autor na precipitação mudou: era {MÉTODO}')
    return [{'variável': P, 'limiar': x} for x in LIMIARES]


def combina(probabilidade, quantidade, limiar):
    """PO-1: 0 mm onde a probabilidade fica abaixo do limiar; senão, a quantidade; NaN onde não há probabilidade."""
    out = np.where(probabilidade >= limiar - FOLGA, quantidade, 0.0)
    return np.where(np.isnan(probabilidade), np.nan, out)


class _Rede(CV._Rede):
    """As duas redes (ocorrência 0/1; quantidade só com as que passaram de 0,5 mm) e a previsão das duas juntas."""

    def __init__(self, ests, cad, series, grupo, sitio, metodo, candidatos, regras):
        super().__init__(ests, cad, series, grupo, sitio, metodo, candidatos, regras)
        chuvoso = self.tem & (self.v > CHUVOSO_ACIMA_MM)
        self.ocorre = CV._Rede(ests, cad, series, grupo, sitio, metodo, candidatos, regras)
        self.ocorre.v = np.where(chuvoso, 1.0, 0.0)
        self.molhada = CV._Rede(ests, cad, series, grupo, sitio, metodo, candidatos, regras)
        self.molhada.tem = chuvoso

    def _previsto(self, rede, i, corda, fora):
        """A previsão da rede nos dias em que a estação i tem valor (NaN sem vizinha)."""
        out = np.full(self.tem.shape[1], np.nan)
        linha, valor = rede.tem[i].copy(), rede.v[i].copy()
        rede.tem[i], rede.v[i] = self.tem[i], self.v[i]                        # a i não é vizinha dela mesma (GD-1)
        try:
            dias, (e,) = rede.erros(i, corda, fora, [{'variável': P}])
            out[dias] = e + self.v[i, dias]
        finally:
            rede.tem[i], rede.v[i] = linha, valor
        return out

    def erros(self, i, corda, fora, cands):
        prob = self._previsto(self.ocorre, i, corda, fora)
        quanto = self._previsto(self.molhada, i, corda, fora)
        dias = np.flatnonzero(self.tem[i] & ~np.isnan(prob))
        out = [combina(prob[dias], quanto[dias], c['limiar']) - self.v[i, dias] for c in cands]
        return dias, out


def validacao_cruzada(series, cadastro, dobras, variavel, nome, candidatos, regras, modo='blocos', processos=1, alvos=None):
    """A saída do cv_volume_d39.validacao_cruzada, em duas etapas."""
    if variavel != P:
        raise ValueError('a ocorrência em duas etapas é só da precipitação (PO-1)')
    return CV.validacao_cruzada(series, cadastro, dobras, variavel, nome, MÉTODO, candidatos, regras, modo, processos,
                                classe=_Rede, alvos=alvos)
