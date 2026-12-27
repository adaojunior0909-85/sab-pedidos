"""O BR-DWGD como o SAB_V2 o usa (D39): leitura, conferência de ±0,01, os degraus do vento e a evapotranspiração de referência.

[23/12/2026] Item (8) da fila de código do responsável (23/12/2026, 16h18 de Brasília): "BR-DWGD: leitura, conferência de ±0,01,
degraus do vento e evapotranspiração de referência (FAO-56), só o código." Escrito depois do teste pesquisa/sab_v2/
teste_brdwgd_d39.py (rodado antes sem o módulo). Nunca rodou no Earth Engine; rodar pede outro "pode" do responsável.

Regras (PROTOCOLO_D39_GRADE_PROPRIA.md, notas de 22 e 23/12/2026):
  - BRD-1: os valores saem do histórico 1961–2025 do SAB_V1 e, nos pixels B, da coleção do autor, com os valores lidos dela guardados
    com SHA-256; antes do uso, a igualdade do SAB_V1 com a coleção do autor é conferida nas 7 variáveis do autor, com ±0,01, fora
    dos pixels B; se algum valor passar, a rodada para e mostra. O déficit de pressão de vapor é recalculado pela FAO-56;
  - VD-1: a velocidade do vento a 2 m entrava com os 3 degraus do D38 §4.4 (Centro-Oeste 2000-10, Sul 1969-10 e Sul 2006-01), com a
    correção do D10 §7, depois da conferência; os 2 do §4.3 ficam sem correção;
    [24/12/2026, item 8 do código único] No Sul, o vento fica como o autor publica, na comparação, na evapotranspiração de referência e na entrega,
    com o aviso dos degraus de 1969 e de 2006; a versão com os 2 ajustes sai em 'leitura', só para mostrar ao lado. O do Centro-Oeste fica.
    [24/12/2026] A montagem leva o AVISO_DO_SUL à imagem mensal (montagem_v2, propriedade aviso_u2);
  - ET-1: a evapotranspiração de referência é recalculada pela FAO-56, com a mesma equação da grade própria (grade_d39.derivadas), das
    variáveis do BR-DWGD naquele pixel e dia, com o vento que é entregue.

Leituras declaradas (⚠, para a revisão; onde for escolha, "decidido pela recomendação"):
  ⚠ a correção do D10 §7 é a gravada no resultados_d10/etapa2_correcao_cv.csv (SHA-256 conferido): 12 ajustes em ln, um por mês do
    calendário, calibrados na metade das estações do sorteio de lá; valor corrigido = valor × exp(−ajuste), do mês da data em diante,
    como na correcao_cv do d10_etapa2.py; no Sul, desde 2006-01, os dois ajustes se somam (cada um foi calibrado com o outro lado da
    sua data, sem o outro ajuste);
  ⚠ classes da SAB_MASCARA_QUALIDADE: 1 (A) e 2 (B) têm BR-DWGD; 3 e 4 (C, sem BR-DWGD, preenchido com o ERA5-Land no SAB_V1) e 0
    (fora) não têm, e saem vazias, porque o valor delas no SAB_V1 não é o BR-DWGD;
  ⚠ no pixel A, valor só de um lado (SAB_V1 ou autor) não tem diferença a medir: é contado, sai vazio e não para a rodada; dia sem a
    imagem de um dos dois sai vazio e é contado à parte;
  ⚠ evapotranspiração de referência negativa vai a 0, como na grade própria;
  ⚠ a coleção do autor é decodificada como no motor V1.0 (sab_pedido._brdwgd_do_dia): escala e deslocamento de cada banda, nada
    vale onde a precipitação não tem dado, precipitação não abaixo de 0 e umidade relativa do ar de 0 a 100%; o déficit de pressão de vapor do motor (outra equação) não é usado;
  ⚠ todas as partes são lidas e conferidas antes de parar, para ele ver tudo de uma vez.
Só a biblioteca padrão, numpy e módulos do D39. O `ee` vem de quem chama (só leitura). `rodar` grava só na pasta dada.
"""
import ast
import csv
import hashlib
import io
import os
from datetime import date, timedelta

