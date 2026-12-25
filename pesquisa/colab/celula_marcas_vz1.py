# SAB_V2 / D39: marcas da VZ-1 (em que mês cada estação de precipitação coincide com uma estação usada pelo CHIRPS)
# Célula única do Colab. LP-N, ponto j) da lista de decisões, decidido pela recomendação (rever) em 23/12/2026: as listas do CHC não são
# publicadas; a rodada recebe só as marcas prontas. Quem roda é o responsável, e rodar pede "pode" próprio dele.
#
# Precisa de:
#  - as listas em MyDrive/SAB_CHIRPS/listas/v2.0 (celula_chirps_vz1.py);
#  - o CADASTRO_PRECIPITACAO.csv que a rodada da fase 1 grava (rede, estação, latitude, longitude), em MyDrive/SAB_CHIRPS;
#  - FIM_PS1: a data final do CHIRPS (PS-1); na primeira rodada, 31/12/2025 (nota de 24/12/2026 no protocolo);
#  - COMMIT: o commit do código da rodada, com os 40 caracteres. Sem um dos dois, a célula para.
# Sai em MyDrive/SAB_CHIRPS/marcas: MARCAS_CHIRPS.csv (só rede, estação, ano e mês) e MARCAS_CHIRPS.json (SHA-256 do CSV, do cadastro e do
# conjunto das listas, e a regra usada). As listas não saem do Drive. A regra e o código são os do repositório (marcas_chirps_d39.py), sem nada
# escrito aqui. Publicação das marcas: citar Funk et al. (2015). Não usa o Earth Engine e não apaga nem regrava nada no Drive.

import os, re, subprocess, sys

COMMIT = ''                                       # 40 caracteres
FIM_PS1 = '2025-12-31'                            # AAAA-MM-DD
BASE = '/content/drive/MyDrive/SAB_CHIRPS'
CADASTRO = f'{BASE}/CADASTRO_PRECIPITACAO.csv'
LISTAS = f'{BASE}/listas/v2.0'                 # [25/12/2026, nº 440] as listas estão na subpasta v2.0 (em 24/12 a célula falhou sem ela)
SAIDA = f'{BASE}/marcas'
REPO = 'https://github.com/adaojunior0909-85/sab-pedidos.git'


def baixar_codigo(commit, destino='/content/sab_codigo'):
    """O repositório no commit pedido, numa pasta nova."""
    if not os.path.isdir(destino):
        subprocess.run(['git', 'init', '-q', destino], check=True)
    subprocess.run(['git', '-C', destino, 'fetch', '-q', '--depth', '1', REPO, commit], check=True)
    subprocess.run(['git', '-C', destino, 'checkout', '-q', '--force', 'FETCH_HEAD'], check=True)
    veio = subprocess.run(['git', '-C', destino, 'rev-parse', 'HEAD'], check=True, capture_output=True, text=True).stdout.strip()
    if veio != commit:
        raise SystemExit(f'❌ veio o commit {veio}, e não {commit}; parei.')
    return os.path.join(destino, 'pesquisa', 'sab_v2')


def rodar(codigo, cadastro, listas, fim, saida):
    if codigo not in sys.path:
        sys.path.insert(0, codigo)
    import marcas_chirps_d39 as MC
    import regras_producao_d39 as RG
    for x in (cadastro, listas):
        if not os.path.exists(x):
            raise SystemExit(f'❌ não achei {x}; parei.')
    try:
        f = MC.fazer(cadastro, listas, RG.regras(), fim, saida)
    except ValueError as e:
        raise SystemExit(f'❌ {e}; parei.') from None
    print(f"RESUMO DAS MARCAS DA VZ-1\n{f['estações']} estações com precipitação no cadastro, {f['sem_coordenada']} sem coordenada\n"
          f"{f['meses']} meses, de {f['regra']['início']} a {f['regra']['fim']}; {len(f['meses_sem_lista'])} sem lista legível (todas as estações marcadas neles)\n"
          f"{f['linhas']} marcas (estação e mês)\nSHA-256 das marcas:   {f['sha256']}\nSHA-256 do cadastro:  {f['cadastro_sha256']}\n"
          f"SHA-256 das listas:   {f['listas_sha256']}\nPasta: {saida}")
    if f['meses_sem_lista']:
        print('⚠ sem lista legível: ' + ', '.join(f['meses_sem_lista'][:24]) + (' ...' if len(f['meses_sem_lista']) > 24 else ''))
    return f


def main():
    if not re.fullmatch(r'[0-9a-f]{40}', COMMIT):
        raise SystemExit('❌ preencha COMMIT com os 40 caracteres do commit da rodada; parei.')
    if not FIM_PS1:
        raise SystemExit('❌ preencha FIM_PS1 com a data final do CHIRPS (PS-1), AAAA-MM-DD; parei.')
    from google.colab import drive
    drive.mount('/content/drive')
    rodar(baixar_codigo(COMMIT), CADASTRO, LISTAS, FIM_PS1, SAIDA)


if __name__ == '__main__':
    main()
