"""Montagem do SAB_V2 de 1961–2025 em memória: campos diários em ponto flutuante → imagem diária SAB_V2_AAAA_MM_DD
(16 bandas, inteiro de 16 bits com escala) → imagem mensal SAB_V2_AAAA_MM (juntar_mes_v2.juntar_mes).

[21/12/2026] Item (5) da autorização do responsável de 21/12/2026 21:46:23 UTC: "Script que monta o SAB_V2 de 1961–2025
com as 16 bandas e os nomes já decididos, rodando só com dados sintéticos; registro e diário". Escrito depois do teste
pesquisa/sab_v2/teste_montagem_v2.py (6 casos, rodado antes contra as funções vazias).

Fontes (registro/SAB_V2_DECISOES.md e os módulos já commitados):
  - TABELA de pesquisa/sab_v2/decodificacao_v2.py (contrato de 14/12 e interface de 15/12): as 16 bandas, os tipos, as
    escalas, os deslocamentos, as unidades e os ausentes reservados; nomes curtos do registro/PADRAO_NOMES_SAB_V2.md;
  - forma das imagens (15/12 e 16/12): diária SAB_V2_AAAA_MM_DD e mensal SAB_V2_AAAA_MM com bandas <curto>_AAAAMMDD
    (496 bandas couberam, TESTE_BANDAS_496.md); FD-1 (fonte e versao na diária; valores do D37 l.176); CI-1 e PP-2 na
    junção do mês, por juntar_mes_v2.juntar_mes, sem recodificar;
  - codificação (ESCALA_INTEIRO.md §1, passos 1 a 3; contrato de 14/12, item 6): inteiro = arredondado((valor −
    deslocamento) ÷ escala), NaN = ausente reservado;
  - VB-1 (15/12): se algum pixel passar do máximo da banda, a gravação para (ErroMontagem);
  - FD-1 e a R1 de 21/12 (c34a0fd): as 8 bandas da grade do D39 e as 8 de solo, água e superfície do ERA5-Land
    calibrado vêm de duas fontes separadas; primeira gravação só de 1961–2025 (decisão de 21/12, 1065e27).

Leituras declaradas (⚠, para a revisão do decisor-sab; nenhuma muda número, margem ou classe):
  ⚠ quais 8 bandas são da grade: pr, tasmax, tasmin, hurs, u2, rsds, vpd e eto (as variáveis do ar e a precipitação, que
    a grade do D39 calcula); as outras 8 da TABELA são as de solo, água e superfície.
  ⚠ arredondamento: metade para longe do zero; o ESCALA_INTEIRO.md l.23 diz só round(), e o desempate no Earth Engine
    não foi conferido (ESCALA l.311).
  ⚠ [21/12/2026, depois da 1ª revisão] só NaN é ausência; +inf e −inf param a montagem pela VB-1.
  ⚠ VB-1 fala da precipitação; aqui vale para as 16 bandas: valor fora da faixa do tipo (sem o ausente reservado) para
    a montagem, sem grampear (o ESCALA §6 propunha grampear e contar, com a contagem devendo ser 0).
  ⚠ a fonte de cada dia e a versão vêm de quem chama (fonte_do_dia, versao); esta função só confere a fonte na lista do
    D37 l.176. A versão e o system:time_start não estão decididos.
  ⚠ a forma da grade vem de quem chama (452 × 391 na gravação, Emenda da resolução, l.327-328); o teste usa 2 × 3.
  ⚠ não grava no Earth Engine [e, desde 24/12/2026, só cria o CSV das contagens, abaixo]: o adaptador do Earth Engine, a gravação, a cópia BK-2 e apagar as
    diárias têm "pode" próprio.
[24/12/2026] Mínima maior que a máxima (item 9 do código único do responsável, 24/12/2026 11:49:25 UTC): as duas trocam de lugar,
com contagem, quando ao menos uma das duas vier da grade própria; onde as duas forem do BR-DWGD, fica como está, só com
contagem. Quem chama diz, por dia, de onde vem cada pixel (`propria`); se houver o caso e faltar a fonte ou onde contar, a
montagem para. O déficit de pressão de vapor e a evapotranspiração de referência não mudam: a FAO-56 usa as duas de forma simétrica.
[24/12/2026] Aviso do vento no Sul (nº 407): quem chama diz, em `u2_do_brdwgd_no_sul` (True ou False, sem padrão), se o V2 leva no Sul a
velocidade do vento a 2 m do BR-DWGD; com True, a imagem mensal leva a propriedade aviso_u2 = AVISO_DO_SUL.
  ⚠ leituras declaradas: o aviso vai em todos os meses, porque fala de degraus da série inteira; vai na mensal, e não na diária;
    quem sabe de que fonte veio o vento no Sul é quem chama (o quadro final), e esta função não confere isso.
[26/12/2026] Aviso das fontes misturadas (ET-1): quem chama diz, em `fontes_misturadas` (True ou False, sem padrão), se algum pixel
tem a evapotranspiração de referência ou o déficit de pressão de vapor de fonte diferente das variáveis da conta; com True, a imagem
mensal leva a propriedade aviso_fontes = AVISO_DE_FONTES.
  ⚠ leituras declaradas: o déficit de pressão de vapor entra junto, mais amplo que a letra da ET-1, porque a BRD-1 o recalcula das
    variáveis do BR-DWGD; como o do Sul, vai em todos os meses, também nos de período sem mistura.
[24/12/2026] A contagem da mínima maior que a máxima fica num arquivo (`caminho_contagens`, obrigatório), uma linha por mês; montar o
mesmo mês de novo troca a linha, sem somar. O arquivo é o único que esta função grava.
  ⚠ a % é sobre os pixels-dia com as duas temperaturas do ar; a contagem só é escrita se o mês montar.
  ⚠ não conta o que a grade própria já trocou antes da montagem (grade_d39): isso está no GRADE_CONTAGENS.csv, e os dois são mostrados juntos;
  ⚠ um arquivo por processo: dois processos escrevendo no mesmo CSV perdem linhas.
[25/12/2026] Fora da máscara do Brasil do D39 as 16 bandas saem vazias (item 7 do bloco do responsável): quem chama passa `mascara`
(obrigatória, sem padrão; True = pixel do Brasil, a do mascara_d39), e o que está fora vira NaN antes da contagem e da codificação.
[27/12/2026] Déficit de pressão de vapor (nota datada no PROTOCOLO_D38): além do limite físico, onde ele, as duas temperaturas do ar e a
umidade relativa do ar vêm da mesma fonte, tem de ser o da FAO-56 com essas bandas; `propria` (obrigatória) traz a fonte de cada uma das quatro.
Biblioteca padrão e numpy. Sem Earth Engine, sem rede, sem gravar nada no Earth Engine. As funções não mudam a entrada.
"""
import calendar
import csv
import os
from datetime import date