import numpy as np

import altitude_pixel_d39 as AP
import grade_d39 as GR

SAB_V1 = 'projects/clima-492922/assets/SAB_V1'
MASCARA = 'projects/clima-492922/assets/SAB_MASCARA_QUALIDADE'
BRDWGD = 'projects/ee-alexandrexavier/assets/BR-DWGD'
AUTOR = {'pr': (0.00686666, 225.0), 'Tmax': (0.00106815, 15.0), 'Tmin': (0.00106815, 15.0), 'RH': (0.39370079, -0.393701),
         'ET': (0.05118110, -0.0511811), 'Rs': (0.15708661, -0.057087), 'u2': (0.05905512, -0.059055)}        # escala, deslocamento
NOMES_V1 = {'pr': ('pr_mm', 'precipitation_mm'), 'Tmax': ('tmax_C', 'temp_max_C'), 'Tmin': ('tmin_C', 'temp_min_C'),
            'RH': ('RH', 'relative_humidity_pct'), 'ET': ('et_potencial', 'et_potential_mm'), 'Rs': ('rs', 'solar_radiation_mj_m2'),
            'u2': ('u2', 'wind_speed_m_s')}                                                                    # novo, antigo
CURTOS = {'pr': 'pr', 'tasmax': 'Tmax', 'tasmin': 'Tmin', 'hurs': 'RH', 'rsds': 'Rs'}
SEM_DADO = -32768.0                                                 # o ausente da coleção do autor
TOLERANCIA = 0.01                                                   # BRD-1
CSV_DEGRAUS = 'pesquisa/resultados_d10/etapa2_correcao_cv.csv'
SHA_DEGRAUS = '0dafde2d549623ae01ce0b65638bc126603f2490dee66d09b391257da6d10818'
DEGRAUS = (('Centro-Oeste', '2000-10'),)                              # VD-1 (D38 §4.4); [24/12/2026] no Sul, como o autor publica
SO_LEITURA = DEGRAUS + (('Sul', '1969-10'), ('Sul', '2006-01'))      # a versão com os ajustes do Sul, ao lado
# [26/12/2026] ET-1 (nota de 23/12/2026 do PROTOCOLO_D39): o aviso das fontes misturadas, levado à imagem mensal (propriedade aviso_fontes)
AVISO_DE_FONTES = ('evapotranspiração de referência e déficit de pressão de vapor: onde as fontes (grade própria e BR-DWGD) se misturam no pixel, '
                   'a conta refeita com as variáveis entregues pode não dar o valor entregue')
AVISO_DO_SUL = ('velocidade do vento a 2 m do BR-DWGD no Sul: como o autor publica, com degraus na série em outubro de 1969 e em janeiro de 2006 '
                '(não são do clima; atenção a tendências)')
LISTA_MAXIMA = 1000                                                 # diferenças listadas por variável e parte; a contagem é sempre a inteira
REGIOES = ('Norte', 'Nordeste', 'Centro-Oeste', 'Sudeste', 'Sul')
COLUNAS = ('variável', 'comparados', 'diferentes', 'maior_diferença', 'só_no_SAB_V1', 'só_no_autor', 'pixels_B_sem_valor')
COLUNAS_DIF = ('variável', 'dia', 'linha', 'coluna', 'SAB_V1', 'autor', 'diferença')


