# Teste de bandas por imagem para o SAB_V2 (B9)

Rodado em 12/12/2026 06:36 UTC. Área de cerca de 1° x 1° ([-53.5, -26.6, -52.5, -25.6]), janeiro de 2026 lido do SAB_V1 (só leitura), 8 variáveis x 31 dias = 248 bandas numa imagem. Asset de teste: `SAB_SIM/TESTE_BANDAS_V2_2026_01`, apagado no fim.

Antes: não existia.

## Variante A_inteiro_misto

- Exportação: COMPLETED
- Bandas gravadas: 248 de 248; nomes e ordem iguais: sim
- Tipos gravados: {'INT [?, 65535]': 186, 'INT [-32768, 32767]': 62}
- Grade gravada: 11 x 11 pixels
- sizeBytes: 51,195 bytes (cru em 16 bits: 60,016 bytes)
- Maior erro de ida e volta por variável (limite: meia escala com folga de 1%): eto 0.00500 (limite 0.00505), hurs 0.00500 (limite 0.00505), pr 0.00999 (limite 0.01010), rsds 0.00500 (limite 0.00505), tasmax 0.00500 (limite 0.00505), tasmin 0.00500 (limite 0.00505), u2 0.00500 (limite 0.00505), vpd 0.00050 (limite 0.00051)
- Veredito: CABE: 248 bandas gravadas e lidas de volta dentro do limite
- Asset de teste: apagado e conferido.
