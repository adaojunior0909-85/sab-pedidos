# D10, etapa 1 (pesquisa/PROTOCOLO_D10_EMENDAS.md): valores mensais das estações AUTOMÁTICAS do INMET nos anos que o
# D6-H não cobriu (2000–2009) e em 2025–2026, com as MESMAS regras do D6 (reusa decisiva_d6h_dados.ano). ZIPs anuais
# da pasta SAB_INMET do responsável (link compartilhado). Saída: pesquisa/resultados_d10/inmet/mensal_<ano>.csv,
# estacoes.csv e INMET_ZIPS.txt (SHA-256). 2010–2024 já estão em resultados_decisiva/d6h/ (mesmas regras).
#     python pesquisa/d10/d10_inmet_dados.py <pasta temporária>
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import decisiva_d6h_dados as H  # noqa: E402

H.SAI = os.path.join(os.path.dirname(AQUI), 'resultados_d10', 'inmet')
H.IDS = {2000: '1RhPrmTnUrCiYbIOuCGpP_qFASd71pt2y', 2001: '1qSsugvmMc8ZYv2Dkaq95k28KjMyChvzZ',
         2002: '1GpfxKDQEoxJEBwUsZkgae9iJTRwGCc1B', 2003: '1idCPsp0RNf8Jr_IagbkPKZ4tcJhRARww',
         2004: '1f01ftnBb_hWmXuD3SqlN5uFUxBYJALey', 2005: '1jDe-L0XghvBYk1K1lijSp4sApG32jUNq',
         2006: '1UctBlJQ9vGrgM4kvoQ_u_rQXWxN9R5_M', 2007: '1Zi7SwKc1iPp1urOpbaAsH5jf93aWTb-K',
         2008: '1T59G4R5IJkXzM_PyEkcnlrtGAMFOOviS', 2009: '18pNcwP87HIC-qy9mBLfZ9A5Fu6sh98L4',
         2025: '1_X1Lg9TBORH1yRPJd5M3CPRgffbIKIXG', 2026: '1BmvnWwAGwUpa3qxbsp1KRdK9X25R4TZi'}

if __name__ == '__main__':
    H.main()