# ------------------------------------------------------------------------------------------------ vento
def degraus(quais=DEGRAUS):
    """[{'região', 'desde': (ano, mês), 'ajuste': {mês do calendário: ln}}] dos degraus `quais`, do arquivo do D10 conferido pelo SHA-256."""
    cam = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', CSV_DEGRAUS)
    with open(cam, 'rb') as f:
        dados = f.read()
    achado = hashlib.sha256(dados).hexdigest()
    if achado != SHA_DEGRAUS:
        raise ValueError(f'{CSV_DEGRAUS}: SHA-256 {achado}, esperado {SHA_DEGRAUS}')
    linhas = {(r['regiao'], r['data']): r for r in csv.DictReader(io.StringIO(dados.decode('utf-8'))) if r['var'] == 'u2'}
    out = []
    for reg, data in quais:
        aj = {int(k): float(v) for k, v in ast.literal_eval(linhas[(reg, data)]['ajuste_por_mes']).items()}
        if sorted(aj) != list(range(1, 13)):
            raise ValueError(f'degrau do vento {reg} {data}: ajuste sem os 12 meses')
        out.append({'região': reg, 'desde': (int(data[:4]), int(data[5:])), 'ajuste': aj})
    return out


def vento_com_degraus(u2, dias, regiao, quais=DEGRAUS):
    """u2 (dias × pixels) com a correção dos degraus `quais`; `regiao` é a de cada pixel."""
    ruins = sorted({str(r) for r in regiao if r not in REGIOES})
    if ruins:
        raise ValueError(f'degraus do vento: região desconhecida: {ruins}')
    out, regiao = np.array(u2, float), np.asarray(regiao, object)
    for d in degraus(quais):
        nela = regiao == d['região']
        for t, dia in enumerate(dias):
            if (dia.year, dia.month) >= d['desde']:
                out[t, nela] *= np.exp(-d['ajuste'][dia.month])
    return out


# ------------------------------------------------------------------------------------------------ Earth Engine (só leitura)
class FonteBR:
    """Lê, na grade do D39, a máscara de qualidade, o SAB_V1 e a coleção do autor de um dia."""

    def __init__(self, ee, regras):
        self.ee, self.rp, self.afim, self.conferidas = ee, regras['pixel'], AP.afim(regras), set()

    def _pixels(self, imagem, vazio, colecao):
        if colecao not in self.conferidas:                          # a grade do SAB é a de 452 × 391, e a do autor, a mesma
            t = [float(x) for x in imagem.projection().getInfo()['transform']]
            p = self.afim[0]
            passos = [(t[2] - self.afim[2]) / p, (t[5] - self.afim[5]) / p]
            if abs(t[0] - p) > 1e-9 or abs(t[4] + p) > 1e-9 or any(abs(x - round(x)) > 1e-3 for x in passos):
                raise ValueError(f'{colecao}: grade diferente da do SAB: {t}')
            self.conferidas.add(colecao)
        a = self.afim
        r = self.ee.data.computePixels({
            'expression': imagem.toFloat().unmask(vazio, False), 'fileFormat': 'NUMPY_NDARRAY',
            'grid': {'dimensions': {'width': int(self.rp['colunas']), 'height': int(self.rp['linhas'])}, 'crsCode': 'EPSG:4326',
                     'affineTransform': {'scaleX': a[0], 'shearX': 0, 'translateX': a[2], 'shearY': 0, 'scaleY': a[4],
                                         'translateY': a[5]}}})
        return {b: np.asarray(r[b], float) for b in r.dtype.names}

    def classe(self):
        v = self._pixels(self.ee.Image(MASCARA).select('classe'), 0, MASCARA)['classe']
        ruins = sorted(set(np.unique(v).tolist()) - {0.0, 1.0, 2.0, 3.0, 4.0})
        if ruins:
            raise ValueError(f'SAB_MASCARA_QUALIDADE: classe desconhecida: {ruins}')
        return v.astype(np.int8)

    def _imagem(self, colecao, dia):
        c = self.ee.ImageCollection(colecao).filterDate(dia.isoformat(), (dia + timedelta(days=1)).isoformat())
        n = c.size().getInfo()
        if n > 1:
            raise ValueError(f'{colecao}: {n} imagens em {dia}')
        return c.first() if n else None

    def sab_v1(self, dia):
        """{variável do autor: grade} do SAB_V1, com os nomes de banda novos ou antigos, ou None sem a imagem."""
        img = self._imagem(SAB_V1, dia)
        if img is None:
            return None
        lido = self._pixels(img.select([f'{a}|{b}' if a != b else a for a, b in NOMES_V1.values()]), SEM_DADO, SAB_V1)
        out = {}
        for v, nomes in NOMES_V1.items():
            x = lido[next(n for n in nomes if n in lido)]
            out[v] = np.where(x == SEM_DADO, np.nan, x)
        return out

    def autor(self, dia):
        """{variável: grade} da coleção do autor, decodificada, ou None sem a imagem."""
        img = self._imagem(BRDWGD, dia)
        if img is None:
            return None
        lido = self._pixels(img.select(list(AUTOR)), SEM_DADO, BRDWGD)
        out = {}
        sem = lido['pr'] == SEM_DADO                                # como no motor: sem a precipitação, nenhuma das 7 vale
        for v, (escala, desloc) in AUTOR.items():
            out[v] = np.where(sem | (lido[v] == SEM_DADO), np.nan, lido[v] * escala + desloc)
        out['pr'] = np.where(out['pr'] < 0, 0.0, out['pr'])
        out['RH'] = np.clip(out['RH'], 0.0, 100.0)
        return out


