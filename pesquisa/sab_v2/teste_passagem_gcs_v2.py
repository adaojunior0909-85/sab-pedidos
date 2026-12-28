"""Teste do passagem_gcs_v2.py, com bucket de mentira. Não usa rede. Uso: python3 -B teste_passagem_gcs_v2.py"""
import json
import os
import sys
import tempfile
from types import SimpleNamespace as NS

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import gravar_v2_ee as G                                                              # noqa: E402
import passagem_gcs_v2 as B                                                           # noqa: E402

RUINS, N = [], [0]


def confere(nome, cond, extra=''):
    N[0] += 1
    if not cond:
        RUINS.append(nome)
        print('FALHOU:', nome, extra)


def recusa(nome, f, trecho):
    try:
        f()
    except G.ErroGravar as e:
        confere(nome, trecho in str(e), e)
        return str(e)
    confere(nome, False, 'não parou')
    return ''


class Balde:
    name = 'sab-v2-passagem'

    def __init__(self, **k):
        self.location, self.storage_class, self.versioning_enabled, self.retention_period, self.default_event_based_hold = 'US-CENTRAL1', 'STANDARD', False, None, False
        self.iam_configuration = NS(public_access_prevention='enforced', uniform_bucket_level_access_enabled=True)
        self.soft_delete_policy = NS(retention_duration_seconds=0)
        self.project_number = 123456
        self.objetos, self.apagados, self.geracao, self.cai, self.sem_geracao, self.nao_apaga = {}, [], 0, False, False, ()
        for c, v in k.items():
            setattr(self, c, v)

    def list_blobs(self, max_results=None):
        return [NS(name=x) for x in sorted(self.objetos)[:max_results]]

    def blob(self, nome):
        balde = self

        class Blob:
            generation = None

            def upload_from_filename(self, local, if_generation_match=None):
                if balde.cai:
                    raise OSError('rede')
                if if_generation_match != 0 or nome in balde.objetos:
                    raise OSError('412')
                balde.geracao += 1
                balde.objetos[nome] = balde.geracao
                self.generation = None if balde.sem_geracao else balde.geracao

            def delete(self, if_generation_match=None):
                if nome in balde.nao_apaga or balde.objetos.get(nome) != if_generation_match:
                    raise OSError('412')
                balde.apagados.append(nome)
                del balde.objetos[nome]
        return Blob()


def cliente(b, conta='service-123456@gs-project-accounts.iam.gserviceaccount.com', pedidos=None):
    def conta_de(project=None):
        if pedidos is not None:
            pedidos.append(project)
        if isinstance(conta, Exception):
            raise conta
        return conta
    return NS(get_bucket=lambda nome: b if nome == 'sab-v2-passagem' else None, get_service_account_email=conta_de)


