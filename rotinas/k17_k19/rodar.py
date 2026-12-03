# Roda a K17 ou a K19 COMO ESTÃO (entrega/base_07/validacoes/, sem mudar uma linha) no GitHub Actions, sem Colab.
# Escrito em 03/12/2026 (pedido do responsável, ~09h50: "Deixa tudo atualizado no GitHub, tudo automatizado lá");
# a K17 e a K19 entram na sequência automática depois da V18S e do D36 (rotinas/conferencia/fila.py, SEQ_V18S).
#     python rotinas/k17_k19/rodar.py K17|K19      (precisa da credencial em ~/.config/earthengine)
#
# As duas são SOMENTE LEITURA: elas mesmas trocam criar, apagar, renomear, exportar e cancelar do Earth Engine por
# uma função que dá erro (trava de somente leitura) antes de ler qualquer coisa. Nada é gravado no Earth Engine.
# O que o Colab dava e aqui é substituído, sem tocar no código delas:
#   - google.colab.files.download: não faz nada (o resultado vai para o repositório);
#   - BASE = '/content' se existir, senão '.': o código roda dentro de uma pasta temporária e a pasta
#     validacao_K1x_<data> nasce lá; depois é copiada (sem o zip e sem arquivo acima de 90 MB) para
#     rotinas/resultados/<k17|k19>/<data de Brasília>/.
# Elas foram escritas para o motor V1.0–V1.5 (03/11/2026). O SAB_V1 de hoje tem 2026 da V1.6/V1.7, então partes podem
# sair ⚠️ por isso: é o "rodar como estão" pedido (conferência do que mudou), não uma reprovação.
# Saída: 0 se chegou ao quadro final (o veredito está no LOG); 1 se quebrou antes do fim.
import glob
import json
import os
import shutil
import sys
import tempfile
import types
from datetime import datetime, timedelta, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
VAL = os.path.join(RAIZ, 'entrega', 'base_07', 'validacoes')
BRT = timezone(timedelta(hours=-3))
LIMITE_MB = 90                      # o GitHub recusa arquivo acima de 100 MB
K = {'K17': {'arq': 'K17_validacao_final_SAB.py', 'log': 'LOG_K17.txt', 'fim': 'RESULTADO FINAL K17'},
     'K19': {'arq': 'K19_auditoria_profunda_SAB.py', 'log': 'LOG_K19.txt', 'fim': 'RESULTADO K19'}}


def colab_falso():
    colab = types.ModuleType('google.colab')
    files = types.ModuleType('google.colab.files')
    files.download = lambda *a, **k: None
    colab.files = files
    return {'google.colab': colab, 'google.colab.files': files}


def guardar(trabalho, qual, destino):
    """Copia a pasta validacao_<qual>_* mais nova (sem zip e sem arquivo grande demais) para o repositório."""
    pastas = sorted(p for p in glob.glob(os.path.join(trabalho, f'validacao_{qual}_*')) if os.path.isdir(p))
    os.makedirs(destino, exist_ok=True)
    copiados = []
    for p in pastas[-1:]:
        for raiz, _, arqs in os.walk(p):
            for f in sorted(arqs):
                o = os.path.join(raiz, f)
                if f.endswith('.zip') or os.path.getsize(o) > LIMITE_MB * 1024 * 1024:
                    continue
                rel = os.path.relpath(o, p)
                os.makedirs(os.path.dirname(os.path.join(destino, rel)), exist_ok=True)
                shutil.copy2(o, os.path.join(destino, rel))
                copiados.append(rel)
    return copiados


def terminou(destino, qual):
    log = os.path.join(destino, K[qual]['log'])
    return os.path.exists(log) and K[qual]['fim'] in open(log, encoding='utf-8', errors='replace').read()


def main(qual):
    arq = os.path.join(VAL, K[qual]['arq'])
    src = open(arq, encoding='utf-8').read()
    sys.modules.update(colab_falso())
    trabalho = tempfile.mkdtemp(prefix=qual.lower() + '_')
    destino = os.path.join(RAIZ, 'rotinas', 'resultados', qual.lower(), datetime.now(BRT).strftime('%Y-%m-%d'))
    erro, cwd = None, os.getcwd()
    os.chdir(trabalho)                              # BASE = '.' fora do Colab: a pasta validacao_* nasce aqui
    try:
        exec(compile(src, arq, 'exec'), {'__name__': '__main__', '__file__': arq})
    except SystemExit as e:
        erro = None if e.code in (None, 0) else e
    except BaseException as e:          # noqa: BLE001
        erro = e
    finally:
        os.chdir(cwd)
    copiados = guardar(trabalho, qual, destino)
    print(json.dumps({'resultado': os.path.relpath(destino, RAIZ), 'arquivos': len(copiados),
                      'erro': str(erro)[:300] if erro else None}, ensure_ascii=False, indent=1))
    return 0 if terminou(destino, qual) and erro is None else 1


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in K:
        sys.exit('uso: python rotinas/k17_k19/rodar.py K17|K19')
    sys.exit(main(sys.argv[1]))