# ------------------------------------------------------------------------------------------------ a conta
def ler_dias(pixels, dias, fonte, altitude, regiao, regras):
    """O BR-DWGD do SAB_V2 nos `pixels` [(linha, coluna)] e `dias`: {'valores': {nome curto: dias × pixels, float32}, 'conferência' (uma
    linha por variável do autor), 'leitura' (o vento e a evapotranspiração de referência com os ajustes do Sul), 'diferenças' (cada valor fora de ±0,01), 'autor_nos_B' (os valores lidos do autor), 'dias_sem_imagem'}."""
    pix = np.asarray(pixels, int).reshape(-1, 2)
    li, co = pix[:, 0], pix[:, 1]
    alt = np.asarray(altitude, float)[li, co]
    if np.isnan(alt).any():
        raise ValueError(f'BR-DWGD: {int(np.isnan(alt).sum())} pixels sem altitude (RP-1), para a FAO-56')
    lat = GR.centros(pix, regras)[0]
    reg = np.asarray(regiao, object)[li, co]
    classe = fonte.classe()[li, co]
    a, b = classe == 1, classe == 2
    forma = (len(dias), len(pix))
    lido = {v: np.full(forma, np.nan) for v in AUTOR}
    dos_b = {v: np.full((len(dias), int(b.sum())), np.nan, np.float32) for v in AUTOR}
    conta = {v: dict(zip(COLUNAS, (v, 0, 0, 0.0, 0, 0, 0))) for v in AUTOR}
    diferencas, faltam = [], {'SAB_V1': 0, 'BR-DWGD': 0}
    for t, dia in enumerate(dias):
        v1, autor = fonte.sab_v1(dia), fonte.autor(dia)
        faltam['SAB_V1'] += v1 is None
        faltam['BR-DWGD'] += autor is None
        for v in AUTOR:
            x = np.full(len(pix), np.nan) if v1 is None else v1[v][li, co]
            y = np.full(len(pix), np.nan) if autor is None else autor[v][li, co]
            dos_b[v][t] = y[b]
            tem_x, tem_y = ~np.isnan(x), ~np.isnan(y)
            c = conta[v]
            c['pixels_B_sem_valor'] += int((b & ~tem_y).sum())
            if v1 is not None and autor is not None:                # o dia sem imagem é contado à parte
                c['só_no_SAB_V1'] += int((a & tem_x & ~tem_y).sum())
                c['só_no_autor'] += int((a & tem_y & ~tem_x).sum())
            dois = a & tem_x & tem_y
            dif = np.where(dois, x - y, 0.0)
            c['comparados'] += int(dois.sum())
            c['maior_diferença'] = max(c['maior_diferença'], float(np.abs(dif).max(initial=0.0)))
            fora = np.flatnonzero(np.abs(dif) > TOLERANCIA + 1e-9)
            fora, resto = fora[:max(LISTA_MAXIMA - c['diferentes'], 0)], len(fora)
            c['diferentes'] += resto
            diferencas += [dict(zip(COLUNAS_DIF, (v, dia.isoformat(), int(li[i]), int(co[i]), float(x[i]), float(y[i]), float(dif[i]))))
                           for i in fora]
            lido[v][t] = np.where(dois, x, np.where(b, y, np.nan))
    valores = {k: lido[v] for k, v in CURTOS.items()}
    valores['u2'] = vento_com_degraus(lido['u2'], dias, reg)                                                  # depois da conferência
    leitura = {'u2': vento_com_degraus(lido['u2'], dias, reg, SO_LEITURA), 'eto': np.full(forma, np.nan)}
    valores['vpd'], valores['eto'] = np.full(forma, np.nan), np.full(forma, np.nan)
    for t, dia in enumerate(dias):
        vpd, eto = GR.derivadas(valores['tasmax'][t], valores['tasmin'][t], valores['hurs'][t], valores['u2'][t], valores['rsds'][t],
                                lat, alt, dia.timetuple().tm_yday)
        valores['vpd'][t], valores['eto'][t] = vpd, np.where(eto < 0, 0.0, eto)
        _vpd, eto = GR.derivadas(valores['tasmax'][t], valores['tasmin'][t], valores['hurs'][t], leitura['u2'][t], valores['rsds'][t],
                                 lat, alt, dia.timetuple().tm_yday)
        leitura['eto'][t] = np.where(eto < 0, 0.0, eto)
    return {'valores': {k: valores[k].astype(np.float32) for k in ('pr', 'tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'vpd', 'eto')},
            'leitura': {k: v.astype(np.float32) for k, v in leitura.items()}, 'conferência': list(conta.values()), 'diferenças': diferencas, 'dias_sem_imagem': faltam,
            'autor_nos_B': dict(dos_b, pixels=[tuple(p) for p in pix[b].tolist()])}


def anos():
    """Os 65 períodos de um ano, de 1961 a 2025."""
    return [(date(a, 1, 1), date(a, 12, 31)) for a in range(1961, 2026)]


class SóOsAnos:
    """[27/12/2026] No lugar da FonteBR, na rodada final em etapas. Com `preparar`, a rodar guarda a parte ENTRADA_DOS_ANOS (pixels, altitude e região) e para antes de
    ler; sem ele, os anos têm de vir prontos de outros trabalhos (le_anos): o que faltar para a rodada, sem ler nada."""
    def __init__(self, preparar=False):
        self.preparar = preparar

    def classe(self):
        raise ValueError('BR-DWGD: falta um ano que devia ter vindo pronto de outro trabalho')


ENTRADA_DOS_ANOS = 'P11 entrada'
SÓ_PREPARADO = 'BR-DWGD só preparado: os anos são lidos em outros trabalhos'


def _um_periodo(k, ini, fim, pixels, fonte, altitude, regiao, regras, pasta, parte, chave, uso):
    dias = [ini + timedelta(days=i) for i in range((fim - ini).days + 1)]
    return parte(pasta, f'P11 BR-DWGD {uso} {ini} a {fim}', chave(k, str(ini), str(fim)), lambda: ler_dias(pixels, dias, fonte, altitude, regiao, regras))


def le_anos(e, quais, fonte, pasta, parte, chave):
    """Lê e guarda os anos de `quais`, com a entrada `e` que a rodar deixou (ENTRADA_DOS_ANOS): as mesmas partes, com as mesmas chaves."""
    for ini, fim in anos():
        if ini.year in quais:
            _um_periodo(e['chave'], ini, fim, e['pixels'], fonte, e['altitude'], e['região'], e['regras'], pasta, parte, chave, 'quadro')


def rodar(pixels, fonte, altitude, regiao, regras, pasta, parte, chave, periodos=None, uso='quadro'):
    """{'dias', 'valores': {nome curto: dias × pixels}, 'leitura': idem, 'conferência', 'dias_sem_imagem'}, uma parte guardada por período [(início, fim)] (sem
    dizer, por ano). `parte` e `chave`: as do programa. ValueError, depois de ler tudo, se algum valor passar de ±0,01.
    `uso`: 'quadro' (os pixels das estações) ou 'montagem' (os que recebem o BR-DWGD); separa as partes e os CSV dos dois."""
    periodos = anos() if periodos is None else list(periodos)
    if any(not date(1961, 1, 1) <= x <= y <= date(2025, 12, 31) for x, y in periodos):
        raise ValueError('BR-DWGD: período fora de 1961–2025')
    pixels = [(int(x), int(y)) for x, y in pixels]
    li, co = np.array(pixels, int).reshape(-1, 2).T
    k = chave('P11', uso, pixels, np.asarray(altitude, float)[li, co], np.asarray(regiao, object)[li, co], regras['pixel'])
    if getattr(fonte, 'preparar', False):
        parte(pasta, ENTRADA_DOS_ANOS, chave('P11 entrada', k), lambda: {'chave': k, 'pixels': pixels, 'altitude': np.asarray(altitude, float),
                                                                         'região': np.asarray(regiao, object), 'regras': regras})
        raise ValueError(SÓ_PREPARADO)
    feitos, dias = [], [ini + timedelta(days=i) for ini, fim in periodos for i in range((fim - ini).days + 1)]
    valores, leitura, t = {}, {}, 0
    for ini, fim in periodos:
        os_dias = dias[t:t + (fim - ini).days + 1]
        f = _um_periodo(k, ini, fim, pixels, fonte, altitude, regiao, regras, pasta, parte, chave, uso)
        for onde, x in ((valores, f['valores']), (leitura, f['leitura'])):                    # direto no lugar: um período de cada vez na memória
            for c, v in x.items():
                onde.setdefault(c, np.empty((len(dias), len(pixels)), v.dtype))[t:t + len(os_dias)] = v
        t += len(os_dias)
        feitos.append({x: f[x] for x in ('conferência', 'diferenças', 'dias_sem_imagem')})
    tabela = []
    for i, v in enumerate(AUTOR):
        linhas = [f['conferência'][i] for f in feitos]
        tabela.append({'variável': v, 'maior_diferença': max(x['maior_diferença'] for x in linhas),
                       **{c: sum(x[c] for x in linhas) for c in COLUNAS if c not in ('variável', 'maior_diferença')}})
    diferencas = [x for f in feitos for x in f['diferenças']]
    for nome, colunas, linhas in ((f'CONFERENCIA_BRDWGD_{uso}.csv', COLUNAS, tabela),
                                  (f'DIFERENCAS_BRDWGD_{uso}.csv', COLUNAS_DIF, diferencas)):
        with open(os.path.join(pasta, nome), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, colunas, lineterminator='\n')
            w.writeheader()
            w.writerows(linhas)
    diferentes = sum(x['diferentes'] for x in tabela)
    if diferentes:
        raise ValueError(f'BRD-1: {diferentes} valores do SAB_V1 diferem do BR-DWGD do autor em mais de ±0,01 fora dos pixels B; a '
                         f'lista está em DIFERENCAS_BRDWGD_{uso}.csv')
    return {'dias': dias, 'valores': valores, 'leitura': leitura,
            'conferência': tabela, 'dias_sem_imagem': {c: sum(f['dias_sem_imagem'][c] for f in feitos) for c in ('SAB_V1', 'BR-DWGD')}}
