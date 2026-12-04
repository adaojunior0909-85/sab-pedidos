# Testes da gravação da V1.8 (rotinas/gravacao/gravar_v18.py) sem Earth Engine: plano, travas ("pode gravar", backup
# conferido, motor aceitando a V1.8), backup, troca, voltar e a proteção do histórico.
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
r = subprocess.run([sys.executable, os.path.join(AQUI, '..', 'rotinas', 'gravacao', 'gravar_v18.py')],
                   env=dict(os.environ, GRAVAR_SINTETICO='1'), capture_output=True, text=True)
print(r.stdout + r.stderr)
sys.exit(r.returncode)
