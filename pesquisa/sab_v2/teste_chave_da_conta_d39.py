"""[26/12/2026] A chave das partes até a P7 só muda quando muda o código que faz a conta delas. Assim, um conserto na grade, no quadro, na
gravação ou na fila não joga fora os dias de validação cruzada já calculados. Só arquivos de código copiados; nenhum dado.
Uso: python3 teste_chave_da_conta_d39.py"""
import ast
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import programa_fase1_d39 as PG                                                       # noqa: E402

FALHAS, OK = [], []


def confere(nome, cond, extra=''):
    (OK if cond else FALHAS).append(nome)
    if not cond:
        print('FALHOU:', nome, str(extra)[:700])


def importa(caminho):
    with open(caminho, encoding='utf-8') as f:
        arvore = ast.parse(f.read())
    nomes = set()
    for x in ast.walk(arvore):
        if isinstance(x, ast.Import):
            nomes |= {a.name for a in x.names}
        elif isinstance(x, ast.ImportFrom) and x.module:
            nomes.add(x.module)
    return {n + '.py' for n in nomes}


def chaves():
    return PG.chave_da_conta('P7', 'x'), PG.chave('P10', 'x'), PG.codigo_sha()


def t_quem_muda_o_que():
    pasta, real = tempfile.mkdtemp(), PG.arquivos_do_codigo
    try:
        copias = {n: os.path.join(pasta, n) for n in real()}
        for n, caminho in real().items():
            shutil.copyfile(caminho, copias[n])
        PG.arquivos_do_codigo = lambda: copias
        antes = chaves()

        def mudando(n):
            with open(copias[n], encoding='utf-8') as f:
                original = f.read()
            with open(copias[n], 'a', encoding='utf-8') as f:
                f.write('\n# conserto inventado para o teste\n')
            depois = chaves()
            with open(copias[n], 'w', encoding='utf-8') as f:
                f.write(original)
            return depois

        for n in ('quadro_d39.py', 'grade_meses_d39.py', 'mascara_d39.py', 'series_curtas_d39.py', 'comparacao_sb1_d39.py', 'brdwgd_d39.py',
                  'individual_d39.py', 'metricas_autor_d39.py', 'pixel_d39.py', 'ponto_d39.py', 'gravar_v2_ee.py', 'juntar_tudo_v2.py', 'montagem_v2.py'):
            conta, inteira, sha = mudando(n)
            confere(f'{n}: as partes até a P7 continuam valendo', conta == antes[0])
            confere(f'{n}: a parte depois da P7 é refeita e o pedido pede o código novo', inteira != antes[1] and sha != antes[2])
        for n in ('krigagem_d39.py', 'leitura_d39.py', 'cv_volume_d39.py', 'pedacos_d39.py', 'grade_d39.py', 'programa_fase1_d39.py',
                  'rodada_fase1_d39.py', 'metricas.py', 'estratos.py'):          # a rodada entra porque o banco das covariáveis a importa
            confere(f'{n}: mudar refaz as partes até a P7', mudando(n)[0] != antes[0])
    finally:
        PG.arquivos_do_codigo = real
        shutil.rmtree(pasta)


def t_ninguem_da_conta_importa_o_que_fica_fora():
    todos, da_conta = PG.arquivos_do_codigo(), PG.arquivos_da_conta()
    fora = set(PG.DEPOIS_DA_P7)
    confere('os nomes de depois da P7 existem', fora <= set(todos), sorted(fora - set(todos)))
    confere('nenhum deles está na conta', not fora & set(da_conta), sorted(fora & set(da_conta)))
    quem = {n: sorted(importa(todos[n]) & fora) for n in da_conta if n != 'programa_fase1_d39.py'}
    confere('só o programa importa o que fica fora', not any(quem.values()), {n: v for n, v in quem.items() if v})
    falta = {n: sorted(importa(todos[n]) & set(todos) - set(da_conta) - fora) for n in da_conta}
    confere('a conta traz tudo o que ela importa', not any(falta.values()), {n: v for n, v in falta.items() if v})


def t_programa_so_usa_o_de_fora_depois_da_p7():
    with open(PG.arquivos_do_codigo()['programa_fase1_d39.py'], encoding='utf-8') as f:
        texto = f.read()
    corpo = texto[texto.index('def _depois_da_leitura('):]
    ate_a_p7 = corpo[:corpo.index('    if _PARCELA is not None:\n        return r\n')]
    usados = [a for a in ('QF.', 'GM.', 'SC.', 'CS.') if a in ate_a_p7]
    confere('o programa não chama o quadro, a grade, as séries curtas nem a SB-1 de P1 até a P7', not usados, usados)


if __name__ == '__main__':
    for t in (t_quem_muda_o_que, t_ninguem_da_conta_importa_o_que_fica_fora, t_programa_so_usa_o_de_fora_depois_da_p7):
        t()
    print(f'{len(OK)} conferências ok, {len(FALHAS)} falhas')
    sys.exit(1 if FALHAS else 0)
