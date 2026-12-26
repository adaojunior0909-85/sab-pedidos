"""Hora de início e fim de cada etapa da rodada da fase 1 do D39, no LOG e no RESUMO_RODADA.json (nº 429). Escrito depois do teste teste_tempo_d39.py.

[24/12/2026] "Pode" do responsável de 24/12/2026, 21:50:37 UTC: "(1) mostrar no LOG a hora de início e fim de cada etapa do teste das camadas e da P1-P6;
(2) se o tempo acabar, gravar mesmo assim o RESUMO_RODADA.json, dizendo o que terminou e onde parou". Não faz conta nenhuma com os dados.

  etapa(nome)   bloco `with`: uma etapa grande (leitura, teste das camadas, P1-P6);
  passo(nome)   dentro de uma etapa: fecha o passo anterior dela e abre este; o último fecha com a etapa. Sem etapa aberta (quem chama o encadeamento fora
                da rodada, como os testes), não faz nada;
  parou()       uma parada do protocolo dentro da etapa: ela e o passo aberto fecham como interrompidos, e não como terminados.
A hora do LOG é a de Brasília (UTC−3). Só o processo principal da rodada marca etapas.
⚠ O LOG é público, e a decisão das camadas só sai da máquina cifrada (nota de 25/12/2026 no PROTOCOLO_D39): nenhum nome de etapa pode dizer o que foi aprovado. Por isso, depois das métricas de cada fonte
sozinha, tudo o que depende da decisão fica numa etapa só. A duração das etapas ainda pode dar uma pista fraca. [26/12/2026] O CONTAGEM_SERIES.csv
fica na máquina: não sai mais nos resumos.
"""
import contextlib
import time
from datetime import datetime, timedelta, timezone

BRASILIA = timezone(timedelta(hours=-3))
ANTES = 'antes da primeira etapa'

_feitas, _abertas, _avisa, _caiu = [], [], None, None


def comeca(avisa=None):
    """Zera as marcas. `avisa`: função sem argumentos, chamada a cada início e fim de etapa."""
    global _avisa, _caiu
    _feitas.clear()
    _abertas.clear()
    _avisa, _caiu = avisa, None


def etapas():
    """[{'etapa', 'início', 'fim' (None = não acabou), 'segundos', 'terminou'}], na ordem de início."""
    return [{k: v for k, v in e.items() if not k.startswith('_')} for e in _feitas]


def terminadas():
    return [e['etapa'] for e in _feitas if e['terminou']]


def onde():
    """O lugar da rodada: a etapa aberta mais de dentro, aquela em que um erro saiu ou, entre duas, 'depois de' a última."""
    if _abertas:
        return _abertas[-1]['etapa']
    if _caiu is not None:
        return _caiu
    prontas = [e for e in _feitas if e['fim'] is not None]
    return 'depois de ' + max(prontas, key=lambda e: e['_ordem'])['etapa'] if prontas else ANTES


def _abre(nome, é_passo):
    global _caiu
    agora = datetime.now(BRASILIA)
    pai = _abertas[-1]['etapa'] + ' > ' if _abertas else ''
    e = {'etapa': pai + nome, 'início': agora.isoformat(timespec='seconds'), 'fim': None, 'segundos': None, 'terminou': False,
         '_t': time.monotonic(), '_passo': é_passo, '_ordem': 0, '_parou': False}
    _caiu = None
    _feitas.append(e)
    _abertas.append(e)
    print(f"{agora:%H:%M:%S} início: {e['etapa']}", flush=True)
    if _avisa is not None:
        _avisa()


def _fecha(terminou=True):
    e = _abertas.pop()
    terminou = terminou and not e['_parou']
    agora = datetime.now(BRASILIA)
    seg = time.monotonic() - e['_t']
    e.update(fim=agora.isoformat(timespec='seconds'), segundos=round(seg, 1), terminou=terminou, _ordem=1 + max(x['_ordem'] for x in _feitas))
    print(f"{agora:%H:%M:%S} {'fim' if terminou else 'interrompida'}: {e['etapa']} ({seg / 60:.1f} min)", flush=True)
    if _avisa is not None:
        _avisa()


@contextlib.contextmanager
def etapa(nome):
    global _caiu
    n = len(_abertas)
    _abre(nome, False)
    certo = False
    try:
        yield
        certo = True
    finally:
        lugar = onde()
        while len(_abertas) > n:
            _fecha(certo)
        if not certo:
            _caiu = _caiu or lugar


def passo(nome):
    if not _abertas:
        return
    if _abertas[-1]['_passo']:
        _fecha()
    _abre(nome, True)


def parou():
    for e in _abertas:
        e['_parou'] = True
