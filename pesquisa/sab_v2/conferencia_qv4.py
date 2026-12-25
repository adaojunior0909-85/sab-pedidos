"""A conferência da OP-6A antes de usar o controle de qualidade: os módulos da QV-4 são os do hash gravado? (PROTOCOLO_D44, "Hash da QV-4")

[24/12/2026] "Pode" do responsável de 24/12/2026 18:12:21 UTC, item (3). Escrito depois do teste teste_conferencia_qv4.py.
A QV-4 (22/12/2026): o controle de qualidade da OP-6A é o dos 9 módulos abaixo, na versão do commit gravado; "o código guarda o hash
usado em cada conferência". Chamar `conferir` ANTES de abrir qualquer dado de estação de 2027: se um módulo não bater, para; se
bater, acrescenta uma linha ao registro, com o commit, os SHA-256 usados, a hora e o nome da conferência.
  ⚠ leituras declaradas: (1) o que se confere é o SHA-256 de cada arquivo, e não o commit em que o programa roda, porque o repositório
    segue recebendo commits; (2) os 3 módulos de que os 9 dependem estão "só como registro" no protocolo: diferença neles não para, mas
    fica anotada na linha; (3) esta função não baixa nem lê dado de estação.
  ⚠ fica de fora desta conferência: as redes de estações (também da OP-6A), a versão do numpy, e o PROTOCOLO_D39 e o CSV das camadas que o
    regras_producao_d39.py lê; e ela confere os arquivos da pasta, não os módulos já carregados. Nenhum programa a chama ainda: a ordem
    "antes de abrir dado de 2027" depende do programa da conferência, que não existe.
[25/12/2026] "Pode" do responsável de 25/12/2026 06:29:45 UTC: o `qc_d39.py` mudou (mais rápido, mesmas marcas); o COMMIT e o SHA-256 dele são os da
nota de 25/12/2026 do PROTOCOLO_D44, que substitui, para a conferência, a de 24/12/2026.
Só a biblioteca padrão.
"""
import hashlib
import json
import os
from datetime import datetime, timezone

COMMIT = '12646681e787fc5873f781e06a55d265c97880d9'
MODULOS = {
    'leitura_d39.py': '772eb884f442e22f3b79b50c28477437323c16c596b8187d70ed6814fcb0768e',
    'admissao_d39.py': 'ee8f35a1a18e2bf898f29cd0b645a61ccee3887413b811cd2e7101b2a5de1a03',
    'duplicatas_d39.py': '55dd0eaa826dc7a8f252df9c6434e93d62b1ab8e8a88caf9b36df942a7650f96',
    'duplicatas_volume_d39.py': 'a1e61200537e8460994ea07df9ee7ca8e9710df2e3aeb9a98bb2aff823602e0d',
    'janela_d39.py': '644f4dc7979e2f1070595e4409f4b1c8429a5a0373689768c08ab6e8f8278c36',
    'deslocamento_d39.py': 'd66a84b3d4751e1caa2611cdb8b8e706e787ce2bcb8d5e9f434d6ce988eca166',
    'qc_d39.py': '44db4c1a4f18b3409ce940dbefee9e49a1b3637c35af39a2439b04262d6710fc',
    'qc_volume_d39.py': '102f94661dc031ac5717e941c4a7f765b0418606bad8b2a23415f1ef34969962',
    'regras_producao_d39.py': '63fd6c57929d13b750ed094c105b75f38f169c7eeaa16174fd606dce9873d494',
}
DEPENDENCIAS = {
    'compacto_d39.py': '9b0aa41f1e1ba3bdb2d1e6688eb115bcbf2035259d2983326b194ae83aea74e4',
    'limites_d39.py': 'ff611d66403e8be3f1c0a3178cbba6a7444fecd4667e28d623e51457aa672f57',
    'satelite_d39.py': 'a5f37642e3184a26dad0ba59f7b0321e2f3730289c7f334cd52a5aaebab46e1b',
}


class ErroConferencia(Exception):
    """A conferência não passa: não usar o controle de qualidade."""


def _sha(caminho):
    try:
        with open(caminho, 'rb') as f:
            return hashlib.sha256(f.read()).hexdigest()
    except FileNotFoundError:
        return None


def conferir(registro, conferencia, pasta=None, quando=None):
    """Confere os 9 módulos em `pasta` (a deste arquivo, se não for dita) e acrescenta a linha ao `registro` (.jsonl). Devolve a linha;
    ErroConferencia, sem gravar nada, se um módulo faltar ou estiver diferente."""
    if not str(conferencia or '').strip():
        raise ErroConferencia('diga o nome da conferência (emissão e alvo)')
    pasta = pasta or os.path.dirname(os.path.abspath(__file__))
    ruins = sorted(n for n, sha in MODULOS.items() if _sha(os.path.join(pasta, n)) != sha)
    if ruins:
        raise ErroConferencia(f'módulo(s) da QV-4 diferente(s) do hash gravado (commit {COMMIT[:8]}) ou faltando: {", ".join(ruins)}')
    linha = {'conferência': conferencia, 'quando': quando or datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'commit': COMMIT,
             'módulos': MODULOS, 'dependências_diferentes': sorted(n for n, sha in DEPENDENCIAS.items() if _sha(os.path.join(pasta, n)) != sha)}
    with open(registro, 'a', encoding='utf-8') as f:
        f.write(json.dumps(linha, ensure_ascii=False) + '\n')
    return linha