import numpy as np

import grade_d39 as GR
from brdwgd_d39 import AVISO_DE_FONTES, AVISO_DO_SUL
from decodificacao_v2 import CODIFICACAO, TABELA, Imagem
from juntar_mes_v2 import VALORES_FONTE, ErroJuntar, juntar_mes

__all__ = ['ErroMontagem', 'BANDAS_GRADE', 'BANDAS_ERA5', 'codificar_dia', 'montar_mes']

ANO_INICIAL, ANO_FINAL = 1961, 2025
BANDAS_GRADE = ('pr', 'tasmax', 'tasmin', 'hurs', 'u2', 'rsds', 'vpd', 'eto')
BANDAS_ERA5 = tuple(c for c in TABELA if c not in BANDAS_GRADE)
COLUNAS_CONTAGEM = ('ano', 'mês', 'pixels_dia', 'trocados', 'trocados_%', 'do_BR_DWGD', 'do_BR_DWGD_%')


class ErroMontagem(Exception):
    """Recusa da montagem: entrada fora do contrato ou valor que não cabe na banda (VB-1)."""


def _confere_ano(ano):
    if not ANO_INICIAL <= ano <= ANO_FINAL:
        raise ErroMontagem(f'ano {ano}: a primeira gravação do SAB_V2 cobre só {ANO_INICIAL}–{ANO_FINAL}')


def _arredonda(x):
    return np.sign(x) * np.floor(np.abs(x) + 0.5)


