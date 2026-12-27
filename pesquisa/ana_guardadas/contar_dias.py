"""[27/12/2026] Só conta, por estação, quantos dias com precipitação a ANA telemétrica entrega de 2000 a 2025, para os locais da rede guardada
do D39 que só têm estação telemétrica (pergunta do responsável na conversa do artigo). Não calcula erro nenhum, não lê o SAB, não muda a lista
guardada nem a validação cruzada, e não grava no repositório nem no Earth Engine. Fica fora de pesquisa/sab_v2: não entra na chave da P7.
"Dia com 22 h": 22 ou mais horas diferentes com valor (a mesma contagem do v19r; aqui é só descrição, não é regra de qualidade).
Uso: python3 -B contar_dias.py <saida.csv>"""
import csv
import json
import os
import re
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
API = 'https://telemetriaws1.ana.gov.br/ServiceANA.asmx'
REDE = 'pesquisa/resultados_d39/rede_guardada_20261222T105857Z.json'
ADMISSAO = 'pesquisa/resultados_d39/admissao_20261222T105857Z.csv'
ANOS = range(2000, 2026)
CONTROLE = 2026                                  # pedido junto, só para saber que o serviço responde pela estação; não entra na contagem
MAXIMO_SEGUIDAS = 20                             # anos seguidos sem resposta válida: o serviço está fora do ar; a rodada para
COLUNAS = ('estação', 'dias_com_valor', 'dias_22h', 'dias_2026_controle', 'anos_sem_resposta')


def campo(x, k):
    m = re.search(f'<{k}>(.*?)</{k}>', x, re.S)
    return m.group(1).strip() if m else ''


def dias_com_horas(xml, até='2025-12-31'):
    """{'AAAA-MM-DD': {horas com valor de precipitação}}, só até `até`."""
    dias = {}
    for x in re.findall(r'<DadosHidrometereologicos[^>]*>(.*?)</DadosHidrometereologicos>', xml, re.S):
        dh, precip = campo(x, 'DataHora'), campo(x, 'Chuva')                      # 'Chuva' é o nome do campo no serviço da ANA
        if not precip:
            continue
        if not re.match(r'\d{4}-\d{2}-\d{2} \d{2}:', dh):
            raise ValueError(f'DataHora noutro formato: {dh!r}')
        if dh[:10] > até:
            continue
        dias.setdefault(dh[:10], set()).add(dh[11:13])
    return dias


def resume(dias):
    # só contagens: é o que o responsável autorizou sair (cartão de 27/12: "só a contagem de dias por estação"), sem datas
    return {'dias_com_valor': len(dias),
            'dias_22h': sum(len(h) >= 22 for h in dias.values())}


def so_telemetricas(rede, admissao):
    """Os códigos dos locais guardados em que todas as estações são da ANA telemétrica."""
    redes = {}
    for x in admissao:
        redes.setdefault(x['estação'], set()).add(x['rede'])
    out = []
    for local in rede['rede_guardada']['guardados']:
        if set().union(*[redes.get(e, {'?'}) for e in local['estações']]) == {'ANA telemétrica'}:
            out += local['estações']
    return out


def baixar(url, tentativas=4):
    import urllib.request
    for t in range(tentativas):
        try:
            with urllib.request.urlopen(url, timeout=180) as r:
                return r.read().decode('utf-8', 'replace')
        except Exception:  # noqa: BLE001
            time.sleep(5 * (t + 1))
    return None


class Servico:
    """Conta os anos seguidos sem resposta válida, entre estações."""

    def __init__(self):
        self.seguidas = 0

    def ano(self, pede, codigo, ano):
        """O XML do ano, ou None. "Sem registro" só vale como "sem dados" se a resposta disser 'Sem dados'."""
        # o serviço só responde com o código sem os zeros à esquerda (conferido em 09/12)
        s = pede(f'{API}/DadosHidrometeorologicos?codEstacao={int(codigo)}&dataInicio=01/01/{ano}&dataFim=31/12/{ano}')
        if s is None or ('<DadosHidrometereologicos' not in s and 'Sem dados' not in s):
            self.seguidas += 1
            if self.seguidas >= MAXIMO_SEGUIDAS:
                raise SystemExit(f'{MAXIMO_SEGUIDAS} anos seguidos sem resposta válida do serviço da ANA; parei')
            return None
        self.seguidas = 0
        return s


def uma_estacao(codigo, pede=baixar, anos=ANOS, servico=None):
    servico = servico or Servico()
    dias, sem_resposta = {}, []
    for ano in anos:
        s = servico.ano(pede, codigo, ano)
        if s is None:
            sem_resposta.append(ano)
            continue
        for d, horas in dias_com_horas(s).items():
            dias.setdefault(d, set()).update(horas)
    s = servico.ano(pede, codigo, CONTROLE)
    controle = '' if s is None else len(dias_com_horas(s, até=f'{CONTROLE}-12-31'))
    return {'estação': codigo, **resume(dias), 'dias_2026_controle': controle, 'anos_sem_resposta': sem_resposta}


def conta(codigos, pede, grava, anos=ANOS):
    servico, linhas = Servico(), []
    for i, c in enumerate(codigos, 1):
        r = uma_estacao(c, pede, anos, servico)
        linhas.append(r)
        grava(r)
        print(f"{i:2d}/{len(codigos)} {c}: {r['dias_22h']} dias com 22 h, {r['dias_com_valor']} com algum valor"
              f" | controle 2026: {r['dias_2026_controle']} dias | anos sem resposta: {len(r['anos_sem_resposta'])}", flush=True)
    return linhas


def main(saida):
    with open(os.path.join(REPO, REDE), encoding='utf-8') as f:
        rede = json.load(f)
    with open(os.path.join(REPO, ADMISSAO), encoding='utf-8') as f:
        codigos = so_telemetricas(rede, list(csv.DictReader(f)))
    if len(codigos) != 64:
        raise SystemExit(f'esperava 64 estações, achei {len(codigos)}')
    with open(saida, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, COLUNAS, lineterminator='\n')
        w.writeheader()

        def grava(r):
            w.writerow(dict(r, anos_sem_resposta=' '.join(map(str, r['anos_sem_resposta']))))
            f.flush()
        linhas = conta(codigos, baixar, grava)
    for minimo in (1, 365, 1095, 1825):
        print(f'estações com {minimo} ou mais dias completos até 2025: {sum(r["dias_22h"] >= minimo for r in linhas)} de 64')
    print(f"estações com algum ano sem resposta: {sum(bool(r['anos_sem_resposta']) for r in linhas)} de 64")
    print(f"estações sem nenhum dia no controle de 2026 (desconfiar do zero delas): {sum(r['dias_2026_controle'] in (0, '') for r in linhas)} de 64")


if __name__ == '__main__':
    main(sys.argv[1])
