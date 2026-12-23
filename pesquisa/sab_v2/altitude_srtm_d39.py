"""Leitor das altitudes do SRTM das estações (ALTITUDE_SRTM_estacoes.csv) para a altitude da estação no D39 (AV-1, ALT-1A a ALT-3A).

[23/12/2026] Ponto i) da lista de decisões do responsável, AL-F, decidido pela recomendação (rever): nota no pesquisa/resultados_d39/FONTES.md §11.
Escrito depois do teste pesquisa/sab_v2/teste_altitude_srtm_d39.py. O arquivo inteiro fica só no Drive do responsável; daqui só saem as linhas do cadastro.

O que faz:
  - confere o SHA-256 (o do FONTES.md §11, ou o que quem chama der, do arquivo só com as linhas do cadastro);
  - usa só as linhas "cadastro do sorteio"; as do BR-DWGD, sem licença conhecida, são ignoradas e contadas; outra fonte é erro;
  - "sem SRTM" e "sem coordenada" viram sem valor (None): a estação segue com a altitude do cadastro e o aviso, ou a rodada para se não houver nenhuma
    (ALT-1A, no admissao_d39);
  - na 83490 e na 83615 do INMET vale o SRTM lido no ponto corrigido (LON-1 e LAT-4), nos postos 1841014 e 2052001: 463 m e 296 m.
Só a biblioteca padrão. Sem rede. Só `so_do_cadastro` grava, e nunca por cima.
"""
import csv
import hashlib
import io
import math
import os

SHA256 = 'c23ab2cca6e943ad7aa483c7a626535477ccf781c8fa23ce7453f250ee661277'                                   # FONTES.md §11
CAMPOS = ('fonte', 'rede', 'estação', 'latitude', 'longitude', 'altitude_do_cadastro_m', 'altitude_srtm_m', 'diferença_m', 'situação')
DO_CADASTRO, DO_BRDWGD = 'cadastro do sorteio', 'BR-DWGD (pr.npz)'
SEM_VALOR = ('sem SRTM', 'sem coordenada')
CORRIGIDOS = {('INMET convencional', '83490'): 463.0, ('INMET convencional', '83615'): 296.0}                 # PROTOCOLO_D39, LON-1 e LAT-4


def _linhas(caminho, sha):
    with open(caminho, 'rb') as f:
        dados = f.read()
    if hashlib.sha256(dados).hexdigest() != (sha or SHA256):
        raise ValueError(f'{os.path.basename(caminho)}: SHA-256 diferente do esperado')
    r = csv.DictReader(io.StringIO(dados.decode('utf-8'), newline=''))
    falta = [c for c in CAMPOS if c not in (r.fieldnames or ())]
    if falta:
        raise ValueError(f'{os.path.basename(caminho)}: coluna(s) faltando: {falta}')
    linhas = list(r)
    outras = sorted({x['fonte'] for x in linhas} - {DO_CADASTRO, DO_BRDWGD})
    if outras:
        raise ValueError(f'fonte desconhecida no arquivo do SRTM: {outras}')
    return linhas


def ler(caminho, sha=None):
    """({(rede, estação): altitude do SRTM em m, ou None}, {'lidas', 'ignoradas_BR-DWGD', 'sem_SRTM', 'pontos_corrigidos'})."""
    out, ignoradas, corrigidos = {}, 0, 0
    for x in _linhas(caminho, sha):
        if x['fonte'] == DO_BRDWGD:
            ignoradas += 1
            continue
        k, t = (x['rede'], x['estação']), (x['altitude_srtm_m'] or '').strip()
        if k in out:
            raise ValueError(f'estação repetida no arquivo do SRTM: {k}')
        if (t == '') != (x['situação'] in SEM_VALOR):
            raise ValueError(f'{k}: valor {t!r} e situação {x["situação"]!r} não combinam (só "sem SRTM" ou "sem coordenada" fica sem valor)')
        try:
            v = float(t) if t else None
        except ValueError:
            v = math.nan
        if v is not None and not math.isfinite(v):
            raise ValueError(f'{k}: altitude do SRTM que não é número: {t!r}')
        if k in CORRIGIDOS:
            v, corrigidos = CORRIGIDOS[k], corrigidos + 1
        out[k] = v
    return out, {'lidas': len(out), 'ignoradas_BR-DWGD': ignoradas, 'sem_SRTM': sum(v is None for v in out.values()), 'pontos_corrigidos': corrigidos}


def so_do_cadastro(caminho, destino, sha=None):
    """Grava em `destino` só as linhas do cadastro e devolve o SHA-256 dele. Publicar esse arquivo pede "pode" próprio do responsável."""
    linhas = [x for x in _linhas(caminho, sha) if x['fonte'] == DO_CADASTRO]
    if os.path.exists(destino):
        raise ValueError(f'{destino} já existe: não regravo')
    t = io.StringIO(newline='')
    w = csv.DictWriter(t, CAMPOS, extrasaction='ignore', lineterminator='\n')
    w.writeheader()
    w.writerows(linhas)
    dados = t.getvalue().encode('utf-8')
    with open(destino, 'xb') as f:
        f.write(dados)
    return hashlib.sha256(dados).hexdigest()
