"""Valor do ERA5-Land e do CHIRPS no ponto (LP-1): interpolação bilinear e contas do ERA5-Land, para as covariáveis do D39.

[23/12/2026] Escolha LP-1 do responsável (23/12/2026, 04:33:25 UTC): "o ERA5-Land é o bruto, sem a calibração do SAB. O
ERA5-Land e o CHIRPS são lidos por interpolação bilinear, em todas as variáveis [...] Vale igual na estação (na sua coordenada)
e no ponto da grade (o centro do pixel de 0,1° do SAB, PQ-1). Contas do ERA5-Land, como no motor V1.7 antes da calibração, salvo
a umidade relativa do ar: precipitação em metros × 1000; temperaturas em K − 273,15; radiação solar em J m⁻² ÷ 1.000.000, com o
valor 0 tratado como sem dado; velocidade do vento a 2 m = raiz da soma dos quadrados das duas componentes médias do dia a 10 m
× 0,748, calculada em cada ponto do ERA5-Land antes da bilinear; umidade relativa do ar = 100 × e°(Td) ÷ e°(T), com a e°(T) da
FAO-56 [...] e a temperatura do ar (T) e a do ponto de orvalho (Td) médias do dia já interpoladas, limitada a 0–100%. Onde
faltar valor em algum dos quatro pontos vizinhos, vale a média dos que têm valor, com os pesos da bilinear refeitos para somar
1; sem nenhum, vale o ponto do produto com valor mais próximo, com a distância registrada. A posição dos pontos dos dois
produtos é conferida no Earth Engine antes da primeira leitura; se não for a esperada (ERA5-Land em múltiplos de 0,1°; bordas do
CHIRPS em múltiplos de 0,05°), a rodada para e me mostra." Código pela exceção de 23/12/2026 04:55:37 UTC. Escrito depois do
teste pesquisa/sab_v2/teste_pontos_d39.py (rodado antes contra o módulo vazio).

`brutos` são as bandas do dia numa grade do produto, linha 0 ao norte, na unidade do produto: 'pr' (soma das 24 horas da
janela, m; JD-1), 't2m_max', 't2m_min', 't2m', 'td2m' (K), 'rs' (J m⁻²), 'u10', 'v10' (m s⁻¹); `grade` = {'lat0', 'lon0' (centro
do ponto [0, 0]), 'passo'}. Banda ausente (dia sem o produto): a variável não sai.

[23/12/2026] Escolha JD-1 (23/12/2026, 04:33:25 UTC): "na precipitação do dia D (de 10 UTC de D−1 a 10 UTC de D), o ERA5-Land
é a soma das 24 horas dessa mesma janela [...] as imagens de 11:00 UTC de D−1 até 10:00 UTC de D, inclusive. Soma negativa vira
zero depois de somar as 24 horas; faltando alguma hora, o dia fica sem ERA5-Land. O CHIRPS é o do dia D−1, com D de 02/01/1981
até a data da última imagem da PS-1. [...] Dia sem o produto fica sem a covariável, nunca preenchido com outro dia, e é contado
no relatório." `horas_da_janela`, `soma_precipitacao` e `dia_do_chirps` são essas regras; quem pede as imagens ao Earth Engine é
o leitor (ainda sem código), que conta os dias sem produto.

Leituras declaradas (⚠), "decidido pela recomendação" (exceção de 23/12), para o responsável rever:
  (1) ponto fora da área lida do produto é erro (não se completa com um de fora; o leitor lê com folga);
  (2) no ponto exato do produto sem valor, os outros três pesam zero e vale o mais próximo com valor;
  (3) a soma negativa da precipitação vira zero antes da bilinear (JD-1);
  (4) "D [...] até a data da última imagem" é D ≤ essa data (D seguinte fica sem CHIRPS, mesmo com a imagem de D−1);
  (5) radiação solar negativa é sem dado, como o 0 (como o motor V1.7);
  (6) no empate de distância do "mais próximo" não há regra fixa;
  (7) não há distância máxima para o "mais próximo"; a distância sai na resposta, e o leitor a registra e relata.
⚠ `confere_posicao` olha o passo e a origem, não os dois termos de inclinação da transformação.
Falta o leitor do Earth Engine (sem código): coleções e bandas certas, conferir a posição antes da primeira leitura, "sem dado"
do CHIRPS virar NaN, data da última imagem (PS-1), área com folga, contar dias sem produto e registrar as distâncias.
Só numpy, scipy (cKDTree) e o limites_d39. Sem Earth Engine, sem rede, sem gravar nada. A entrada não muda.
"""
import math
from datetime import date, datetime, time, timedelta

import numpy as np
from scipy.spatial import cKDTree

P, TX, TN = 'precipitação', 'temperatura máxima do ar', 'temperatura mínima do ar'
UR, VT, RS = 'umidade relativa do ar', 'velocidade do vento a 2 m', 'radiação solar'
FATOR_VENTO = 0.748                                   # 10 m → 2 m, como o motor V1.7 (LP-1)
POSIÇÃO = {'ERA5-Land': (0.1, 'centro'), 'CHIRPS': (0.05, 'borda')}


