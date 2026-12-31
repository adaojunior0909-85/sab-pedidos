"""[31/12/2026] Baixa o histórico (2000 a 2025) de precipitação das estações telemétricas da ANA.

Autorização do responsável (31/12/2026, conversa do artigo): "Pode baixar telemétricas", sobre o texto "preparar e rodar no
GitHub a baixa do histórico [...] guardando os dados com SHA-256, sem entrar na grade nem na validação cruzada. Não é o
'pode gravar'."

Só baixa e guarda, como o serviço entrega (DataHora e o valor de precipitação, em mm no intervalo, sem controle de
qualidade). Não calcula erro, não lê o SAB, não muda a lista congelada nem a validação cruzada, não grava no repositório
nem no Earth Engine. Fica fora de pesquisa/sab_v2 (não entra na chave da validação cruzada).

As 64 estações ANA telemétricas dos locais guardados que só têm telemétrica NÃO são pedidas (PROTOCOLO_D39, nota do
nº 511, itens 3 e 10: serão baixadas no próprio teste, e as séries não saem da máquina). As outras telemétricas de locais
guardados são baixadas e marcadas "local_guardado" no manifesto: numa rodada nova, o local segue fora da grade.

No GitHub a saída só sobe cifrada (AES-256, segredo SENHA_CAMADAS): o repositório é público.

Uso: python3 -B baixar.py <parte: 0 a total-1> <total de partes> <pasta de saída> [pasta com as tentativas anteriores]
Saída: estacoes/<código>.csv.gz e manifesto_p<parte>_t<tentativa>.jsonl (SHA-256 de cada resposta e de cada arquivo).
Termina com código 1 se alguma estação ficou por fazer (prazo ou serviço fora) ou com algum ano sem resposta: rodar de novo a parte."""
import concurrent.futures
import csv
import gzip
import hashlib
import json
import os
import re
import shutil
import sys
import threading
import time
import xml.etree.ElementTree as ET

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'ana_guardadas'))
import contar_dias as C  # noqa: E402  (endereço do serviço, pedido com 4 tentativas e a lista das 64)

ANOS = range(2000, 2026)
SIMULTANEAS = 4                      # FONTES_E_DOWNLOADS §3: no máximo 4 consultas ao mesmo tempo
MAXIMO_SEGUIDAS = 40                 # §3: 40 sem resposta seguidas = serviço fora: parar
PRAZO_MIN = 300                      # para sozinho antes do limite do trabalho no GitHub e sobra tempo para cifrar


def estacoes(rede, admissao):
    """(lista ordenada [(código, camada, local_guardado)], as 64 que ficam de fora). Camada A primeiro."""
    tel = {x['estação']: x['camada'] for x in admissao if x['rede'] == 'ANA telemétrica' and x['camada'] != 'FORA'}
    guardadas = {e for local in rede['rede_guardada']['guardados'] for e in local['estações']}
    fora = set(C.so_telemetricas(rede, admissao))
    lista = sorted((tel[c], c) for c in set(tel) - fora)
    return [(c, camada, c in guardadas) for camada, c in lista], fora


