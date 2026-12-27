"""As travas da rotina diária do SAB_V2 e as escolhas que são do responsável. COM A TRAVA LIGADA. Este arquivo não é o "pode gravar".

Nada grava enquanto faltar UMA destas três:
  1. TRAVA_LIGADA = False neste arquivo (mudar é código: revisão do decisor-sab e commit);
  2. o AUTORIZACAO_DIARIA_SAB_V2.json, nesta pasta, que não existe no repositório: as palavras do responsável, que começam por "pode
     gravar", e os dias que elas cobrem ('de' e 'ate');
  3. o histórico de 1961 a 2025 inteiro no SAB_V2 (780 imagens mensais; decisões de 15/12, item (2), e de 21/12, item (2)).
Os destinos são só dois: a diária do SAB_V2 e a cópia dela, de 2026 em diante. O SAB_V1 nunca é destino, em data nenhuma (trava de 12/12
07h27: nenhum dia no SAB_V1 depois de 31/12/2026).
ESCOLHAS_*: o que a regra deixou como PROPOSTA ou em silêncio. Não há valor padrão: sem a escolha, a rotina para e diz qual falta.
"""
import json
import os
import re
from datetime import date

TRAVA_LIGADA = True
AUTORIZACAO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'AUTORIZACAO_DIARIA_SAB_V2.json')
CAMPOS = {'palavras', 'de', 'ate', 'quando_utc'}
ULTIMO_ANO_DA_EMENDA_10 = 2027                                    # a reavaliação de janeiro de 2028 é o item 7 dela
INICIO = date(2026, 1, 1)                                         # 1961 a 2025 é da primeira gravação (gravar_v2_ee.py)
_DESTINO = re.compile(r'projects/clima-492922/assets/(?:SAB_V2|SAB_BACKUP_(\d{4})_V2[A-Z]+)/SAB_V2_(\d{4})_(\d{2})_(\d{2})')

ESCOLHAS_DIARIA = {
    'versao_dos_dias': 'rótulo `versao` dos dias depois de 2025 (a VR-1 só decidiu "V2.0" para a primeira gravação)',
    'ramos': 'ramo de cada uma das 8 bandas da grade, A ou B (REGRA_ANO_CORRENTE §2.5, PROPOSTA: por variável; e se o B vale '
             'de ponte, depois do D39 aprovado, até a recalibração do ramo A passar)',
    'conteudo_de_2026': 'de onde vêm os valores dos dias de 2026 no ramo B (REGRA_ANO_CORRENTE §2.6: "2026 fica como no V1")',
    'pontos_pendentes': 'provisório e definitivo nos pontos em que a grade própria ainda piora (REGRA_ANO_CORRENTE §2.2, §2.5 e §5, item 4, PROPOSTA)',
    'oito_bandas_do_era5': 'calibração das 8 bandas que seguem no ERA5-Land (REGRA_ANO_CORRENTE §2.2, PROPOSTA)',
    'fator_da_precipitacao': '"tabela de 2026" ou "refeito" contra a referência nova, trocado só pela regra do §1 (D38, Emenda 10, itens 4 e 5)',
    'janela_da_precipitacao': 'janela do dia da precipitação no provisório e na previsão (REGRA_ANO_CORRENTE §5, item 7)',
    'metodo_da_previsao': 'como sai a previsão do V2 até o aceite do D42 (D42 §9, item 8)',
    'solo_e_agua_na_previsao': 'solo e água nos dias de previsão (D42 §9, item 6)',
    'aviso_2026': 'texto do aviso dos dias provisórios de 2026 (a Emenda 10 do D38 só traz o de 2027)',
    'aviso_2027_outras': 'texto do aviso de 2027 das variáveis do ramo B que não são a precipitação (o da Emenda 10 fala da tabela da precipitação)',
    'aviso_da_previsao': 'texto do aviso dos dias de previsão (D42 §5, PROPOSTA: "previsão simplificada" no solo e na água)',
    'copia_dos_provisorios': 'coleção da cópia dos dias trocados, com {ano} (com o nome da BK-2, bateria com a cópia das definitivas)'}
ESCOLHAS_TROCA_A = {
    'regua_da_troca': 'régua da troca anual no ramo A (REGRA_ANO_CORRENTE §5, item 3)',
    'ano_completo': 'quando o ano das estações está completo (REGRA_ANO_CORRENTE §5, item 8)'}
ESCOLHAS_DO_VALOR = ('fator_da_precipitacao', 'oito_bandas_do_era5', 'pontos_pendentes', 'janela_da_precipitacao')      # mudam os valores do provisório


