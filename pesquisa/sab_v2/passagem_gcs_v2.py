"""[27/12/2026] O bucket só de passagem da gravação do SAB_V2 (nº 416, 489 e 503): o envio de cada mês, a parada pela estimativa que o responsável viu e a
limpeza depois da conferência. COM A TRAVA DO gravar_v2_ee LIGADA; este arquivo não é o "pode gravar" e só rodou com bucket de mentira.
Além das duas travas do gravar_v2_ee, nada sobe nem é apagado sem o AUTORIZACAO_BUCKET.json, nesta pasta, que não existe no repositório: o nome do bucket, o
destino, as operações de envio e os GB que ele viu na estimativa, e as palavras dele, que começam por "pode usar o bucket", por "pode apagar os temporários" e por
"aceito a grade sem cifra no bucket" (nº 489 e 503), com a data.
  - o bucket tem de ser do projeto do SAB: o número de projeto dele é comparado com o da conta de armazenamento do projeto; sem a resposta, para (nº 531);
  - o bucket tem de ser o combinado: região us-central1, padrão, sem acesso público, acesso uniforme, vazio, sem Autoclass e sem exclusão reversível, versão nem retenção (que cobrariam
    pelo que já foi apagado); se não for, para antes do 1º envio;
  - antes de cada envio, conta: passar das operações ou dos GB vistos para tudo (nº 416, item 4). O envio que falha também conta;
  - só apaga objeto que ESTE programa enviou, na mesma geração, e só depois de a imagem do Earth Engine conferir com a montagem; nunca apaga o bucket. Se o mês
    falhar, os arquivos ficam e a mensagem diz quais.
Leitura declarada (⚠): as leituras que o Earth Engine faz do bucket não são contadas aqui, porque o programa não as vê.
Quem chama entrega o cliente (google.cloud.storage.Client) e o ee."""
import json
import math
import os
import re

import gravar_v2_ee as G

AUTORIZACAO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'AUTORIZACAO_BUCKET.json')
CAMPOS = {'bucket', 'destino', 'envios', 'gb', 'palavras', 'palavras_apagar', 'palavras_sem_cifra', 'quando_utc'}
# lidos em 27/12/2026 em cloud.google.com/storage/pricing e docs.cloud.google.com/free/docs/free-cloud-features; conferir de novo antes do ensaio
PRECOS = {'envio_por_mil': 0.005, 'gb_mes': 0.02, 'gb_saida': 0.02, 'envios_de_graca': 5000, 'gb_mes_de_graca': 5, 'gb_saida_de_graca': 100}


def estimativa(meses, gb_por_mes, dias_no_bucket=1.0, meses_a_mais=0, rodadas=1, precos=None):
    """O que mostrar a ele antes de subir: envios, GB e US$, com e sem a faixa de graça. Supõe que cada mês fica `dias_no_bucket` dias. `gb_por_mes`: medir nos GeoTIFF do
    gravar_v2_ee.preparar_mes (sem comprimir, são 134 GB nos 780 meses); `meses_a_mais`: o ensaio e os meses
    repetidos; `rodadas`: cada Passagem criada faz uma listagem, que conta 1 operação."""
    p, envios, gb = precos or PRECOS, 2 * (meses + meses_a_mais) + rodadas, (meses + meses_a_mais) * gb_por_mes
    parado = gb * dias_no_bucket / 30
    conta = lambda graca: round(max(envios - graca * p['envios_de_graca'], 0) / 1000 * p['envio_por_mil'] + max(parado - graca * p['gb_mes_de_graca'], 0) * p['gb_mes']  # noqa: E731
                                + max(gb - graca * p['gb_saida_de_graca'], 0) * p['gb_saida'], 2)
    return {'envios': envios, 'gb': math.ceil(gb * 10) / 10, 'US$': conta(1), 'US$ sem a faixa de graça': conta(0)}


def autorizacao():
    try:
        with open(AUTORIZACAO, encoding='utf-8') as f:
            a = json.load(f)
    except (OSError, ValueError) as e:
        raise G.ErroGravar(f'bucket: sem arquivo de autorização legível ({type(e).__name__})') from None
    if not isinstance(a, dict) or set(a) != CAMPOS:
        raise G.ErroGravar(f'bucket: autorização com campos diferentes de {sorted(CAMPOS)}')
    if not str(a['palavras']).strip().lower().startswith('pode usar o bucket'):
        raise G.ErroGravar('bucket: as palavras da autorização não começam por "pode usar o bucket"')
    if not str(a['palavras_apagar']).strip().lower().startswith('pode apagar os temporários'):
        raise G.ErroGravar('bucket: sem as palavras dele para apagar os temporários; nada sobe')
    if not str(a['palavras_sem_cifra']).strip().lower().startswith('aceito a grade sem cifra no bucket'):
        raise G.ErroGravar('bucket: sem o aceite dele da grade sem cifra no bucket; nada sobe')
    if type(a['envios']) is not int or a['envios'] < 1 or type(a['gb']) not in (int, float) or not 0 < a['gb'] < 1e4:
        raise G.ErroGravar('bucket: a autorização tem de trazer os envios e os GB que ele viu na estimativa')
    if not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', str(a['quando_utc'])):
        raise G.ErroGravar('bucket: quando_utc fora de AAAA-MM-DDTHH:MM:SSZ')
    return a