def confere_posicao(transform, produto):
    """A transformação [passo, 0, oeste, 0, −passo, norte] do produto no Earth Engine é a esperada; senão, para."""
    passo, onde = POSIÇÃO[produto]
    sx, _, x0, _, sy, y0 = [float(v) for v in transform]
    erro = ValueError(f'{produto}: posição dos pontos diferente da esperada (LP-1): {transform}; a rodada para')
    if abs(sx - passo) > 1e-9 or abs(sy + passo) > 1e-9:
        raise erro
    deslocamento = passo / 2 if onde == 'centro' else 0.0
    for origem, sinal in ((x0, 1), (y0, -1)):
        q = (origem + sinal * deslocamento) / passo
        if abs(q - round(q)) > 1e-6:
            raise erro


def horas_da_janela(dia):
    """As 24 horas (UTC) das imagens horárias da precipitação do dia: 11 UTC de D−1 a 10 UTC de D."""
    primeira = datetime.combine(dia - timedelta(days=1), time(11))
    return [primeira + timedelta(hours=i) for i in range(24)]


def soma_precipitacao(imagens, dia):
    """(soma em m das 24 horas da janela, horas que faltam); com alguma faltando, a soma é None. `imagens` {hora: grade}."""
    horas = horas_da_janela(dia)
    faltam = sum(h not in imagens for h in horas)
    if faltam:
        return None, faltam
    soma = np.sum([np.asarray(imagens[h], float) for h in horas], axis=0)
    return np.where(soma < 0, 0.0, soma), 0


def dia_do_chirps(dia, ultima_imagem):
    """O dia da imagem do CHIRPS para o dia D (D−1), ou None fora de 02/01/1981 a `ultima_imagem` (PS-1)."""
    if not date(1981, 1, 2) <= dia <= ultima_imagem:
        return None
    return dia - timedelta(days=1)


def _xyz(lat, lon):
    la, lo = np.radians(lat), np.radians(lon)
    return np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)], axis=-1)


def bilinear(campo, grade, lat, lon, raio):
    """(valor em cada ponto, distância em km quando veio do ponto com valor mais próximo; 0 pela bilinear)."""
    campo = np.asarray(campo, float)
    lat, lon = np.asarray(lat, float), np.asarray(lon, float)
    nl, nc = campo.shape
    i = (grade['lat0'] - lat) / grade['passo']
    j = (lon - grade['lon0']) / grade['passo']
    if ((i < -1e-6) | (i > nl - 1 + 1e-6) | (j < -1e-6) | (j > nc - 1 + 1e-6)).any():
        raise ValueError('ponto fora da área lida do produto')
    i0 = np.clip(np.floor(i + 1e-9).astype(int), 0, max(nl - 2, 0))
    j0 = np.clip(np.floor(j + 1e-9).astype(int), 0, max(nc - 2, 0))
    di, dj = np.clip(i - i0, 0, 1), np.clip(j - j0, 0, 1)
    soma, peso = np.zeros(len(lat)), np.zeros(len(lat))
    for a, b, w in ((0, 0, (1 - di) * (1 - dj)), (0, 1, (1 - di) * dj), (1, 0, di * (1 - dj)), (1, 1, di * dj)):
        v = campo[np.minimum(i0 + a, nl - 1), np.minimum(j0 + b, nc - 1)]
        ha = ~np.isnan(v)
        soma += np.where(ha, w * np.where(ha, v, 0.0), 0.0)
        peso += np.where(ha, w, 0.0)
    tem = peso > 1e-9
    out = np.where(tem, soma / np.where(tem, peso, 1.0), np.nan)
    dist = np.where(tem, 0.0, np.nan)
    falta = np.flatnonzero(~tem)
    if len(falta):
        li, co = np.nonzero(~np.isnan(campo))
        if len(li):
            vla, vlo = grade['lat0'] - li * grade['passo'], grade['lon0'] + co * grade['passo']
            _d, k = cKDTree(_xyz(vla, vlo)).query(_xyz(lat[falta], lon[falta]))
            out[falta] = campo[li[k], co[k]]
            p1, p2 = np.radians(lat[falta]), np.radians(vla[k])
            h = (np.sin((p2 - p1) / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(np.radians(vlo[k] - lon[falta]) / 2) ** 2)
            dist[falta] = 2 * raio * np.arcsin(np.minimum(1.0, np.sqrt(h)))
    return out, dist


def _es(t):
    return 0.6108 * np.exp(17.27 * t / (t + 237.3))


def era5_no_ponto(brutos, grade, lat, lon, raio):
    """({variável: valores nos pontos}, {variável: distâncias}) das covariáveis do ERA5-Land de um dia."""
    b = {k: np.asarray(v, float) for k, v in brutos.items()}
    campos = {}
    if 'pr' in b:
        campos[P] = np.where(b['pr'] < 0, 0.0, b['pr']) * 1000.0
    if 't2m_max' in b:
        campos[TX] = b['t2m_max'] - 273.15
    if 't2m_min' in b:
        campos[TN] = b['t2m_min'] - 273.15
    if 'rs' in b:
        rs = b['rs'] / 1e6
        campos[RS] = np.where(rs > 0, rs, np.nan)
    if 'u10' in b and 'v10' in b:
        campos[VT] = np.hypot(b['u10'], b['v10']) * FATOR_VENTO
    valores, dist = {}, {}
    for var, campo in campos.items():
        valores[var], dist[var] = bilinear(campo, grade, lat, lon, raio)
    if 't2m' in b and 'td2m' in b:
        t, d1 = bilinear(b['t2m'] - 273.15, grade, lat, lon, raio)
        td, d2 = bilinear(b['td2m'] - 273.15, grade, lat, lon, raio)
        valores[UR] = np.clip(100.0 * _es(td) / _es(t), 0.0, 100.0)
        dist[UR] = np.fmax(d1, d2)
    return valores, dist
