## Nota datada de 27/12/2026 (nº 518): limites da conferência final da montagem, revistos antes de qualquer resultado
**Autorização:** a autorização ampliada dele de 26/12/2026, 19:57:03 UTC (nº 495, regra 0d), que inclui os 9 pontos da auditoria e o código que falta. Fecha o ponto 1 da auditoria de 26/12 e a revisão dos limites que a nota do nº 464 marcou "recomendação (rever)". Recomendação do decisor-sab, seguida. Continua valendo: com qualquer valor impossível o mês não sai, e nada é corrigido.

**Regra 5, o que já foi visto:** nenhum erro da validação cruzada e nenhum valor da grade própria existem. Os extremos do SAB_V1 já publicados (K19 e K26) foram lidos.

1. **Déficit de pressão de vapor, limite físico:** de 0 até a pressão de saturação do vapor (FAO-56, eq. 11) na maior temperatura do ar do dia. Se falta a mínima, vale a máxima; se falta a máxima, vale só o teto fixo de 12,34 kPa, a saturação a 50 °C, que vale sempre.
2. **Déficit de pressão de vapor, conferência da conta (só na montagem):** no pixel em que ele, as temperaturas máxima e mínima do ar e a umidade relativa do ar vêm da mesma fonte, tem de ser igual à conta da FAO-56 com essas bandas, com folga de 0,0005 kPa. Valor de um lado e vazio do outro também para. Onde as fontes se misturam (ET-1), vale só o item 1. Sem a fonte de cada pixel, a montagem para.
3. **Transpiração da vegetação:** deixa de ter o máximo fixo de 12 mm; vai de 0 até a evapotranspiração real, que não passa da de referência.
4. **Confirmados, sem mudar:** precipitação, temperaturas do ar, umidade relativa do ar, velocidade do vento a 2 m, radiação solar de 0 a 45 MJ/m²/dia (acima do maior valor no topo da atmosfera no Brasil, 44,3), temperaturas do solo e da superfície, evapotranspiração real a partir de −2 mm e escoamentos. A umidade volumétrica do solo até 0,9 m³/m³ e a evapotranspiração sem máximo são do cartão dele (nº 464).
5. Os itens 1 e 3 valem também na comparação SAB_V1 × SAB_V2 (nº 491; nota no protocolo dela). O item 2, não: o SAB_V1 usa outra equação de saturação.
6. **Código:** `montagem_v2.py` e `juntar_tudo_v2.py`; testes em `teste_montagem_v2.py`, `teste_juntar_tudo_v2.py`, `teste_agua_solo_v2.py` e `teste_gravar_v2_ee.py`. Nenhum módulo da conta muda (`conta_sha` igual). Só dados inventados.

Nada aqui é o "pode gravar" do V2.