class ErroRotina(Exception):
    """Toda recusa ou divergência da rotina diária."""


def exigir_escolhas(escolhas, quais):
    falta = [k for k in quais if escolhas.get(k) in (None, '', {})]
    if falta:
        raise ErroRotina('falta escolha do responsável: ' + '; '.join(f'{k}: {quais[k]}' for k in falta))
    if set(escolhas) - set(quais):
        raise ErroRotina(f'escolhas desconhecidas: {sorted(set(escolhas) - set(quais))}')
    if 'versao_dos_dias' in quais and not str(escolhas['versao_dos_dias']).startswith('V2'):
        raise ErroRotina(f'versao_dos_dias = {escolhas["versao_dos_dias"]!r}: tem de começar por "V2" (é assim que o sab_pedido.py reconhece o SAB_V2)')
    if 'fator_da_precipitacao' in quais and escolhas['fator_da_precipitacao'] not in ('tabela de 2026', 'refeito'):
        raise ErroRotina(f'fator_da_precipitacao = {escolhas["fator_da_precipitacao"]!r}: só "tabela de 2026" ou "refeito"')
    if 'copia_dos_provisorios' in quais and not re.fullmatch(r'SAB_BACKUP_\{ano\}_V2[A-Z]+', escolhas['copia_dos_provisorios']):
        raise ErroRotina(f'copia_dos_provisorios = {escolhas["copia_dos_provisorios"]!r}: tem de ser SAB_BACKUP_{{ano}}_V2 e mais uma letra, '
                         'porque a SAB_BACKUP_{ano}_V2 é a cópia das definitivas (BK-2)')


def escolhas_do_provisorio(dia, escolhas):
    """O texto da propriedade `escolhas_provisorio`: as escolhas que mudam os valores do dia, sempre na mesma ordem; a de 2026, só nos dias de 2026."""
    return '; '.join(f'{c}={escolhas[c]}' for c in ESCOLHAS_DO_VALOR + ('conteudo_de_2026',) * (dia.year == 2026))


def pede_reavaliacao(dia, escolhas):
    """Dia depois de 2027 no ramo B, ou ainda com a tabela de 2026 do fator da precipitação (D38, Emenda 10, item 7)."""
    return dia.year > ULTIMO_ANO_DA_EMENDA_10 and ('B' in escolhas['ramos'].values() or escolhas['fator_da_precipitacao'] != 'refeito')


def exigir_pode_gravar(dias):
    """A trava. Levanta ErroRotina antes de qualquer escrita; devolve o primeiro e o último dia autorizados."""
    if TRAVA_LIGADA is not False:
        raise ErroRotina('trava ligada: nada grava sem o "pode gravar" do responsável')
    try:
        with open(AUTORIZACAO, encoding='utf-8') as f:
            a = json.load(f)
        de, ate = date.fromisoformat(a['de']), date.fromisoformat(a['ate'])
    except (OSError, ValueError, TypeError, KeyError) as e:
        raise ErroRotina(f'sem arquivo de autorização legível ({type(e).__name__})') from None
    if set(a) != CAMPOS or not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ', str(a['quando_utc'])):
        raise ErroRotina(f'autorização: os campos são {sorted(CAMPOS)}, com quando_utc em AAAA-MM-DDTHH:MM:SSZ')
    if not str(a['palavras']).strip().lower().startswith('pode gravar'):
        raise ErroRotina('as palavras da autorização não começam por "pode gravar"')
    fora = [d for d in dias if not de <= d <= ate]
    if fora:
        raise ErroRotina(f'autorização de {de} a {ate}: não cobre {fora[0]}')
    return de, ate


def exigir_historico(mensais):
    falta = [n for n in (f'SAB_V2_{a}_{m:02d}' for a in range(1961, 2026) for m in range(1, 13)) if n not in mensais]
    if falta:
        raise ErroRotina(f'a gravação de 1961 a 2025 não está completa no SAB_V2: faltam {len(falta)} de 780 meses (ex.: {falta[0]})')


def confere_destino(caminho):
    m = _DESTINO.fullmatch(caminho)
    try:
        dia = date(*map(int, m.groups()[1:])) if m else None
    except ValueError:
        dia = None
    if dia is None or dia < INICIO or m.group(1) not in (None, f'{dia.year}'):
        raise ErroRotina(f'destino recusado: {caminho} (só a diária do SAB_V2 e a cópia dela, de {INICIO} em diante; nunca o SAB_V1)')
