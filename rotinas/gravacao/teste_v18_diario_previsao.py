# [24/12/2026] Teste da diária da V1.9 nos dias de previsão GFS (v18_diario.rodar inteiro, com um Earth Engine falso, sem
# rede). Caso da auditoria de 23/12/2026: na segunda noite o motor refaz um dia já passado com a MESMA rodada do GFS, mas
# com outra umidade do solo e outro escoamento. O dia tem de sair na V1.9 feita com os valores novos. A conta da V1.9 aqui é
# uma troca simples (valor × 10), só para dizer de que cópia o dia saiu.
# Rodar: python3 rotinas/gravacao/teste_v18_diario_previsao.py   (saída 0 só se tudo passar)
import os
import sys
import types

os.environ.update(GRAVAR_VERSAO='V1.9', GRAVAR_SIM='V19R')
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import v18_diario as D  # noqa: E402
import gravar_v18 as G  # noqa: E402

BANDAS = ('pr_mm', 'soil_moisture_0_5cm_m3_m3', 'runoff_sup_mm')
FALHAS = []


def confere(nome, ok, det=''):
    print(('  ok   ' if ok else '  FALHA ') + nome + ('' if ok else f'  [{det}]'))
    if not ok:
        FALHAS.append(nome)


class Falso:
    """Guarda os assets em memória: {caminho: {'b': {banda: valor}, 'p': {propriedade: valor}}}."""

    def __init__(self):
        self.a, self.notas, self.copias, self.antes_de_trocar = {}, [], [], None
        self.data = types.SimpleNamespace(copyAsset=self.copiar, deleteAsset=self.apagar, updateAsset=self.atualizar,
                                          getTaskList=lambda: [])
        self.ImageCollection = lambda c: c

    def copiar(self, de, para, sobrescreve=False):
        if para in self.a and not sobrescreve:
            raise RuntimeError(f'{para} já existe')
        self.a[para] = {'b': dict(self.a[de]['b']), 'p': dict(self.a[de]['p'])}
        self.copias.append((de, para))

    def apagar(self, c):
        del self.a[c]

    def atualizar(self, c, novo, campos):
        for k in campos:
            k = k.split('.', 1)[1]
            if k in novo['properties']:
                self.a[c]['p'][k] = novo['properties'][k]
            else:
                self.a[c]['p'].pop(k, None)

    def Image(self, x):
        if isinstance(x, str):
            return Img(self.a[x]['b'], self.a[x]['p'])
        return x


class Img:
    def __init__(self, b, p):
        self.b, self.p = dict(b), dict(p)

    def set(self, d):
        return Img(self.b, {**self.p, **d})


def ligar(ee):
    """Troca só as portas para o Earth Engine; o rodar() é o do arquivo."""
    import sim as S
    pasta = lambda c: {k[len(c) + 1:]: v for k, v in ee.a.items() if k.startswith(c + '/')}   # noqa: E731
    G.listar = lambda _e, c: pasta(c)
    G.props = lambda _e, c: ee.a[c]['p']
    G.motor_aceita_v18 = lambda: (True, 'teste')
    G.anotar = ee.notas.append
    D.autorizado = lambda: True
    D.registros = lambda _e: [(n, v['p']['versao'], v['p']['versao_algoritmo']) for n, v in sorted(pasta(G.SAB).items())]
    D._criar_colecao = lambda _e, c: None
    D.base_k3 = lambda _e: None
    D.montar_aux = lambda _e, orig, base, expo=None, versoes=None: (
        {}, [{'id': D.id_curto(o), 'origem': o, 'versao': (versoes or {}).get(o)} for o in orig])
    D.maior_dif = lambda _e, a, b: {k: abs(ee.a[a]['b'][k] - ee.a[b]['b'][k]) for k in BANDAS}

    def exportar(_e, img, destino, _desc):
        if destino in ee.a:
            raise RuntimeError(f'{destino} já existe')
        ee.a[destino] = {'b': img.b, 'p': img.p}
    D.exportar = exportar

    def esperar(_e, col, ids, _lim):
        assert all(f'{col}/{i}' in ee.a for i in ids), (col, ids)
        if ee.antes_de_trocar:
            ee.antes_de_trocar()
    D.esperar = esperar
    S.garantir = lambda _e, c, t: None
    S.ids_ok = lambda c: 'v4_sem_sul'
    S.destino_ok = lambda c: c
    S.corrigir_v18e = lambda _e, img, x, aux: Img({k: v * 10 for k, v in img.b.items()}, img.p)