def confere_bucket(b):
    """ErroGravar se o bucket não é o combinado."""
    regras = {'região us-central1': str(b.location).upper() == 'US-CENTRAL1', 'armazenamento padrão': b.storage_class == 'STANDARD',
              'acesso público bloqueado': b.iam_configuration.public_access_prevention == 'enforced',
              'acesso uniforme': b.iam_configuration.uniform_bucket_level_access_enabled is True,
              'sem Autoclass': not getattr(b, 'autoclass_enabled', False), 'exclusão reversível desligada': not getattr(b.soft_delete_policy, 'retention_duration_seconds', None),
              'sem versões': not b.versioning_enabled, 'sem retenção': not b.retention_period and not b.default_event_based_hold}
    ruins = [k for k, ok in regras.items() if not ok]
    if ruins:
        raise G.ErroGravar(f'bucket {b.name}: não está como combinado; falta: {", ".join(ruins)}')


def confere_dono(cliente, balde):
    """ErroGravar se o bucket não é do projeto do SAB. O número do projeto vem da conta de armazenamento dele (service-NÚMERO@…), e não fica no repositório."""
    try:
        numero = re.match(r'service-(\d+)@', cliente.get_service_account_email(project=G.PROJETO)).group(1)
    except Exception as e:  # noqa: BLE001
        raise G.ErroGravar(f'bucket: não consegui conferir de que projeto é o bucket ({type(e).__name__}); nada sobe') from None
    if str(balde.project_number) != numero:
        raise G.ErroGravar(f'bucket {balde.name}: não é do projeto {G.PROJETO}; nada sobe')


class Passagem:
    """Uma rodada de envios. `ja`: (envios, GB) das rodadas de antes, para o limite valer para a gravação inteira."""

    def __init__(self, cliente, destino, ano, ja):
        G.exigir_pode_gravar(destino, ano, False)
        self.a, self.destino, self.ano = autorizacao(), destino, ano
        if not (isinstance(ja, (tuple, list)) and len(ja) == 2 and type(ja[0]) is int and ja[0] >= 0 and type(ja[1]) in (int, float) and 0 <= ja[1] < 1e4):
            raise G.ErroGravar(f'bucket: rodadas de antes {ja!r}: diga (envios, GB), ou (0, 0.0) na primeira')
        self.balde = cliente.get_bucket(self.a['bucket'])
        if self.a['destino'] != destino:
            raise G.ErroGravar(f'bucket: autorização para {self.a["destino"]!r}, pedido {destino!r}')
        confere_bucket(self.balde)
        confere_dono(cliente, self.balde)
        sobrou = [b.name for b in self.balde.list_blobs(max_results=5)]                 # o que uma rodada interrompida deixou
        if sobrou:
            raise G.ErroGravar(f'bucket: não está vazio ({sobrou}); o responsável confere e apaga antes de seguir')
        self.envios, self.gb, self.meus, self.duvida = ja[0] + 1, ja[1], {}, set()         # a lista acima também é operação paga
        self.conferidos = set()

    def enviar(self, local, objeto):
        G.exigir_pode_gravar(self.destino, int(os.path.basename(local)[7:11]), False)
        gb = os.path.getsize(local) / 1e9
        if self.envios + 1 > self.a['envios'] or self.gb + gb > self.a['gb']:
            raise G.ErroGravar(f'bucket: o próximo envio passaria do que o responsável viu ({self.a["envios"]} envios e {self.a["gb"]} GB); '
                               f'até aqui, {self.envios} e {self.gb:.2f}. Mostrar a ele e parar')
        self.envios, self.gb = self.envios + 1, self.gb + gb
        b = self.balde.blob(objeto)
        self.duvida.add(objeto)
        self.conferidos.discard(objeto)
        b.upload_from_filename(local, if_generation_match=0)
        if type(b.generation) is not int:
            raise G.ErroGravar(f'bucket: {objeto} subiu sem número de geração')
        self.meus[objeto] = b.generation
        self.duvida.discard(objeto)
        return f'gs://{self.balde.name}/{objeto}'

    def limpar(self, objetos):
        """Apaga do bucket só os objetos dados, que têm de ser desta rodada."""
        G.exigir_pode_gravar(self.destino, self.ano, False)
        fora = [o for o in objetos if o not in self.meus]
        if fora:
            raise G.ErroGravar(f'bucket: {fora} não foi enviado por esta rodada; não apago')
        cedo = [o for o in objetos if o not in self.conferidos]
        if cedo:
            raise G.ErroGravar(f'bucket: {cedo}: o mês ainda não foi conferido no Earth Engine; não apago')
        falhas = {}
        for o in objetos:
            try:
                self.balde.blob(o).delete(if_generation_match=self.meus[o])
                del self.meus[o]
            except Exception as e:  # noqa: BLE001
                falhas[o] = type(e).__name__
        if falhas:
            raise G.ErroGravar(f'bucket: não confirmei a exclusão de {falhas}; confira no bucket')


def gravar_mes(ee, img, passagem, pasta, **k):
    """gravar_v2_ee.gravar_mes pelo bucket, e a limpeza do mês, só depois de a imagem gravada conferir inteira."""
    antes = set(passagem.meus)
    novos = lambda: sorted(set(passagem.meus) - antes)  # noqa: E731
    try:
        r = G.gravar_mes(ee, img, passagem.destino, passagem.enviar, pasta, **k)
        if r.get('conferida') is not True:
            raise G.ErroGravar('a gravação voltou sem a conferência')
    except Exception as e:  # noqa: BLE001
        raise G.ErroGravar(f'{type(e).__name__}: {e}; ficaram no bucket: {novos()}; podem ter ficado: {sorted(passagem.duvida)}; '
                           f'até aqui, {passagem.envios} envios e {passagem.gb:.4f} GB') from e
    passagem.conferidos.update(novos())
    try:
        passagem.limpar(novos())
    except Exception as e:  # noqa: BLE001
        raise G.ErroGravar(f'o mês está gravado e conferido no Earth Engine; só a limpeza falhou: {e}; sem exclusão confirmada: {novos()}; '
                           f'até aqui, {passagem.envios} envios e {passagem.gb:.4f} GB') from e
    return r
