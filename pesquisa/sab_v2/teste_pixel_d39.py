# Teste sintético do pixel da estação no D39 (BP-1), escrito ANTES do código (regra 5).
#
# [21/12/2026] Item (5) da autorização do responsável de 21/12/2026 05:14:50 UTC; sem commit; só dados sintéticos.
#
# O que se confere:
#   - BP-1 (PROTOCOLO_D39_GRADE_PROPRIA.md, Emenda 3, item 11, l.544-547; RASCUNHO_EMENDA3_D39.md l.508-514):
#     coluna = ⌊(longitude + 74,0) ÷ passo⌋ e linha = ⌊(5,300001621246338 − latitude) ÷ passo⌋, passo
#     0,09999847412109375°, coordenada com 6 casas e conta decimal exata; a estação na linha entre dois pixels fica no
#     pixel a leste ou ao sul;
#   - grade lida do SAB_V1 (Emenda da resolução da etapa 2 da R1, item 1, l.327-328): 452 × 391 pixels;
#   - Emenda da unidade do ponto, item 2 (l.292-294): as estações que caem no mesmo pixel são avaliadas juntas
#     (agrupamento por pixel; ordem dos códigos pela OC-1, l.426, bytes em UTF-8);
#   - cada número vem do `regras` (IT-1, l.548-549).
# Leituras declaradas (⚠): estação fora das 452 colunas ou das 391 linhas não cai em pixel nenhum (None) e fica fora do
# agrupamento; o teste usa só coordenadas já com 6 casas (o arredondamento de uma coordenada com mais casas não é
# conferido aqui).
# Fora deste teste: PP1, H2 e B3 (p, IC e Holm do pixel): pedem a estatística do pixel pela regra do §4 (D38 §1), que
# não é desta parte; ⚠ não conferido se a leitura do pixel no Earth Engine segue a mesma convenção (E3 l.511).
import copy
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

REGRAS = {
    'pixel': {
        'origem_oeste': -74.0,                          # BP-1 (l.544-545); l.328
        'origem_norte': 5.300001621246338,              # BP-1 (l.544-545); l.328
        'passo': 0.09999847412109375,                   # BP-1 (l.544-545); l.328
        'colunas': 452, 'linhas': 391,                  # l.327
        'casas_decimais_da_coordenada': 6,              # BP-1 (l.544-545)
    },
}

CASOS = []


def caso(ident, pontos, funcao, args, esperado):
    CASOS.append({'id': ident, 'pontos': pontos, 'função': funcao, 'args': args, 'esperado': esperado})


def px(ident, pontos, lat, lon, esp):
    caso(ident, pontos, 'pixel', [lat, lon, REGRAS], esp)


px('PX1', 'BP-1: ponto interior (−10,05; −50,05) → coluna 239, linha 153', -10.05, -50.05, (239, 153))
px('PX2', 'BP-1, conta exata: longitude −63,900155 → coluna 100 (a linha 100|101 está em −63,90015411…)',
   -15.793889, -63.900155, (100, 210))
px('PX3', 'BP-1, conta exata: longitude −63,900154 → coluna 101', -15.793889, -63.900154, (101, 210))
px('PX4', 'BP-1: longitude −74,000000, na linha oeste da grade → coluna 0 (fica a leste)', -15.793889, -74.0, (0, 210))
px('PX5', 'fora da grade: longitude −74,000001 → None', -15.793889, -74.000001, None)
px('PX6', 'última coluna: −28,800694 → coluna 451', -15.793889, -28.800694, (451, 210))
px('PX7', 'fora da grade a leste: −28,800689 → coluna 452 → None', -15.793889, -28.800689, None)
px('PX8', 'última linha: latitude −33,799401 → linha 390', -33.799401, -50.05, (239, 390))
px('PX9', 'fora da grade ao sul: −33,799402 → linha 391 → None', -33.799402, -50.05, None)
px('PX10', 'primeira linha: latitude 5,300001 → linha 0', 5.300001, -50.05, (239, 0))
px('PX11', 'fora da grade ao norte: 5,300002 → linha −1 → None', 5.300002, -50.05, None)
# [21/12/2026] item (e): latitude na linha entre dois pixels. A linha entre as linhas 100 e 101 da grade está em
# −4,79984426498413075 (5,300001621246338 − 101 × passo, em decimal exato); com 6 casas (BP-1) nenhuma latitude cai
# exatamente numa linha interna (conferido para as 390), então o caso usa a primeira latitude de 6 casas ao sul
# dela, que tem de ir para o pixel ao sul (linha 101); a de 6 casas logo ao norte, −4,799844, fica na linha 100.
px('PX14', 'BP-1, conta exata na latitude: −4,799845, logo ao sul da linha 100|101 (em −4,79984426…) → linha 101 '
   '(ao sul)', -4.799845, -50.05, (239, 101))

