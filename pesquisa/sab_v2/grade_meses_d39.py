"""A grade diária do D39 mês a mês, com o método que a decisão escolheu, a máscara do Brasil e a região de cada pixel: a parte P10
do programa da fase 1.

[23/12/2026] Item (7) da fila de código do responsável (23/12/2026, 16h18 de Brasília): "Grade diária ligada ao programa, com a
máscara do Brasil e a região de cada pixel." Escrito depois do teste pesquisa/sab_v2/teste_grade_meses_d39.py (rodado antes sem o
módulo). Só com dados sintéticos; rodar de verdade pede outro "pode" do responsável.

O que faz, com peças já gravadas (nenhuma conta nova):
  1. a máscara e a região dos pixels (mascara_d39) e a altitude do pixel (RP-1, altitude_pixel_d39), uma vez;
  2. o que não muda de mês a mês, uma vez: variogramas, coeficientes da altitude e normais, só com as estações da grade;
  3. por mês: ERA5-Land e CHIRPS nos centros dos pixels (LP-1, JD-1), só os que os métodos escolhidos pedem, e as 8 bandas
     (grade_d39.grade_do_mes), num arquivo por mês, com o SHA-256 no manifesto. Cada mês é uma parte e pode ser retomado.

`entrada` (extras['grade'] do programa): 'malha' (o ZIP BR_Pais_2024 do IBGE; SHA-256 conferido); opcionais: 'altitude_pixel' (sem ela,
é lida pela fonte), 'malha_de_estados' ({'arquivo': o ZIP BR_UF_2024 do IBGE, 'sha256', 'antes_da_primeira_ida': True ou False}, item 13 do código
único: com True, a região do pixel sai dela; com False, só se conta quantos pixels mudariam, em REGIAO_DOS_PIXELS.csv), 'meses' [(ano, mês)] (sem ele, os 780 de 1961 a 2025) e 'sha256_da_malha' (só nos testes).

Leituras declaradas (⚠, para a revisão):
  ⚠ a grade só sai com as seis variáveis escolhidas, porque o déficit de pressão de vapor e a evapotranspiração de referência usam
    as outras cinco e a banda faltando deixaria o mês incompleto;
  ⚠ as covariáveis das estações são as que a P7 já leu, e as dos pixels vêm da mesma fonte;
  ⚠ um arquivo de mês pronto, sem linha no manifesto (rodada que caiu entre os dois), é aproveitado depois de aberto inteiro; com
    linha e outro SHA-256, a rodada para; nunca é apagado nem regravado;
  ⚠ [24/12/2026] o tratamento individual (§5; item 6 do código único) entra por `trocas`, que saem do quadro final: a grade pedida junto com o quadro
    roda depois dele. O degrau na divisa entre métodos é o do D26 (`degraus`), com a média de cada mês do calendário, em °C nas temperaturas;
  ⚠ o mês com dia sem produto não é relido na retomada (as contagens mostram quantos dias foram).
[26/12/2026, riscos do V2] Grade em partes: partes_dos_meses divide os meses em blocos, um por trabalho; cada trabalho roda com
entrada['meses'] na sua pasta; junta_grade traz os meses para uma pasta só; com entrada['só_juntar'] = True a rodada não calcula mês nenhum e
para, dizendo quais faltam. [27/12/2026] Com entrada['só_preparar'] = True, a rodada do quadro deixa pronto o que não muda de mês a mês e a parte
'P10 entrada' (métodos escolhidos, trocas, regras e as chaves), e para antes do primeiro mês; os blocos partem dela, com
entrada['chave_dos_meses'], que para a rodada se a chave dos meses não for a mesma. Não decide o que sai da máquina: como as pastas viajam entre os trabalhos fica com quem chama.
Só numpy e módulos do D39. O Earth Engine só entra pela fonte dada (só leitura). Grava só na pasta dada.
"""
import csv
import hashlib
import json
import os
import shutil
import zipfile
from datetime import date

import numpy as np

import altitude_pixel_d39 as AP
import camadas_d39 as CAM
import gradiente_d39 as GD
import grade_d39 as GR
import leitor_covariaveis_d39 as LC
import mascara_d39 as M