def da_parte(lista, parte, total):
    """Fatias seguidas, que juntas dão a lista inteira, uma vez cada."""
    n = len(lista)
    return lista[parte * n // total:(parte + 1) * n // total]


def resposta_valida(s):
    """XML inteiro (resposta cortada não passa) com registros ou com o aviso 'Sem dados'."""
    if s is None:
        return False
    try:
        ET.fromstring(s.lstrip('\ufeff').encode('utf-8'))
    except ET.ParseError:
        return False
    return '<DadosHidrometereologicos' in s or 'Sem dados' in s


def registros(s):
    """[(DataHora, valor)] como o serviço entrega; registro sem valor de precipitação não conta."""
    out = []
    for x in re.findall(r'<DadosHidrometereologicos[^>]*>(.*?)</DadosHidrometereologicos>', s, re.S):
        valor = C.campo(x, 'Chuva')                                       # 'Chuva' é o nome do campo no serviço da ANA
        if valor:
            out.append((C.campo(x, 'DataHora'), valor))
    return out


class Estado:
    """Contas divididas entre as consultas simultâneas."""

    def __init__(self, prazo_s, agora=time.monotonic):
        self.trava = threading.Lock()
        self.fim = agora() + prazo_s
        self.agora = agora
        self.seguidas = 0
        self.servico_fora = False
        self.sem_resposta = self.invalidas = 0       # para o LOG: nada veio x veio, mas cortado ou de outro formato

    def resposta(self, valida, veio=True):
        with self.trava:
            self.sem_resposta += not veio
            self.invalidas += veio and not valida
            self.seguidas = 0 if valida else self.seguidas + 1
            if self.seguidas >= MAXIMO_SEGUIDAS:
                self.servico_fora = True

    def parar(self):
        return self.servico_fora or self.agora() > self.fim


def uma_estacao(codigo, camada, guardado, pasta, pede, estado, anos=ANOS):
    """Grava o arquivo da estação e devolve a linha do manifesto; None se parou no meio (nada fica pela metade)."""
    destino = os.path.join(pasta, 'estacoes', f'{codigo}.csv.gz')
    tmp = destino + '.parte'
    por_ano, total = {}, 0
    with open(tmp, 'wb') as cru, gzip.GzipFile(filename='', mode='wb', fileobj=cru, mtime=0) as z:
        z.write(b'DataHora,precipitacao_mm\n')
        for ano in anos:
            if estado.parar():
                break
            # o serviço só responde com o código sem os zeros à esquerda (conferido em 09/12)
            s = pede(f'{C.API}/DadosHidrometeorologicos?codEstacao={int(codigo)}&dataInicio=01/01/{ano}&dataFim=31/12/{ano}')
            valida = resposta_valida(s)
            estado.resposta(valida, s is not None)
            if not valida:
                por_ano[str(ano)] = {'situação': 'sem resposta'}
                continue
            regs = registros(s)
            z.write(''.join(f'{d},{v}\n' for d, v in regs).encode('utf-8'))
            total += len(regs)
            por_ano[str(ano)] = {'situação': 'dados' if regs else 'sem dados',
                                 'sha256_resposta': hashlib.sha256(s.encode('utf-8')).hexdigest(), 'registros': len(regs)}
    if len(por_ano) != len(anos):
        os.remove(tmp)
        return None
    linha = {'estação': codigo, 'camada': camada, 'local_guardado': guardado, 'registros': total, 'anos': por_ano,
             'arquivo': None, 'sha256_arquivo': None}
    if total:
        os.replace(tmp, destino)
        linha['arquivo'] = f'estacoes/{codigo}.csv.gz'
        linha['sha256_arquivo'] = sha_arquivo(destino)
    else:
        os.remove(tmp)
    return linha


def completa(linha):
    return all(a['situação'] != 'sem resposta' for a in linha['anos'].values())


def sha_arquivo(caminho):
    with open(caminho, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def ja_feitas(anteriores, pasta):
    """Traz das tentativas anteriores (uma pasta por tentativa) as estações completas cujo arquivo bate com o SHA-256."""
    feitas = {}
    if not anteriores or not os.path.isdir(anteriores):
        return feitas
    for tentativa in sorted(os.listdir(anteriores)):
        origem = os.path.join(anteriores, tentativa)
        for nome in sorted(os.listdir(origem)) if os.path.isdir(origem) else []:
            if not re.fullmatch(r'manifesto_p\d+_t\d+\.jsonl', nome):
                continue
            with open(os.path.join(origem, nome), encoding='utf-8') as f:
                for x in f:
                    try:
                        linha = json.loads(x)
                    except ValueError:                           # linha cortada por uma parada no meio
                        continue
                    if not completa(linha):
                        continue
                    if linha['arquivo']:
                        de, para = os.path.join(origem, linha['arquivo']), os.path.join(pasta, linha['arquivo'])
                        if not os.path.exists(de) or sha_arquivo(de) != linha['sha256_arquivo']:
                            continue
                        shutil.copyfile(de, para)
                    feitas[linha['estação']] = linha
    return feitas


def baixa_parte(lista, pasta, nome_manifesto, pede=C.baixar, estado=None, anos=ANOS, anteriores=None):
    """Devolve (linhas completas ou não, códigos por fazer)."""
    estado = estado or Estado(PRAZO_MIN * 60)
    os.makedirs(os.path.join(pasta, 'estacoes'), exist_ok=True)
    antes = ja_feitas(anteriores, pasta)
    linhas = {c: antes[c] for c, _, _ in lista if c in antes}
    falta = [x for x in lista if x[0] not in linhas]
    trava = threading.Lock()
    with open(os.path.join(pasta, nome_manifesto), 'w', encoding='utf-8') as manifesto:
        def anota(linha):
            manifesto.write(json.dumps(linha, ensure_ascii=False) + '\n')
            manifesto.flush()
        for linha in linhas.values():
            anota(linha)

        def faz(x):
            if estado.parar():
                return
            linha = uma_estacao(*x, pasta, pede, estado, anos)
            if linha is None:
                return
            with trava:
                linhas[linha['estação']] = linha
                anota(linha)
                if len(linhas) % 25 == 0:                                   # o LOG mostra só contagens
                    print(f'{len(linhas)} de {len(lista)} estações | com dados: {sum(bool(v["registros"]) for v in linhas.values())}',
                          flush=True)
        with concurrent.futures.ThreadPoolExecutor(SIMULTANEAS) as pool:
            list(pool.map(faz, falta))
    return linhas, [c for c, _, _ in lista if c not in linhas]


def pendencia(linhas, falta, servico_fora):
    """O que ficou faltando (a parte termina com código 1), ou None."""
    incompletas = sum(not completa(v) for v in linhas.values())
    partes = []
    if falta:
        motivo = 'o serviço da ANA parou de responder' if servico_fora else 'acabou o prazo'
        partes.append(f'{len(falta)} estações por fazer ({motivo})')
    if incompletas:
        partes.append(f'{incompletas} estações com algum ano sem resposta')
    return f'ficaram {" e ".join(partes)}; rodar de novo esta parte' if partes else None


def main(parte, total, pasta, anteriores=None):
    with open(os.path.join(C.REPO, C.REDE), encoding='utf-8') as f:
        rede = json.load(f)
    with open(os.path.join(C.REPO, C.ADMISSAO), encoding='utf-8') as f:
        lista, fora = estacoes(rede, list(csv.DictReader(f)))
    if (len(lista), len(fora)) != (5125, 64):
        raise SystemExit(f'lista diferente da conferida: {len(lista)} a baixar e {len(fora)} de fora (esperava 5125 e 64)')
    fatia = da_parte(lista, parte, total)
    print(f'parte {parte + 1} de {total}: {len(fatia)} estações de {len(lista)}; anos {ANOS.start} a {ANOS.stop - 1}', flush=True)
    estado = Estado(PRAZO_MIN * 60)
    linhas, falta = baixa_parte(fatia, pasta, f'manifesto_p{parte}_t{os.environ.get("GITHUB_RUN_ATTEMPT", "1")}.jsonl', estado=estado,
                               anteriores=anteriores)
    print(f'estações feitas: {len(linhas)} de {len(fatia)}; com dados: {sum(bool(v["registros"]) for v in linhas.values())}; '
          f'registros: {sum(v["registros"] for v in linhas.values())}')
    print(f'consultas sem resposta: {estado.sem_resposta}; respostas cortadas ou de outro formato: {estado.invalidas}')
    texto = pendencia(linhas, falta, estado.servico_fora)
    if texto:
        raise SystemExit(texto)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), *sys.argv[3:5])
