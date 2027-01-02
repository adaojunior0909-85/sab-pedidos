"""[02/01/2027] Completa os anos que a ANA não respondeu em 5 telemétricas, pedindo em pedaços menores.

Pergunta do responsável em 02/01/2027 (12:35:38 UTC): "Esses anos faltantes para completar os 5125 tem alguma forma mais
forçado de fazer seu download?". Pede mês a mês; no mês que falha, dia a dia. Uma consulta por vez, com pausa. Mesmas
regras do baixar.py para resposta válida e registro. No LOG: só contagens, dias sem resposta e o motivo.

Cada pedaço pede um dia a mais no fim e guarda só os registros do pedaço: não depende de o serviço incluir o último dia.
Controle: o ano anterior da mesma estação, pedido inteiro e por mês; as contagens têm de bater.

Uso: python3 -B completar.py <pasta de saída>"""
import calendar
import datetime as dt
import gzip
import hashlib
import json
import os
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import baixar as B  # noqa: E402

FALTAM = (('16020200', 2023), ('20920080', 2021), ('61915005', 2025), ('74355000', 2023), ('75343000', 2022))
MAXIMO_SEGUIDAS = 40                                            # o mesmo limite do baixar.py: serviço fora
UM = dt.timedelta(1)


def pede_ana(codigo, ini, fim, espera=90, tentativas=2):
    """(texto ou None, motivo)."""
    url = (f'{B.C.API}/DadosHidrometeorologicos?codEstacao={int(codigo)}&dataInicio={ini:%d/%m/%Y}&dataFim={fim:%d/%m/%Y}')
    motivo = ''
    for _ in range(tentativas):
        time.sleep(1)
        try:
            with urllib.request.urlopen(url, timeout=espera) as r:
                return r.read().decode('utf-8', 'replace'), ''
        except urllib.error.HTTPError as e:
            motivo = f'HTTP {e.code}'
        except Exception as e:  # noqa: BLE001
            motivo = type(e).__name__
    return None, motivo


def por_que(s, motivo):
    if s is None:
        return motivo
    try:
        ET.fromstring(s.lstrip('\ufeff').encode('utf-8'))
    except ET.ParseError as e:
        return f'XML inválido ({e}), {len(s)} letras'
    return f'resposta de outro formato, {len(s)} letras'


def um_pedaco(codigo, ini, fim, pede):
    """(registros do pedaço, '') ou (None, motivo)."""
    s, motivo = pede(codigo, ini, fim + UM)
    if not B.resposta_valida(s):
        return None, por_que(s, motivo)
    return [(d, v) for d, v in B.registros(s) if ini.isoformat() <= d[:10] <= fim.isoformat()], ''


def completa_ano(codigo, ano, pede=pede_ana):
    """(registros em ordem de hora, [(dia, motivo)] sem resposta)."""
    regs, falhas, seguidas = [], [], 0
    for mes in range(1, 13):
        ini, fim = dt.date(ano, mes, 1), dt.date(ano, mes, calendar.monthrange(ano, mes)[1])
        r, motivo = um_pedaco(codigo, ini, fim, pede)
        if r is not None:
            regs += r
            seguidas = 0
            continue
        seguidas += 1
        d = ini
        while d <= fim:
            if seguidas >= MAXIMO_SEGUIDAS:
                falhas.append((d.isoformat(), 'parei: serviço fora'))
                return sorted(regs), falhas
            r, motivo = um_pedaco(codigo, d, d, pede)
            if r is None:                                       # o defeito pode ser do dia seguinte: pede só este dia
                s, outro = pede(codigo, d, d)
                so = [x for x in B.registros(s) if x[0][:10] == d.isoformat()] if B.resposta_valida(s) else []
                r, motivo = (so, '') if so else (None, outro or motivo)
            if r is None:
                falhas.append((d.isoformat(), motivo))
                seguidas += 1
            else:
                regs += r
                seguidas = 0
            d += UM
    return sorted(regs), falhas


def main(saida):
    os.makedirs(saida, exist_ok=True)
    with open(os.path.join(saida, 'manifesto_complemento.jsonl'), 'w', encoding='utf-8') as m:
        for codigo, ano in FALTAM:
            s, motivo = pede_ana(codigo, dt.date(ano, 1, 1), dt.date(ano, 12, 31), 180, 1)
            print(f'{codigo} {ano}: ano inteiro: {"respondeu" if B.resposta_valida(s) else por_que(s, motivo)}', flush=True)
            s, _ = pede_ana(codigo, dt.date(ano - 1, 1, 1), dt.date(ano - 1, 12, 31), 180)
            inteiro = len(B.registros(s)) if B.resposta_valida(s) else 'sem resposta'
            c, cf = completa_ano(codigo, ano - 1)
            print(f'  controle {ano - 1}: inteiro {inteiro}, por mês {len(c)}, dias sem resposta {len(cf)}', flush=True)
            regs, falhas = completa_ano(codigo, ano)
            texto = 'DataHora,precipitacao_mm\n' + ''.join(f'{d},{v}\n' for d, v in regs)
            nome = f'{codigo}_{ano}.csv.gz'
            with open(os.path.join(saida, nome), 'wb') as f:
                f.write(gzip.compress(texto.encode('utf-8'), mtime=0))
            m.write(json.dumps({'estação': codigo, 'ano': ano, 'registros': len(regs), 'dias_sem_resposta': falhas, 'arquivo': nome,
                                'sha256_arquivo': B.sha_arquivo(os.path.join(saida, nome)),
                                'sha256_texto': hashlib.sha256(texto.encode('utf-8')).hexdigest()}, ensure_ascii=False) + '\n')
            m.flush()
            print(f'  {ano} em pedaços: {len(regs)} registros em {len({d[:10] for d, _ in regs})} dias; '
                  f'dias sem resposta: {len(falhas)} {falhas[:5]}', flush=True)


if __name__ == '__main__':
    main(sys.argv[1])