CAD = [
    {'estação': 'b10', 'latitude': -10.05, 'longitude': -50.05},
    {'estação': 'A10', 'latitude': -10.01, 'longitude': -50.09},     # mesmo pixel (239, 153)
    {'estação': '1000', 'latitude': -10.05, 'longitude': -50.05},    # mesmo pixel; dígito antes de maiúscula (OC-1)
    {'estação': 'C20', 'latitude': -15.793889, 'longitude': -63.900154},
    {'estação': 'Z99', 'latitude': 5.300002, 'longitude': -50.05},   # fora da grade
]
caso('PX12', 'Emenda da unidade do ponto, item 2: estações do mesmo pixel juntas, códigos na ordem OC-1; fora da '
     'grade não entra', 'estacoes_por_pixel', [CAD, REGRAS],
     {(239, 153): ['1000', 'A10', 'b10'], (101, 210): ['C20']})
caso('PX13', 'IT-1: o passo vem do regras (passo 1,0 → coluna 23, linha 15)', 'pixel',
     [-10.05, -50.05, {'pixel': dict(REGRAS['pixel'], passo=1.0)}], (23, 15))


def main():
    falhas, nao_impl, passou = [], 0, 0
    try:
        import pixel_d39                           # noqa: E402
    except (Exception, SystemExit) as e:
        print(f'FALHOU  import pixel_d39: {type(e).__name__}: {e}')
        print(f'\nRESULTADO: NÃO PASSOU (0 de {len(CASOS)} casos; módulo não importou)')
        return 1
    print(f'Teste sintético do pixel da estação (BP-1) do D39: {len(CASOS)} casos\n')
    for c in CASOS:
        args = copy.deepcopy(c['args'])
        rot = f'[{c["id"]}] {c["função"]}(): {c["pontos"]}'
        try:
            saida = getattr(pixel_d39, c['função'])(*args)
        except NotImplementedError as e:
            nao_impl += 1
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        NotImplementedError ({e}): função vazia')
            continue
        except (Exception, SystemExit) as e:
            falhas.append(c['id'])
            print(f'FALHOU  {rot}\n        levantou {type(e).__name__}: {e}')
            continue
        probs = []
        if saida != c['esperado'] or (saida is not None and not isinstance(saida, (tuple, dict))):
            probs.append(f'saiu {saida!r}; esperado {c["esperado"]!r}')
        if isinstance(saida, tuple) and not all(type(x) is int for x in saida):
            probs.append(f'coluna e linha devem ser int: {saida!r}')
        if args != c['args']:
            probs.append('a função alterou a entrada')
        if probs:
            falhas.append(c['id'])
            print(f'FALHOU  {rot}')
            for p in probs:
                print(f'        {p}')
        else:
            passou += 1
            print(f'PASSOU  {rot}')
    print()
    print(f'Casos: {len(CASOS)}; passaram: {passou}; falharam: {len(falhas)}'
          + (f' (NotImplementedError em {nao_impl}: rodada contra as funções vazias)' if nao_impl else ''))
    print(f'RESULTADO: {"PASSOU" if not falhas else f"NÃO PASSOU ({len(falhas)} caso(s))"}')
    return 1 if falhas else 0


if __name__ == '__main__':
    sys.exit(main())