P = GR.P
UNIDADES = {GR.P: 'mm/dia', GR.TX: '°C', GR.TN: '°C', GR.UR: '%', GR.VT: 'm/s', GR.RS: 'MJ/m² por dia'}
ENTRADA_DOS_BLOCOS = 'P10 entrada'
SÓ_PREPARADA = 'grade só preparada: os meses são feitos em blocos, em outros trabalhos'
MESES = tuple((a, m) for a in range(1961, 2026) for m in range(1, 13))


def _krig(escolhido):
    """O candidato da krigagem de um escolhido (na anomalia, o que vai dentro dela), ou None."""
    c = escolhido['candidato']
    if escolhido['método'] == 'krigagem':
        return c
    return c['krigagem'] if escolhido['método'] == 'anomalia' and c['interpolador'] == 'krigagem' else None


def nomes_das_covariaveis(escolhidos, trocas=()):
    """{variável: {'ERA5-Land', 'CHIRPS'}} que os métodos escolhidos, e os das trocas, pedem nos pixels."""
    out = {}
    for var, e in escolhidos.items():
        for x in (e['sem_satélite'], e.get('satélite'), *(t for t in trocas if t['variável'] == var)):
            kc = None if x is None else _krig(x)
            nomes = set() if kc is None else set(kc['covariáveis']) - {'altitude'}
            if nomes:
                out.setdefault(var, set()).update(nomes)
    return out


def preparo(fase, escolhidos, regras, covariaveis):
    """O que não muda de mês a mês, com todas as estações da grade em todos os anos."""
    g, cad = fase['séries_da_grade'], fase['cadastro']
    metodos = {v: {'método': e['sem_satélite']['método'], 'candidato': e['sem_satélite']['candidato']} for v, e in escolhidos.items()}
    vg, coef, satelite = {}, {}, None
    for var, m in metodos.items():
        cov = (covariaveis or {}).get(var)
        kc = _krig(m)
        if kc is not None:
            faz = GR.variogramas_da_grade if m['método'] == 'krigagem' else GR.variogramas_da_anomalia
            vg[var] = faz(g, cad, var, kc, regras, cov)
        if m['método'] == 'gradiente' or m['método'] == 'anomalia' and var != P:
            coef[var] = GD.coeficientes_da_grade(g, cad, var, {'estrato': m['candidato']['estrato']}, regras)
    s = (escolhidos.get(P) or {}).get('satélite')
    if s is not None:
        satelite = {'método': s['método'], 'candidato': s['candidato'],
                    'variogramas': GR.variogramas_da_grade(g, cad, P, s['candidato'], regras, (covariaveis or {}).get(P))}
    return {'metodos': metodos, 'variogramas': vg, 'coeficientes': coef, 'normais': GR.normais_da_grade(g, cad, metodos, regras),
            'satelite': satelite}


def preparo_da_troca(fase, troca, regras, covariaveis):
    """O mesmo do `preparo`, para o método de uma troca, também com todas as estações da grade."""
    p = preparo(fase, {troca['variável']: {'sem_satélite': troca}}, regras, covariaveis)
    return {'variogramas': p['variogramas'].get(troca['variável']), 'coeficientes': p['coeficientes'].get(troca['variável']),
            'normais': p['normais'].get(troca['variável'])}


def _sha(caminho):
    h = hashlib.sha256()
    with open(caminho, 'rb') as f:
        for pedaco in iter(lambda: f.read(1 << 20), b''):
            h.update(pedaco)
    return h.hexdigest()


def _pronto(caminho, ano, mes):
    """(contagens, SHA-256) de um arquivo de mês já gravado, depois de ler todas as bandas."""
    try:
        with np.load(caminho) as z:
            meta = json.loads(str(z['metadados']))
            faltam = {*GR.CURTOS.values(), 'vpd', 'eto', 'dias'} - set(z.files)
            for k in z.files:
                z[k]
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as e:
        raise ValueError(f'{caminho}: arquivo de mês que não abre: {e}') from None
    if (meta['ano'], meta['mês']) != (ano, mes) or faltam:
        raise ValueError(f'{caminho}: não é o mês {ano}-{mes:02d}, ou faltam bandas')
    return meta['contagens'], _sha(caminho)


class _FaltaMes(Exception):
    pass