def codificar_dia(campos, data, fonte, versao, forma):
    """campos {curto: matriz float da forma `forma`, NaN = sem dado} → Imagem diária SAB_V2_AAAA_MM_DD."""
    _confere_ano(data.year)
    if fonte not in VALORES_FONTE:
        raise ErroMontagem(f'fonte {fonte!r} fora de {VALORES_FONTE} (D37 l.176)')
    if not isinstance(versao, str) or not versao.strip():
        raise ErroMontagem('versao vazia ou não é texto')
    falta, sobra = sorted(set(TABELA) - set(campos)), sorted(set(campos) - set(TABELA))
    if falta or sobra:
        raise ErroMontagem(f'bandas: faltam {falta}, sobram {sobra} (as 16 da TABELA)')
    data_txt = f'{data.year:04d}{data.month:02d}{data.day:02d}'
    props = {'codificacao': CODIFICACAO, 'fonte': fonte, 'versao': versao}
    bandas, fora = {}, []
    for c, t in TABELA.items():
        v = np.array(campos[c], dtype=np.float64, copy=True)
        if v.shape != tuple(forma):
            raise ErroMontagem(f'{c}: forma {v.shape}, esperado {tuple(forma)}')
        sem = np.isnan(v)                       # [21/12/2026, 1ª revisão] só NaN é ausência; ±inf cai na VB-1
        with np.errstate(invalid='ignore'):
            q = _arredonda((np.where(sem, 0.0, v) - t['desloc']) / t['escala'])
        lim = np.iinfo(t['tipo'])
        lo = lim.min + 1 if t['ausente'] == lim.min else lim.min          # o ausente reservado não é valor
        hi = lim.max - 1 if t['ausente'] == lim.max else lim.max
        ruim = ~sem & ((q < lo) | (q > hi))
        if ruim.any():
            fora.append(f'{c}: {int(ruim.sum())} pixel(s) fora de {lo * t["escala"] + t["desloc"]:g} a '
                        f'{hi * t["escala"] + t["desloc"]:g} {t["units"]} (extremos {np.min(v[ruim]):g} e '
                        f'{np.max(v[ruim]):g})')
            continue
        q = np.where(sem, t['ausente'], q).astype(t['tipo'])
        bandas[f'{c}_{data_txt}'] = (t['tipo'], np.ma.MaskedArray(q, mask=sem))
        props[f'escala_{c}'], props[f'desloc_{c}'], props[f'units_{c}'] = t['escala'], t['desloc'], t['units']
    if fora:
        raise ErroMontagem(f'VB-1: a gravação para em {data.isoformat()}: ' + '; '.join(fora))
    return Imagem(id=f'SAB_V2_{data.year:04d}_{data.month:02d}_{data.day:02d}', props=props, bandas=bandas)


def _minima_maior(g, d, propria, contagens):
    """`g` com a máxima e a mínima trocadas onde a mínima é maior e ao menos uma das duas é da grade própria; soma em
    `contagens` os pixels-dia trocados e os que ficam (as duas do BR-DWGD)."""
    x, n = (np.asarray(g[v], np.float64) for v in ('tasmax', 'tasmin'))
    with np.errstate(invalid='ignore'):
        invertida = n > x
    if not invertida.any():
        return g
    if propria is None:
        raise ErroMontagem(f'{d}: {int(invertida.sum())} pixel(s) com a mínima maior que a máxima, sem a fonte de cada pixel (propria)')
    de = propria(d)
    nossa = np.asarray(de['tasmax'], bool) | np.asarray(de['tasmin'], bool)
    if nossa.shape != x.shape:
        raise ErroMontagem(f'{d}: propria com a forma {nossa.shape}, esperado {x.shape}')
    troca = invertida & nossa
    for nome, q in (('trocadas', troca), ('do_BR_DWGD', invertida & ~nossa)):
        nome = f'mínima_maior_que_a_máxima_{nome}'
        contagens[nome] = contagens.get(nome, 0) + int(q.sum())
    return {**g, 'tasmax': np.where(troca, n, x), 'tasmin': np.where(troca, x, n)}


def _guarda_contagem(caminho, ano, mes, pixels_dia, do_mes):
    """Grava (ou troca) a linha do mês no CSV das contagens, com o valor e a % dos pixels-dia com as duas temperaturas."""
    linhas = {}
    if os.path.exists(caminho):
        with open(caminho, encoding='utf-8', newline='') as f:
            leitor = csv.DictReader(f)
            if tuple(leitor.fieldnames or ()) != COLUNAS_CONTAGEM:
                raise ErroMontagem(f'contagens: {caminho} existe e não é o arquivo das contagens; não escrevo por cima')
            linhas = {(int(x['ano']), int(x['mês'])): x for x in leitor}
    x = {'ano': ano, 'mês': mes, 'pixels_dia': pixels_dia}
    for coluna, nome in (('trocados', 'mínima_maior_que_a_máxima_trocadas'), ('do_BR_DWGD', 'mínima_maior_que_a_máxima_do_BR_DWGD')):
        n = do_mes.get(nome, 0)
        x[coluna], x[f'{coluna}_%'] = n, f'{100 * n / pixels_dia:.4f}' if pixels_dia else ''
    linhas[(ano, mes)] = x
    with open(f'{caminho}.parcial', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLUNAS_CONTAGEM, lineterminator='\n')
        w.writeheader()
        w.writerows(linhas[k] for k in sorted(linhas))
    os.replace(f'{caminho}.parcial', caminho)