def main():
    confere('no repositório: trava ligada e sem autorização do bucket', G.TRAVA_LIGADA is True and not os.path.exists(B.AUTORIZACAO)
            and os.path.dirname(B.AUTORIZACAO) == AQUI)
    b = Balde()
    recusa('com a trava, nada começa', lambda: B.Passagem(cliente(b), 'SAB_V2', 1961, (0, 0.0)), 'trava ligada')

    e = B.estimativa(780, 0.0564)
    confere('estimativa: dentro da faixa de graça, zero', e == {'envios': 1561, 'gb': 44.0, 'US$': 0.0, 'US$ sem a faixa de graça': 0.92}, e)
    e = B.estimativa(780, 0.0564, dias_no_bucket=30)
    confere('estimativa: a limpeza que falha custa 39 GB', e['US$'] == 0.78 and e['US$ sem a faixa de graça'] == 1.77, e)
    confere('estimativa: acima dos envios de graça', B.estimativa(5000, 0.001)['US$'] == 0.03, B.estimativa(5000, 0.001))

    with tempfile.TemporaryDirectory() as tmp:
        def grava(nome, **k):
            with open(os.path.join(tmp, nome), 'w', encoding='utf-8') as f:
                json.dump(k, f)
            return os.path.join(tmp, nome)
        guarda = G.TRAVA_LIGADA, G.AUTORIZACAO, B.AUTORIZACAO, G.gravar_mes
        try:
            G.TRAVA_LIGADA = False                                                    # só no teste
            G.AUTORIZACAO = grava('ee.json', destino='SAB_V2', anos=[1961, 1962], palavras='Pode gravar (teste)', palavras_copia='', quando_utc='2026-12-27T00:00:00Z')
            boa = dict(bucket='sab-v2-passagem', destino='SAB_V2', envios=5, gb=0.004, palavras='Pode usar o bucket (teste)', palavras_apagar='Pode apagar os temporários (teste)',
                       palavras_sem_cifra='Aceito a grade sem cifra no bucket (teste)',
                       quando_utc='2026-12-27T00:00:00Z')
            B.AUTORIZACAO = os.path.join(tmp, 'nada.json')
            recusa('sem o arquivo do bucket', lambda: B.Passagem(cliente(b), 'SAB_V2', 1961, (0, 0.0)), 'sem arquivo')
            for nome, muda, trecho in (('palavras', {'palavras': 'Pode'}, 'pode usar o bucket'), ('só cita', {'palavras': 'não é o "pode usar o bucket"'}, 'pode usar o bucket'),
                                       ('sem envios', {'envios': 0}, 'que ele viu'), ('envios em texto', {'envios': '4'}, 'que ele viu'), ('sem GB', {'gb': None}, 'que ele viu'), ('GB sem limite', {'gb': 1e5}, 'que ele viu'),
                                       ('data', {'quando_utc': 'ontem'}, 'quando_utc'), ('campo a mais', {'outro': 1}, 'campos diferentes'),
                                       ('sem as palavras de apagar', {'palavras_apagar': ''}, 'nada sobe'),
                                       ('sem o aceite da grade sem cifra', {'palavras_sem_cifra': ''}, 'sem cifra'), ('aceite só citado', {'palavras_sem_cifra': 'não "aceito a grade sem cifra"'}, 'sem cifra'),
                                       ('outro destino', {'destino': 'ENSAIO'}, "para 'ENSAIO'")):
                B.AUTORIZACAO = grava('ruim.json', **{**boa, **muda})
                recusa(f'autorização: {nome}', lambda: B.Passagem(cliente(b), 'SAB_V2', 1961, (0, 0.0)), trecho)
            B.AUTORIZACAO = grava('boa.json', **boa)
            recusa('ano fora do "pode gravar"', lambda: B.Passagem(cliente(b), 'SAB_V2', 1970, (0, 0.0)), 'fora da autorização')
            publico = NS(public_access_prevention='inherited', uniform_bucket_level_access_enabled=True)
            for nome, k, trecho in (('região', {'location': 'US'}, 'região'), ('classe', {'storage_class': 'NEARLINE'}, 'padrão'), ('público', {'iam_configuration': publico}, 'público'),
                                    ('exclusão reversível', {'soft_delete_policy': NS(retention_duration_seconds=604800)}, 'reversível'), ('versões', {'versioning_enabled': True}, 'versões'),
                                    ('retenção', {'retention_period': 60}, 'retenção'), ('Autoclass', {'autoclass_enabled': True}, 'Autoclass'), ('guarda por evento', {'default_event_based_hold': True}, 'retenção'),
                                    ('uniforme', {'iam_configuration': NS(public_access_prevention='enforced', uniform_bucket_level_access_enabled=False)}, 'uniforme'),
                                    ('com sobra', {'objetos': {'velho.tif': 1}}, 'não está vazio')):
                recusa(f'bucket fora do combinado: {nome}', lambda: B.Passagem(cliente(Balde(**k)), 'SAB_V2', 1961, (0, 0.0)), trecho)

            pedidos = []
            B.Passagem(cliente(Balde(), pedidos=pedidos), 'SAB_V2', 1961, (0, 0.0))
            confere('o dono é perguntado sobre o projeto do SAB', pedidos == [G.PROJETO], pedidos)
            for nome, balde, k, trecho in (('bucket de outro projeto', Balde(project_number=999), {}, 'não é do projeto'),
                                           ('bucket sem número de projeto', Balde(project_number=None), {}, 'não é do projeto'),
                                           ('projeto sem resposta', Balde(), {'conta': OSError('403')}, 'não consegui conferir'),
                                           ('resposta sem número', Balde(project_number=None), {'conta': 'x@y'}, 'não consegui conferir')):
                recusa(f'dono: {nome}', lambda: B.Passagem(cliente(balde, **k), 'SAB_V2', 1961, (0, 0.0)), trecho)

            arqs = []
            for m in (1, 2, 3):
                for tipo in ('uint16', 'int16'):
                    arqs.append(os.path.join(tmp, f'SAB_V2_1961_{m:02d}_{tipo}.tif'))
                    with open(arqs[-1], 'wb') as f:
                        f.write(b'x' * 1_000_000)
            confere('nada subiu até aqui', not b.objetos)
            confere('os meses a mais e as rodadas entram na estimativa', B.estimativa(780, 0.0564, meses_a_mais=20, rodadas=3)['envios'] == 1603
                    and B.estimativa(780, 0.0564, meses_a_mais=20)['gb'] == 45.2)
            p = B.Passagem(cliente(b), 'SAB_V2', 1961, (0, 0.0))
            falha = [False]

            def grava_de_mentira(ee, img, destino, enviar, pasta, **k):
                uris = [enviar(x, f'{destino}/{os.path.basename(x)}') for x in img]
                confere('o endereço é o do bucket', uris[0].startswith('gs://sab-v2-passagem/SAB_V2/'))
                confere('nada é apagado antes da conferência', len(b.objetos) >= 2)
                if falha[0]:
                    raise G.ErroGravar('pixel diferente')
                return {'conferida': True}
            G.gravar_mes = grava_de_mentira
            r = B.gravar_mes(None, arqs[:2], p, tmp)
            confere('mês certo: conferido e o bucket vazio', r == {'conferida': True} and not b.objetos and len(b.apagados) == 2 and p.envios == 3)
            falha[0] = True
            msg = recusa('mês que não confere: os arquivos ficam', lambda: B.gravar_mes(None, arqs[2:4], p, tmp), 'pixel diferente')
            confere('e a mensagem diz quais', len(b.objetos) == 2 and 'SAB_V2_1961_02_int16.tif' in msg, msg)
            falha[0] = False
            recusa('passaria do que ele viu: para antes de subir', lambda: B.gravar_mes(None, arqs[4:], p, tmp), 'passaria do que o responsável viu')
            confere('e nada novo subiu', len(b.objetos) == 2 and p.envios == 5)
            vazio = lambda **k: Balde(**k)                                                 # noqa: E731
            recusa('pelos GB também', lambda: B.Passagem(cliente(vazio()), 'SAB_V2', 1961, (0, 0.0035)).enviar(arqs[4], 'x'), 'passaria')
            recusa('as rodadas de antes contam', lambda: B.Passagem(cliente(vazio()), 'SAB_V2', 1961, (4, 0.0)).enviar(arqs[4], 'x'), 'passaria')
            for ja in ((0, float('nan')), (-1, 0.0), (0, -1.0), None, (0,)):
                recusa(f'rodadas de antes {ja}', lambda: B.Passagem(cliente(vazio()), 'SAB_V2', 1961, ja), 'rodadas de antes')
            b.objetos['SAB_V2/de_outro.tif'] = 99
            recusa('não apaga o que não enviou', lambda: p.limpar(['SAB_V2/de_outro.tif']), 'não foi enviado')
            confere('e ele continua lá', b.objetos.get('SAB_V2/de_outro.tif') == 99)
            recusa('não apaga antes da conferência', lambda: p.limpar(sorted(p.meus)), 'ainda não foi conferido')

            def um_mes(balde, erro=None, cai_no=None, volta=None):
                def f(ee, img, destino, enviar, pasta, **k):
                    for i, x in enumerate(img):
                        balde.cai = i == cai_no
                        enviar(x, os.path.basename(x))
                    if erro:
                        raise erro
                    return volta or {'conferida': True}
                G.gravar_mes = f
                q = B.Passagem(cliente(balde), 'SAB_V2', 1961, (0, 0.0))
                return q, lambda: B.gravar_mes(None, arqs[:2], q, tmp)
            v = vazio()
            msg = recusa('a ingestão que cai com outro erro avisa', um_mes(v, RuntimeError('EE'))[1], 'RuntimeError')
            confere('com os dois arquivos', all(os.path.basename(x) in msg for x in arqs[:2]) and len(v.objetos) == 2, msg)
            v = vazio()
            q, faz = um_mes(v, cai_no=1)
            msg = recusa('o 2º envio que cai: o que ficou e o que pode ter ficado', faz, 'podem ter ficado')
            confere('cada um na sua lista', msg.index('uint16') < msg.index('podem ter ficado') < msg.index('_int16') and q.envios == 3, msg)
            recusa('gravação sem conferência não apaga', um_mes(vazio(), volta={'conferida': False})[1], 'sem a conferência')
            recusa('objeto sem geração não segue', um_mes(vazio(sem_geracao=True))[1], 'sem número de geração')
            v = vazio(nao_apaga=(os.path.basename(arqs[1]),))
            msg = recusa('a limpeza que falha diz que o mês está gravado', um_mes(v)[1], 'só a limpeza falhou')
            confere('e tenta os outros', list(v.objetos) == [os.path.basename(arqs[1])] and os.path.basename(arqs[1]) in msg, msg)
            v = vazio()
            q, faz = um_mes(v)
            faz()
            q.enviar(arqs[0], os.path.basename(arqs[0]))
            recusa('o mesmo nome enviado de novo pede conferência nova', lambda: q.limpar(sorted(q.meus)), 'ainda não foi conferido')
            q.conferidos.update(q.meus)
            v.objetos[os.path.basename(arqs[0])] = 99
            recusa('outra geração não é apagada', lambda: q.limpar(sorted(q.meus)), 'não confirmei')
            confere('e ela continua lá', v.objetos == {os.path.basename(arqs[0]): 99})
            try:
                B.Passagem(cliente(vazio()), 'SAB_V2', 1961)
                confere('as rodadas de antes são obrigatórias', False)
            except TypeError:
                confere('as rodadas de antes são obrigatórias', True)
            G.TRAVA_LIGADA = True
            recusa('trava religada no meio: não envia', lambda: q.enviar(arqs[5], 'y'), 'trava ligada')
            recusa('nem apaga', lambda: q.limpar(sorted(q.meus)), 'trava ligada')
        finally:
            G.TRAVA_LIGADA, G.AUTORIZACAO, B.AUTORIZACAO, G.gravar_mes = guarda
    print(f'{N[0] - len(RUINS)} ok, {len(RUINS)} falha(s)')
    return 1 if RUINS else 0


if __name__ == '__main__':
    sys.exit(main())