def partes_dos_meses(meses, n):
    """Os meses em n blocos seguidos, de tamanhos iguais ou diferindo em um; nunca há bloco vazio."""
    meses = list(meses)
    q, r = divmod(len(meses), max(1, min(n, len(meses))))
    out, i = [], 0
    while i < len(meses):
        j = i + q + (len(out) < r)
        out.append(meses[i:j])
        i = j
    return out


def junta_grade(destino, origens):
    """Traz para `destino` os meses da grade de outros trabalhos (a parte no manifesto e o arquivo do mês), com o SHA-256 conferido, e a marca dos
    dados depois do controle de qualidade, que tem de ser a mesma em todos. Tudo é conferido antes de qualquer escrita."""
    import programa_fase1_d39 as PG

    def so(nome):
        return nome.startswith('P10 grade ') or nome == PG.MARCA_DOS_DADOS
    copias = {}
    for origem in origens:
        cam = os.path.join(origem, PG.MANIFESTO)
        if not os.path.exists(cam):
            raise ValueError(f'{origem}: sem {PG.MANIFESTO}, nenhum mês para juntar')
        with open(cam, encoding='utf-8', newline='') as f:
            nomes = sorted({x['parte'] for x in csv.DictReader(f) if x['parte'].startswith('P10 grade ')})
        for nome in nomes:
            um = PG.carrega(origem, nome)
            de, para = (os.path.join(pasta, um['arquivo']) for pasta in (origem, destino))
            if not os.path.exists(de):
                raise ValueError(f"{nome}: falta o arquivo do mês em {origem}")
            if _sha(de) != um['sha256']:
                raise ValueError(f"{um['arquivo']}: o SHA-256 não é o do manifesto em {origem}")
            if copias.get(para, (None, um['sha256']))[1] != um['sha256'] or os.path.exists(para) and _sha(para) != um['sha256']:
                raise ValueError(f"{nome}: dois arquivos diferentes para o mesmo mês ({origem})")
            copias[para] = (de, um['sha256'])
    PG.junta_manifestos(destino, origens, so=so)
    for para, (de, _s) in copias.items():
        if not os.path.exists(para):
            os.makedirs(os.path.dirname(para), exist_ok=True)
            shutil.copyfile(de, para + '.parcial')
            os.replace(para + '.parcial', para)


def _plano(contagens, prefixo=''):
    """As contagens em linhas (nome, valor), com os grupos separados por ' · '."""
    for k, v in contagens.items():
        if isinstance(v, dict):
            yield from _plano(v, f'{prefixo}{k} · ')
        else:
            yield prefixo + k, v