# [25/12/2026] Conferência final (item 3 dos 4 consertos): só para e mostra; nada é corrigido. (nome, mínimo, máximo, regra dita na mensagem)
# Do cartão do responsável de 25/12 (18:02:18 UTC): a comparação no passo gravado, a umidade volumétrica do solo até 0,9 e a
# evapotranspiração sem máximo. Os demais limites: pela recomendação, revistos em 27/12/2026, antes de qualquer resultado (nota no PROTOCOLO_D38; a
# transpiração perdeu o máximo fixo de 12 mm). Origem dos números: D39, faixas físicas (precipitação,
# temperaturas do ar, umidade relativa do ar, velocidade do vento a 2 m); ESCALA_INTEIRO.md §3.1 e §3.2, "faixa plausível" (radiação
# solar, mínimo da evapotranspiração real, temperaturas do solo e da superfície); umidade volumétrica do solo até
# 0,9, o teto do motor e da rotina dos pedidos; sem máximo na evapotranspiração de referência nem na real; 0 onde o negativo não existe e
# as relações do D37 D1; a real é comparada com a de referência já no passo gravado, como no corte E-1; o déficit de pressão de
# vapor não passa da pressão de saturação na maior temperatura do dia (FAO-56, eq. 11), e nunca da de 50 °C. ⚠ A mínima maior que a máxima não entra: as
# duas do BR-DWGD ficam por decisão (nº 408). ⚠ A evapotranspiração real negativa (orvalho) fica (D38).
LIMITES_FISICOS = {
    'pr': ('precipitação', 0, 1828.8, '0 a 1828,8'),
    'mrros': ('escoamento superficial', 0, None, '0 até a precipitação do dia'),
    'mrrob': ('escoamento subsuperficial', 0, None, '0 ou mais'),
    'tasmax': ('temperatura máxima do ar', -20, 50, '−20 a 50'),
    'tasmin': ('temperatura mínima do ar', -20, 40, '−20 a 40'),
    'tsl': ('temperatura do solo de 0–7 cm', -10, 60, '−10 a 60'),
    'ts': ('temperatura da superfície', -20, 75, '−20 a 75'),
    'hurs': ('umidade relativa do ar', 0, 100, '0 a 100'),
    'u2': ('velocidade do vento a 2 m', 0, 40, '0 a 40'),
    'rsds': ('radiação solar', 0, 45, '0 a 45'),
    'vpd': ('déficit de pressão de vapor', 0, 12.34, '0 até a pressão de saturação na maior temperatura do dia, e no máximo 12,34'),
    'eto': ('evapotranspiração de referência', 0, None, '0 ou mais'),
    'evspsbl': ('evapotranspiração real', -2, None, '−2 ou mais, sem passar da de referência'),
    'tran': ('transpiração da vegetação', 0, None, '0 até a evapotranspiração real'),
    'sm05': ('umidade volumétrica do solo de 0–5 cm', 0, 0.9, '0 a 0,9'),
    'sm100': ('umidade volumétrica do solo de 0–100 cm', 0, 0.9, '0 a 0,9'),
}