def motor(ee, dia, pr, solo, esc, rodada=100, versao='provisoria_gfs'):
    p = {'versao': versao, 'versao_algoritmo': 'V1.7'}
    if rodada is not None:
        p['rodada_gfs_ms'] = rodada
    ee.a[f'{G.SAB}/{dia}'] = {'b': dict(zip(BANDAS, (pr, solo, esc))), 'p': p}


def main():
    ee = Falso()
    ligar(ee)
    P, F, E, X = 'SAB_2026_12_16', 'SAB_2026_12_24', 'SAB_2026_12_09', 'SAB_2026_12_17'
    ver = lambda d: (ee.a[f'{G.SAB}/{d}']['p']['versao_algoritmo'], ee.a[f'{G.SAB}/{d}']['b']['soil_moisture_0_5cm_m3_m3'])   # noqa: E731
    # noite 1
    motor(ee, P, 5.0, 0.20, 1.0)
    motor(ee, F, 2.0, 0.30, 0.5)
    motor(ee, E, 1.0, 0.10, 0.1, None, 'provisoria_era5')
    confere('noite 1: sai sem erro', D.rodar(ee) == 0, ee.notas)
    confere('noite 1: os três dias na V1.9', [ver(d) for d in (P, F, E)] == [('V1.9', 2.0), ('V1.9', 3.0), ('V1.9', 1.0)], ee.notas)
    copia_era5 = [c for c in ee.copias if D.BACKUP_D in c[1]]
    # noite 2: o dia já passado volta com a MESMA rodada e outro solo e escoamento; o futuro, com rodada nova
    motor(ee, P, 5.0, 0.26, 1.7)
    motor(ee, F, 2.5, 0.31, 0.6, rodada=200)
    confere('noite 2: sai sem erro', D.rodar(ee) == 0, ee.notas)
    confere('MESMA RODADA, umidade do solo e escoamento diferentes: o dia vai para a V1.9 com os valores novos',
            ver(P) == ('V1.9', 2.6) and ee.a[f'{G.SAB}/{P}']['b']['runoff_sup_mm'] == 17.0, (ver(P), ee.notas[-1]))
    confere('rodada nova: o dia vai para a V1.9 com os valores novos', ver(F) == ('V1.9', 3.1), ver(F))
    confere('a cópia de segurança é a da noite', ee.a[f'{D.BACKUP_G}/{P}']['b']['soil_moisture_0_5cm_m3_m3'] == 0.26)
    confere('nenhum dia ficou para trás', '0 dia(s) mudaram depois da cópia' in ee.notas[-1], ee.notas[-1])
    confere('dia ERA5: a cópia continua feita uma vez só', [c for c in ee.copias if D.BACKUP_D in c[1]] == copia_era5 and len(copia_era5) == 1)
    confere('dia já na V1.9 não é tocado', ver(E) == ('V1.9', 1.0))
    confere('marcas da simulação não ficam no SAB_V1',
            not {'etapa', 'simulacao', 'ids', 'copia_de'} & set(ee.a[f'{G.SAB}/{P}']['p']), ee.a[f'{G.SAB}/{P}']['p'])
    confere('a rodada do GFS do motor fica no dia', ee.a[f'{G.SAB}/{P}']['p'].get('rodada_gfs_ms') == 100)
    # noite 3: mesma rodada e mesmos valores (nada mudou no solo)
    motor(ee, P, 5.0, 0.26, 1.7)
    confere('noite 3: mesma rodada e mesmos valores', D.rodar(ee) == 0 and ver(P) == ('V1.9', 2.6), ver(P))
    # dia sem rodada: não é tratado, e os outros seguem
    motor(ee, X, 1.0, 0.2, 0.2, rodada=None)
    motor(ee, F, 2.5, 0.35, 0.6, rodada=200)
    D.rodar(ee)
    confere('dia sem rodada fica na V1.7, com aviso, e os outros seguem',
            ver(X) == ('V1.7', 0.2) and ver(F) == ('V1.9', 3.5) and any(X in n and 'não tratado' in n for n in ee.notas))
    # a trava segue: se o motor regravar o dia DEPOIS da cópia, não troca
    motor(ee, P, 5.0, 0.40, 2.0)
    ee.antes_de_trocar = lambda: motor(ee, P, 5.0, 0.41, 2.0)
    D.rodar(ee)
    ee.antes_de_trocar = None
    confere('regravado depois da cópia: a trava não troca e anota', ver(P) == ('V1.7', 0.41) and P in ee.notas[-1].split('mudaram')[1], ee.notas[-1])
    print(f'\n{len(FALHAS)} falha(s)')
    return 1 if FALHAS else 0


if __name__ == '__main__':
    sys.exit(main())
