# Definições operacionais escritas ANTES de olhar as séries (11/12/2026)

Status: **proposta para a emenda dos limites**, não decisão. Leitura operacional do executor para os pontos do §2b.2
que o protocolo deixa sem número.

1. Dias em comum de um par: dias em que as DUAS séries têm precipitação diária presente (dia a dia, mesma data
   nominal, defasagem 0).
2. Mínimo de dias em comum para decidir um par: **365**. Com menos de 365 o par não é decidido nem por r nem por
   "idênticos": fica **inconclusivo**.
3. r: correlação de Pearson da precipitação diária nos dias em comum (defasagem 0).
4. "Valores idênticos": |diferença| ≤ 0,05 mm em **≥ 99%** dos dias em comum (mesmo mínimo de 365 dias).
5. Decisão de um par a ≤ 1 km: n < 365 → inconclusivo; idênticos → duplicata (idênticos); senão r ≥ 0,99 →
   duplicata (r); senão → não duplicata (para ANA convencional × telemétrica: "co-localizado, instrumentos
   diferentes").
6. Dia com dado (para o tamanho mínimo): precipitação presente, sem nenhum controle de qualidade (o QC ainda não tem
   limites). INMET convencional: campo PRECIPITACAO não nulo; INMET automática: coluna de precipitação não vazia no cache do M1
   (dia de 12 a 12 UTC com ≥ 22 horas, regra do próprio cache); ANA convencional: valor ≥ 0 com qualquer status;
   ANA telemétrica: dia presente no JSON (≥ 22 horas, regra do próprio cache).
7. Tamanho mínimo PROVISÓRIO (pré-QC): ≥ 1 ano civil com dias com dado ≥ 80% dos dias do ano civil (≥ 292 em 365,
   ≥ 293 em 366). O denominador é sempre o ano civil inteiro, também em 2026.
8. Distância: haversine, raio 6.371,0 km.
9. Fora do Brasil: distância da coordenada ao limite do país > 50 km.
10. r em defasagem ±1 dia é calculado só como informação; NÃO entra na decisão (a defasagem do §2b.2.3 não tem limite
    fixado).
Fri Dec 11 16:50:22 UTC 2026