def fora_dos_limites(campos):
    """{banda: (bool, valores)}: True onde o valor é fisicamente impossível (LIMITES_FISICOS e as relações). NaN e infinito não se
    conferem; a folga é de meio passo da banda (ruído que arredonda para dentro do limite passa). A comparação SAB_V1 × SAB_V2 usa esta
    mesma conta ([26/12/2026] decisão 3 do responsável, nº 491)."""
    v = {c: np.asarray(x, np.float64) for c, x in campos.items()}
    out = {}
    with np.errstate(invalid='ignore', over='ignore', divide='ignore'):
        quente = np.where(np.isnan(v['tasmax']), np.nan, np.fmax(v['tasmax'], v['tasmin']))     # sem a mínima, vale a máxima; sem a máxima, só o fixo
        passo = TABELA['eto']['escala']                                        # a referência como vai ser gravada (a conta do E-1)
        teto = {'mrros': v['pr'], 'evspsbl': _arredonda(v['eto'] / passo) * passo, 'tran': np.maximum(v['evspsbl'], 0.0),
                'vpd': GR.es(quente)}
        for c, (_nome, lo, hi, _regra) in LIMITES_FISICOS.items():
            x, folga = v[c], TABELA[c]['escala'] / 2
            ruim = x < lo - folga
            if hi is not None:
                ruim |= x > hi + folga
            if c in teto:
                ruim |= x > teto[c] + folga
            out[c] = (ruim & np.isfinite(x), x)
    return out


def _impossiveis(campos, d, achados):
    """Soma em `achados` {banda: [pixels-dia, menor, maior, primeiro dia]} os valores fisicamente impossíveis do dia."""
    for c, (ruim, x) in fora_dos_limites(campos).items():
        if not ruim.any():
            continue
        a = achados.setdefault(c, [0, np.inf, -np.inf, d])
        a[0] += int(ruim.sum())
        a[1], a[2] = min(a[1], float(x[ruim].min())), max(a[2], float(x[ruim].max()))


FOLGA_DO_DEFICIT = 0.0005                                                      # kPa: o arredondamento das bandas em float32 fica bem abaixo
DA_CONTA_DO_DEFICIT = ('tasmax', 'tasmin', 'hurs', 'vpd')


def _deficit_da_conta(g, d, propria, achados):
    """[27/12/2026] Soma em `achados` {'vpd (conta)': …} os pixels em que as quatro bandas vêm da mesma fonte e o déficit de pressão de vapor não é o da
    FAO-56 com elas (grade_d39.derivadas), ou só um dos dois lados tem valor. Onde as fontes se misturam (ET-1), não há comparação."""
    if propria is None:
        raise ErroMontagem(f'{d}: sem a fonte de cada pixel (propria): o déficit de pressão de vapor não pode ser conferido')
    de = propria(d)
    falta = [c for c in DA_CONTA_DO_DEFICIT if c not in de]
    if falta:
        raise ErroMontagem(f'{d}: propria sem a fonte de {falta} (o déficit de pressão de vapor é conferido com ela)')
    v = {c: np.asarray(g[c], np.float64) for c in DA_CONTA_DO_DEFICIT}
    nossas = np.stack([np.broadcast_to(np.asarray(de[c], bool), v['vpd'].shape) for c in DA_CONTA_DO_DEFICIT])
    mesma = nossas.all(axis=0) | ~nossas.any(axis=0)
    with np.errstate(invalid='ignore', over='ignore', divide='ignore'):
        media = (GR.es(v['tasmax']) + GR.es(v['tasmin'])) / 2
        certo = media - v['hurs'] / 100 * media
        ruim = mesma & ((np.isnan(certo) != np.isnan(v['vpd'])) | (np.abs(v['vpd'] - certo) > FOLGA_DO_DEFICIT))
    if ruim.any():
        a = achados.setdefault('vpd (conta)', [0, 0.0, 0, d])
        dif = np.abs(v['vpd'] - certo)[ruim]
        a[0] += int(ruim.sum())
        a[1] = max(a[1], float(np.nanmax(dif, initial=0.0)))
        a[2] += int(np.isnan(dif).sum())


def _texto_dos_impossiveis(achados):
    da_conta = achados.pop('vpd (conta)', None)
    texto = [] if da_conta is None else [
        f'vpd (conta): {da_conta[0]} pixel-dia(s) em que o déficit de pressão de vapor não é o da FAO-56 com as bandas da mesma fonte (maior diferença '
        f'{da_conta[1]:g} kPa; {da_conta[2]} com valor só de um lado), o primeiro em {da_conta[3].isoformat()}']
    return '; '.join(filter(None, [_faixas(achados)] + texto))


def _faixas(achados):
    return '; '.join(f'{c}: {n} pixel-dia(s), {LIMITES_FISICOS[c][0]} de {a:g} a {b:g} {TABELA[c]["units"]}, o primeiro em {d.isoformat()} '
                     f'(aceito: {LIMITES_FISICOS[c][3]})' for c, (n, a, b, d) in achados.items())


