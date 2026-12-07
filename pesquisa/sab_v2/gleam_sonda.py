"""Sonda do GLEAM (D37 T5, transpiração): só entra no servidor SFTP e lista as pastas.

Nada é baixado nem gravado no servidor. Usuário e senha vêm só dos segredos do GitHub (GLEAM_USUARIO, GLEAM_SENHA);
nunca são impressos. Servidor: GLEAM_HOST/GLEAM_PORTA (padrão aether.ugent.be:2225, do e-mail do GLEAM ao responsável em 07/12).
Saída: pesquisa/resultados_d37/GLEAM_SONDA.md (árvore até 4 níveis, com tamanho e quantidade de arquivos por pasta).
"""
import os
import stat
import subprocess
import sys
import time

SAIDA = 'pesquisa/resultados_d37/GLEAM_SONDA.md'


def main():
    try:
        import paramiko
    except ImportError:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'paramiko'], check=True)
        import paramiko
    usuario = os.environ.get('GLEAM_USUARIO', '').strip()
    senha = os.environ.get('GLEAM_SENHA', '')
    host = os.environ.get('GLEAM_HOST', 'aether.ugent.be').strip()
    porta = int(os.environ.get('GLEAM_PORTA', '2225'))
    linhas = ['# Sonda do GLEAM (SFTP, só lista)', '',
              f'Rodada: {time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())}; servidor {host}:{porta}.', '']
    if not usuario or not senha:
        linhas.append('❌ Faltam os segredos GLEAM_USUARIO/GLEAM_SENHA no passo da fila.')
        escrever(linhas)
        return 1
    try:
        tr = paramiko.Transport((host, porta))
        tr.banner_timeout = 60
        tr.connect(username=usuario, password=senha)
        sftp = paramiko.SFTPClient.from_transport(tr)
    except Exception as e:  # noqa: BLE001
        msg = str(e).replace(usuario, '<usuário>').replace(senha, '<senha>') if senha else str(e)
        linhas.append(f'❌ Não conectou: {type(e).__name__}: {msg}')
        escrever(linhas)
        return 1
    linhas.append('✅ Conectou.')
    linhas.append('')
    linhas.append('| Pasta | Subpastas | Arquivos | Tamanho dos arquivos (GB) | Exemplos |')
    linhas.append('|---|---|---|---|---|')

    def andar(caminho, nivel):
        try:
            itens = sftp.listdir_attr(caminho)
        except Exception as e:  # noqa: BLE001
            linhas.append(f'| `{caminho}` | erro {type(e).__name__} | | | |')
            return
        pastas = sorted(i.filename for i in itens if stat.S_ISDIR(i.st_mode or 0))
        arqs = [i for i in itens if not stat.S_ISDIR(i.st_mode or 0)]
        tam = sum((i.st_size or 0) for i in arqs) / 1e9
        ex = ', '.join(sorted(i.filename for i in arqs)[:4])
        linhas.append(f'| `{caminho}` | {len(pastas)} | {len(arqs)} | {tam:.2f} | {ex} |')
        if nivel < 4:
            for p in pastas[:40]:
                andar(caminho.rstrip('/') + '/' + p, nivel + 1)

    if len(sys.argv) > 1 and sys.argv[1] == 'docs':
        return docs(sftp, tr)
    andar('.', 0)
    sftp.close()
    tr.close()
    escrever(linhas)
    print('\n'.join(linhas[-15:]))
    return 0


def docs(sftp, tr):
    """Baixa o README e o Log do GLEAM 4.3 (PDF → texto) e os atributos de um arquivo anual de cada variável."""
    import tempfile
    import xarray as xr
    try:
        import pypdf
    except ImportError:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'pypdf'], check=True)
        import pypdf
    tmp = tempfile.mkdtemp()
    L = ['# Documentação do GLEAM 4.3a (lida do próprio servidor SFTP)', '']
    for nome in ('README_GLEAM4.3.pdf', 'Log_file_GLEAM4.3.pdf'):
        loc = os.path.join(tmp, nome)
        sftp.get('data/' + nome, loc)
        txt = '\n'.join((pg.extract_text() or '') for pg in pypdf.PdfReader(loc).pages)
        L += [f'## {nome}', '', '```', txt.strip(), '```', '']
    L += ['## Atributos dos arquivos anuais de 2020 (variável, unidade, nome longo, dimensões)', '']
    for v in sorted(sftp.listdir('data/v4.3a/yearly')):
        loc = os.path.join(tmp, f'{v}.nc')
        sftp.get(f'data/v4.3a/yearly/{v}/{v}_2020_GLEAM_v4.3a_YR.nc', loc)
        with xr.open_dataset(loc) as ds:
            for k, da in ds.data_vars.items():
                L.append(f'- **{v}** → `{k}` {dict(da.attrs)} dims {dict(da.sizes)}')
            L.append(f'  - atributos globais: {dict(ds.attrs)}')
        os.remove(loc)
    sftp.close()
    tr.close()
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    open(SAIDA.replace('GLEAM_SONDA', 'GLEAM_DOCS'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[-20:]))
    return 0


def escrever(linhas):
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    with open(SAIDA, 'w') as f:
        f.write('\n'.join(linhas) + '\n')


if __name__ == '__main__':
    sys.exit(main())
