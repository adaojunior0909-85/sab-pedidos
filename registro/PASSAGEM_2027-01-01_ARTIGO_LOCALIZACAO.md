# Passagem: conversa do artigo, 01/01/2027 (~03h10 de Brasília)

## Feito
- Conferência da localização das 29.979 estações e registro nº 568 (`pesquisa/conferencia_localizacao_2026-12-31/`).
- Nada mudou em dados, código da conta, protocolo, fila ou rodada em andamento.

## Quem faz o quê (como está hoje)
- Baixa das telemétricas da ANA (nº 565 e 567): refazer as partes com erro e auditar é da conversa "Continuar o SAB V2 parado". A conversa do artigo não refaz e não audita.
- A baixa está fora da validação cruzada: uma não depende da outra.
- Cópia permanente (Release `telemetricas-ana-2000-2025`), pedida por ele em 31/12: não está no nº 567. A conversa do artigo tem um lembrete para 02/01 (09h07 de Brasília). Proposta feita a ele, ainda sem resposta: passar também para a conversa da validação.

## Pendente
- Ele: guardar os arquivos completos da conferência (SHA-256 na pasta).
- Rodada nova: os quatro pontos do nº 568 (ver o topo do CONTINUAR_AQUI).
- Artigo: refazer o resumo gráfico e a Figura 2 com as coordenadas já corrigidas da 83615 e da 83490 (LAT-4 e LON-1).

## Erros a evitar
- O Colab pode montar outra conta Google: a célula lê sem login.
- O código de município do inventário da ANA é errado em alguns postos: conferir também pelo nome e pela UF.