def montar_mes(ano, mes, campos_grade, campos_era5, fonte_do_dia, versao, caminho_pendentes, forma, propria=None, contagens=None,
               u2_do_brdwgd_no_sul=None, caminho_contagens=None, mascara=None, fontes_misturadas=None):
    """campos_grade(data) → as 8 bandas da grade; campos_era5(data) → as 8 do ERA5-Land calibrado; fonte_do_dia(data)
    → valor do D37 l.176. Devolve a Imagem mensal SAB_V2_AAAA_MM, juntada por juntar_mes_v2.juntar_mes.
    propria(data) → {'tasmax', 'tasmin', 'hurs', 'vpd'} (obrigatória): bool, True onde o pixel é da grade própria e False onde é do BR-DWGD; `contagens` é um
    dicionário de quem chama, que recebe as contagens da mínima maior que a máxima. `u2_do_brdwgd_no_sul`: True ou False.
    `caminho_contagens` (obrigatório): o CSV que guarda, numa linha por mês, a contagem da mínima maior que a máxima.
    `mascara` (obrigatória): bool na forma da grade, True no pixel do Brasil (D39); fora dela as 16 bandas saem vazias."""
    _confere_ano(ano)
    if not isinstance(u2_do_brdwgd_no_sul, bool):
        raise ErroMontagem(f'u2_do_brdwgd_no_sul: diga True ou False, veio {u2_do_brdwgd_no_sul!r} (decide o aviso do vento no Sul, nº 407)')
    if not isinstance(fontes_misturadas, bool):
        raise ErroMontagem(f'fontes_misturadas: diga True ou False, veio {fontes_misturadas!r} (decide o aviso das fontes misturadas, ET-1)')
    if caminho_contagens is None:
        raise ErroMontagem('caminho_contagens: diga o arquivo que guarda a contagem da mínima maior que a máxima (nº 408)')
    if mascara is None or np.asarray(mascara).dtype != bool or np.asarray(mascara).shape != tuple(forma):
        raise ErroMontagem(f'mascara: passe a máscara do Brasil do D39, bool na forma {tuple(forma)} (fora dela as 16 bandas saem vazias)')
    mascara = np.asarray(mascara)
    diarias, do_mes, pixels_dia, achados = [], {}, 0, {}
    for dia in range(1, calendar.monthrange(ano, mes)[1] + 1):
        d = date(ano, mes, dia)
        g, e = dict(campos_grade(d)), dict(campos_era5(d))
        if set(g) != set(BANDAS_GRADE):
            raise ErroMontagem(f'{d}: a fonte da grade deu {sorted(g)}, esperado {sorted(BANDAS_GRADE)}')
        if set(e) != set(BANDAS_ERA5):
            raise ErroMontagem(f'{d}: a fonte do ERA5-Land deu {sorted(e)}, esperado {sorted(BANDAS_ERA5)}')
        g, e = ({c: np.where(mascara, np.asarray(v, float), np.nan) for c, v in x.items()} for x in (g, e))
        pixels_dia += int((~np.isnan(np.asarray(g['tasmax'], float)) & ~np.isnan(np.asarray(g['tasmin'], float))).sum())
        g = _minima_maior(g, d, propria, do_mes)
        juntos = {**g, **e}
        if all(np.shape(x) == tuple(forma) for x in juntos.values()):          # a forma errada é recusada na codificação
            _impossiveis(juntos, d, achados)
            _deficit_da_conta(g, d, propria, achados)
        if not achados:                                                       # com valor impossível o mês não sai
            diarias.append(codificar_dia(juntos, d, fonte_do_dia(d), versao, forma))
    if achados:
        raise ErroMontagem(f'{ano:04d}-{mes:02d}: conferência final: valores fisicamente impossíveis (nada foi corrigido): '
                           + _texto_dos_impossiveis(achados))
    try:
        mensal = juntar_mes(diarias, ano, mes, caminho_pendentes)
    except ErroJuntar as ex:
        raise ErroMontagem(f'{ano:04d}-{mes:02d}: {ex}') from None
    _guarda_contagem(caminho_contagens, ano, mes, pixels_dia, do_mes)
    if contagens is not None:
        for nome, n in do_mes.items():
            contagens[nome] = contagens.get(nome, 0) + n
    if u2_do_brdwgd_no_sul:
        mensal.props['aviso_u2'] = AVISO_DO_SUL
    if fontes_misturadas:
        mensal.props['aviso_fontes'] = AVISO_DE_FONTES
    return mensal
