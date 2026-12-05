# UM PEDIDO POR VEZ AO EARTH ENGINE (regra do responsável, 04/12/2026 ~23h, Brasília): "se eu preciso buscar 5000
# dados, que rode 1 por vez fazendo o download e nao da forma que esta sendo feito enviando todos os pedidos, pois esta
# estourando o limite de memoria". Cada item (ponto, pixel, estação, bacia, mês...) é UM pedido: pede, baixa, guarda e
# só então pede o próximo. Retomável: o que já foi baixado fica no CSV e não é pedido de novo; TEMPO_MAX_MIN limita
# (sai com código 3 para a fila chamar de novo).
#     from um_por_vez import baixar
#     df = baixar(itens, pedir, 'saida.csv', chave=lambda it: (it['id'], it['mes']))
import os
import time

import pandas as pd

ESPERAS = (10, 30, 60, 120)          # segundos entre tentativas do mesmo item


def baixar(itens, pedir, arq, chave, guardar_cada=25, limite=None, log=print):
    """itens: lista; pedir(item) -> dict (uma linha) ou lista de dicts; chave(item) -> tupla dos campos-chave.
    Devolve o DataFrame com tudo o que foi baixado (antes e agora)."""
    limite = limite or time.time() + 60 * float(os.environ.get('TEMPO_MAX_MIN') or 1e9)
    feito = pd.read_csv(arq) if os.path.exists(arq) else pd.DataFrame()
    ja = set()
    campos = None
    novos, ok, falhas = [], 0, 0
    for it in itens:
        k = chave(it)
        if campos is None:
            campos = list(k.keys()) if isinstance(k, dict) else None
        if not feito.empty and campos:
            if not ja:
                ja = set(map(tuple, feito[campos].astype(str).to_numpy()))
            if tuple(str(v) for v in k.values()) in ja:
                continue
        if time.time() > limite - 5 * 60:
            _guardar(feito, novos, arq)
            log(f'Tempo desta vez acabou ({ok} itens baixados agora); a próxima rodada retoma.')
            raise SystemExit(3)
        r = None
        for i, espera in enumerate((0,) + ESPERAS):
            if espera:
                time.sleep(espera)
            try:
                r = pedir(it)
                break
            except Exception as e:  # noqa: BLE001
                log(f'   {k}: tentativa {i + 1} falhou ({str(e)[:120]})')
        if r is None:
            falhas += 1
            continue
        for linha in (r if isinstance(r, list) else [r]):
            novos.append({**(k if isinstance(k, dict) else {}), **linha})
        ok += 1
        if ok % guardar_cada == 0:
            feito = _guardar(feito, novos, arq)
            novos = []
            log(f'   {ok} itens baixados nesta rodada')
    feito = _guardar(feito, novos, arq)
    log(f'Download um por vez: {ok} itens agora, {falhas} sem resposta depois de {len(ESPERAS) + 1} tentativas.')
    return feito


def _guardar(feito, novos, arq):
    if not novos:
        return feito
    d = pd.concat([feito, pd.DataFrame(novos)], ignore_index=True)
    d.to_csv(arq, index=False)
    return d