def base(fase, entrada, regras, fonte, pasta, parte, chave):
    """(máscara, relatório dela, região, altitude) dos pixels da grade; a mesma para a grade (P10) e o quadro (P12)."""
    if not entrada.get('malha'):
        raise ValueError('falta a malha do país (BR_Pais_2024.zip do IBGE, FONTES.md §7)')
    mascara, relatorio = M.mascara_do_brasil(entrada['malha'], regras, entrada.get('sha256_da_malha') or M.MALHA['sha256'])
    regiao = M.regiao_dos_pixels(mascara, fase['cadastro'], regras)
    uf = entrada.get('malha_de_estados')
    if uf is not None:                                               # [24/12/2026] item 13 (RX-1)
        if uf.get('antes_da_primeira_ida') not in (True, False):
            raise ValueError("malha de estados: falta dizer se ela chegou antes da primeira ida com dado real ('antes_da_primeira_ida')")
        pela_malha, conta = M.regiao_pela_malha(mascara, uf['arquivo'], uf['sha256'], regiao, regras)
        vale = 'malha de estados do IBGE' if uf['antes_da_primeira_ida'] else 'estação com UF mais próxima (RX-1); a malha só conta'
        regiao = pela_malha if uf['antes_da_primeira_ida'] else regiao
        with open(os.path.join(pasta, 'REGIAO_DOS_PIXELS.csv'), 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerows([('contagem', 'valor'), ('região que vale', vale), *conta.items()])
    altitude = entrada.get('altitude_pixel')
    if altitude is None:
        if fonte is None:
            raise ValueError('falta a fonte_covariaveis, para ler a altitude ou as covariáveis nos pixels')
        altitude = parte(pasta, 'P10 altitude do pixel', chave('P10 altitude', regras['pixel']),
                         lambda: AP.altitude_dos_pixels(fonte.ee, regras))
    altitude = np.asarray(altitude, float)
    if altitude.shape != mascara.shape:
        raise ValueError(f'altitude do pixel: forma {altitude.shape}, esperada {mascara.shape}')
    sem = int(np.isnan(altitude[mascara]).sum())
    if sem:
        raise ValueError(f'{sem} pixels da máscara sem altitude (RP-1)')
    return mascara, relatorio, regiao, altitude


def rodar(fase, escolhidos, entrada, regras, covariaveis, fonte, pasta, parte, chave, chave_da_fase, trocas=()):
    """{'máscara': relatório, 'meses': [{'mês', 'arquivo', 'sha256', 'contagens'}]}. `escolhidos`: r['escolhidos'] do programa;
    `parte` e `chave`: as do programa; `trocas`: as do tratamento individual (individual_d39.trocas); ValueError no que não pode seguir."""
    falta = sorted(set(GR.CURTOS) - set(escolhidos))
    if falta:
        raise ValueError(f'a grade precisa das seis variáveis com método escolhido; falta(m): {", ".join(falta)}')
    if not entrada.get('malha'):
        raise ValueError('falta a malha do país (BR_Pais_2024.zip do IBGE, FONTES.md §7)')
    meses = [(int(a), int(m)) for a, m in entrada.get('meses') or MESES]
    fora = [x for x in meses if x not in set(MESES)]
    if fora:
        raise ValueError(f'mês fora de 1961–2025: {fora[:5]}')
    nomes = nomes_das_covariaveis(escolhidos, trocas)
    if fonte is None and (nomes or entrada.get('altitude_pixel') is None):
        raise ValueError('falta a fonte_covariaveis, para ler a altitude ou as covariáveis nos pixels')

    mascara, relatorio, regiao, altitude = base(fase, entrada, regras, fonte, pasta, parte, chave)
    pix = np.argwhere(mascara)
    lat, lon = GR.centros(pix, regras)
    ultima = (regras.get('satélite') or {}).get('fim')

    k0 = chave('P10', chave_da_fase, escolhidos, regras, covariaveis)
    prep = parte(pasta, 'P10 preparo', k0, lambda: preparo(fase, escolhidos, regras, covariaveis))
    das_trocas = {}
    for x in trocas:
        if x['máscara'].shape != mascara.shape or (x['máscara'] & ~mascara).any():
            raise ValueError(f"{x['variável']}: troca de método fora da máscara do Brasil")
        so = {k: x[k] for k in ('variável', 'nome', 'método', 'candidato')}
        das_trocas[(x['variável'], x['nome'])] = parte(pasta, f"P10 preparo {x['variável']} {x['nome']}", chave(k0, so),
                                                       lambda x=x: preparo_da_troca(fase, x, regras, covariaveis))
    k1 = chave('P10 mês', k0, mascara, altitude, regiao, str(ultima), *([list(trocas)] if trocas else []))
    if entrada.get('chave_dos_meses') not in (None, k1):
        raise ValueError('grade em partes: a chave dos meses não é a da rodada que preparou a grade (outro código, outros dados ou outra entrada)')
    if entrada.get('só_preparar'):
        parte(pasta, ENTRADA_DOS_BLOCOS, chave('P10 entrada', k1), lambda: {'escolhidos': escolhidos, 'trocas': list(trocas), 'regras': regras,
                                                                            'chave_da_fase': chave_da_fase, 'chave_dos_meses': k1})
        raise ValueError(SÓ_PREPARADA)
    onde = os.path.join('grade', k1[:12])
    os.makedirs(os.path.join(pasta, onde), exist_ok=True)

    def um(ano, mes):
        arquivo = os.path.join(onde, f'grade_d39_{ano:04d}_{mes:02d}.npz')
        if os.path.exists(os.path.join(pasta, arquivo)):
            contagens, sha = _pronto(os.path.join(pasta, arquivo), ano, mes)
            return {'mês': f'{ano}-{mes:02d}', 'arquivo': arquivo, 'sha256': sha, 'contagens': contagens}
        if entrada.get('só_juntar'):
            raise _FaltaMes
        d0, d1 = date(ano, mes, 1).toordinal(), date(ano + mes // 12, mes % 12 + 1, 1).toordinal()
        dias = [date.fromordinal(d) for d in range(d0, d1)]
        campos, faltas = {}, {'mais_próximo': {}, 'dias_sem_produto': {}}
        if nomes:
            lidos, faltas = LC.ler_pixels(dias, nomes, lat, lon, fonte, ultima, regras['raio_da_terra_km'])
            for var, por_nome in lidos.items():
                campos[var] = {}
                for nome, v in por_nome.items():
                    cheio = np.full((len(dias),) + mascara.shape, np.nan)
                    cheio[:, pix[:, 0], pix[:, 1]] = v
                    campos[var][nome] = cheio
        s = GR.grade_do_mes(ano, mes, fase['séries_da_grade'], fase['cadastro'], prep['metodos'], altitude, mascara, regras,
                            variogramas=prep['variogramas'], covariaveis_estacao=covariaveis, covariaveis_pixel=campos,
                            coeficientes=prep['coeficientes'], regiao_pixel=regiao, normais=prep['normais'],
                            satelite=prep['satelite'],
                            trocas=[{**x, **das_trocas[(x['variável'], x['nome'])]} for x in trocas if x['anos'][0] <= ano <= x['anos'][1]])
        for tipo, x in (('dias_sem_produto', faltas['dias_sem_produto']), ('distância_máxima_ao_ponto_com_valor_km', faltas['mais_próximo'])):
            s['contagens'][tipo] = {f'{produto} · {var}': round(v, 1) for (produto, var), v in sorted(x.items())}
        _cam, sha = GR.salvar_mes(s, os.path.join(pasta, onde))
        return {'mês': f'{ano}-{mes:02d}', 'arquivo': arquivo, 'sha256': sha, 'contagens': s['contagens']}

    def sumiu(x):
        cam = os.path.join(pasta, x['arquivo'])
        if not os.path.exists(cam):
            return True
        if _sha(cam) != x['sha256']:
            raise ValueError(f"{x['arquivo']}: o SHA-256 não é o do manifesto; a grade para")
        return False

    feitos, faltam = [], []
    for ano, mes in meses:
        try:
            feitos.append(parte(pasta, f'P10 grade {ano}-{mes:02d}', k1, lambda ano=ano, mes=mes: um(ano, mes), sumiu))
        except _FaltaMes:
            faltam.append(f'{ano}-{mes:02d}')
    if faltam:
        raise ValueError(f'grade só a juntar: falta(m) {len(faltam)} mês(es): {", ".join(faltam[:24])}')
    with open(os.path.join(pasta, 'GRADE_CONTAGENS.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(('mês', 'contagem', 'valor'))
        for nome, v in relatorio.items():
            w.writerow(('', f'máscara · {nome}', v))
        for x in feitos:
            for nome, v in _plano(x['contagens']):
                w.writerow((x['mês'], nome, v))
    return {'máscara': relatorio, 'meses': feitos}


def _pares(v, rotulo, em_graus):
    """(diferenças entre vizinhos do mesmo método, as que cruzam a divisa), a leste e a sul, como no D26: |ln(valor + 0,1)| ou, nas temperaturas, °C."""
    with np.errstate(invalid='ignore', divide='ignore'):
        v = np.asarray(v, float) if em_graus else np.log(np.where(v > 0, v, np.nan) + 0.1)
    dentro, cruza = [], []
    for a, b, ra, rb in ((v[:, :-1], v[:, 1:], rotulo[:, :-1], rotulo[:, 1:]), (v[:-1], v[1:], rotulo[:-1], rotulo[1:])):
        ok = np.isfinite(a) & np.isfinite(b) & (ra >= 0) & (rb >= 0)
        d = np.abs(a - b)
        dentro.append(d[ok & (ra == rb)])
        cruza.append(d[ok & (ra != rb)])
    return np.concatenate(dentro), np.concatenate(cruza)


COLUNAS_DEGRAU = ('variável', 'período', 'mês', 'meses_lidos', 'pares_na_divisa', 'unidade_da_diferença', 'natural_p90', 'divisa_antes', 'divisa_depois',
                  'degrau_pela_regra_do_D26', 'unidade', 'média_antes_nos_pixels_trocados', 'média_depois_nos_pixels_trocados')


def degraus(pasta, feitos, trocas, mascara):
    """O degrau na divisa entre métodos, por variável, período e mês do calendário (F-1: "medido e publicado"), pela conta e pela regra 1 do D26:
    'antes' é o método nacional em tudo; o natural é o p90 dos pares de um mesmo método, antes; degrau quando a mediana da divisa depois passa dele e é
    pelo menos 25% maior que a de antes. Só publica: não muda nada."""
    out = []
    for var, anos in dict.fromkeys((x['variável'], x['anos']) for x in trocas):
        rotulo = np.where(mascara, 0, -1)
        for i, x in enumerate([x for x in trocas if (x['variável'], x['anos']) == (var, anos)], 1):
            rotulo[x['máscara']] = i
        curto, em_graus = GR.CURTOS[var], var in CAM.EM_GRAUS
        soma = {}
        for x in feitos:
            ano, mes = map(int, x['mês'].split('-'))
            if anos[0] <= ano <= anos[1]:
                with np.load(os.path.join(pasta, x['arquivo'])) as z:
                    v = np.stack([z[f'média_{q}_{curto}'] for q in ('antes', 'final')]).astype(float)
                s = soma.setdefault(mes, [np.zeros_like(v), np.zeros(v.shape, int), 0])
                s[0] += np.nan_to_num(v)
                s[1] += np.isfinite(v)
                s[2] += 1
        for mes in sorted(soma):
            s, n, lidos = soma[mes]
            antes, depois = np.where(n > 0, s / np.maximum(n, 1), np.nan)
            (nat, c0), (_n, c1) = (_pares(v, rotulo, em_graus) for v in (antes, depois))
            p90 = float(np.percentile(nat, 90)) if len(nat) else None
            m0, m1 = (float(np.median(c)) if len(c) else None for c in (c0, c1))
            sim = None not in (p90, m0, m1) and m1 > p90 and m1 >= 1.25 * m0
            out.append({'variável': var, 'período': f'{anos[0]}–{anos[1]}', 'mês': mes, 'meses_lidos': lidos, 'pares_na_divisa': len(c1),
                        'unidade_da_diferença': '°C' if em_graus else '|ln|', 'natural_p90': p90, 'divisa_antes': m0, 'divisa_depois': m1,
                        'degrau_pela_regra_do_D26': 'sem par' if None in (p90, m0, m1) else 'sim' if sim else 'não', 'unidade': UNIDADES[var],
                        **{f'média_{q}_nos_pixels_trocados': float(np.nanmean(v[rotulo > 0])) if np.isfinite(v[rotulo > 0]).any() else None
                           for q, v in (('antes', antes), ('depois', depois))}})
    return out


def series_nos_pixels(pasta, feitos, pixels, curtos, d0, d1, conferidos=None):
    """{curto: {pixel: série de d0 a d1}} da grade já gravada (`feitos`: a lista 'meses' da rodar), com o SHA-256 conferido; NaN nos dias sem mês.
    `conferidos`: um conjunto dos arquivos já conferidos nesta rodada, para não refazer o SHA-256 a cada variável."""
    pixels = [tuple(p) for p in pixels]
    li, co = np.array(pixels, int).reshape(-1, 2).T
    v = {c: np.full((len(pixels), d1 - d0 + 1), np.nan, np.float32) for c in curtos}
    conferidos = set() if conferidos is None else conferidos
    for x in feitos if pixels else ():
        cam = os.path.join(pasta, x['arquivo'])
        if x['arquivo'] not in conferidos and _sha(cam) != x['sha256']:
            raise ValueError(f"{x['arquivo']}: o SHA-256 não é o do manifesto")
        conferidos.add(x['arquivo'])
        with np.load(cam) as z:
            dias = z['dias'].astype(np.int64) - d0
            fica = (dias >= 0) & (dias <= d1 - d0)
            for c in curtos:
                v[c][:, dias[fica]] = z[c][fica][:, li, co].T
    return {c: {p: v[c][i] for i, p in enumerate(pixels)} for c in curtos}
