# SAB: relatório único dos resultados (V1.7 → V1.8 → correções do SAB_V2)

> **Atualização (04/12, ~13h50):** as emendas 7 e 8 do D35 vieram depois deste relatório e mudam duas linhas: na grade, o
> escoamento passa com o **M7reg** (Norte e Sul: M2 limitado à precipitação; Centro-Oeste e Sudeste: metade do fator;
> Nordeste: M0), e nos extremos entra o **X7reg** (erro do p99 37,2% → 21,7%) no lugar do LOCI95c. A decisão sobre o M2g e o
> QMfc da seção 1 ficou superada. Detalhe em `pesquisa/resultados_sab_v2/E7_F_X.md`, `E7_LOCAL.md` e `E8_LOCAL.md`.

Montado em 04/12/2026, ~08h00 (Brasília), a pedido do responsável ("De tudo desde o início como era os resultados, como ficou os que mudaram e como está atualmente os testes de correções dos demais pontos e o que mais você achar melhor para analisar os dados"). Só leitura: **nada foi gravado no SAB_V1 nem no SAB_V2**. Caminhos no branch `validacoes-2` de `adaojunior0909-85/sab-pedidos`. Detalhe dos testes da madrugada em `registro/RESULTADOS_DETALHADOS_2026-12-04.md`; tratamentos por ponto em `registro/TRATAMENTOS_POR_PONTO.md`.

**Como ler.** "V1.7" (ou E0) é o SAB_V1 de 2026 como está gravado hoje. "V1.8" é a versão estratificada com transição suave (V18S), já calculada no SAB_SIM e pronta para gravar à noite. "SAB_V2" é o pacote de correções novas (escoamento treinado, fusão com a ANA, extremos, umidade). Mudança = depois − antes, mediana por estação/bacia/ponto, IC 95% por bootstrap. Situações do D35: melhora (IC inteiro do lado bom), neutro, aviso, veto (piora além da margem com IC inteiro do lado ruim), pequeno (n < 10). Nos testes do SAB_V2, cada correção nova foi **escolhida numa metade dos dados e conferida na outra** (emendas 5 e 6, regras fixadas antes de rodar).

## 1. Resumo e recomendação

| Variável | V1.7 (hoje) | V1.8 (grava à noite) | SAB_V2: o que passou | Recomendação |
|---|---|---|---|---|
| Precipitação (automáticas, mensal) | viés −6,2%, \|viés\| 19,0% | viés −0,6%, \|viés\| 18,7% | fusão com a ANA (F2, F2o, F2r, F2h, F2reg): **nenhuma passa**; extremos: **LOCI95c** (erro do p99 37,2% → 27,2%) | gravar a V1.8 (aviso no Sul); no SAB_V2 ficar no F0 com aviso e usar o LOCI95c nos extremos |
| Precipitação (ANA no Sul, independente) | viés −3,8% | viés +5,7% (\|viés\| 17,1% → 15,5%) | — | aviso no Sul já decidido (01h00) |
| Radiação solar | viés +1,2% | igual (não passou) | — | nada; no motor, EQM (K19) |
| Vento a 2 m | viés +21,0% | +11,3% | — | no motor 2026+, EQM (K19: erro 0,36 → 0,24 m/s) |
| ETo | viés +4,5% | +3,4% | — | segue o vento |
| Escoamento (240 bacias, independente) | viés −37,5%, KGE 0,21 | −15,8%, KGE 0,43 | **M2r nas bacias** (\|viés\| 35,9% → 25,8%); **na grade não passa** (M2 e M2g) | gravar a V1.8; SAB_V2 na grade fica no E3+R2 (M0) até um M2 que respeite a física |
| Umidade do solo 0–5 cm (SMAP) | viés −12,7% | igual (U0T não entrou) | **U0b** (\|viés\| 0,062 → 0,054; ubRMSE 0,061 → 0,054) | SAB_V2 com o U0b, com ressalva no Norte (SMAP sob floresta) |
| Tmax, Tmin, UR (2026+, motor) | UR com amplitude 1,24×, vento 1,71× | igual | EQM melhora as cinco variáveis no teste 2024–2025 | mudar o motor (pede "pode" próprio, depois da V1.8 gravada) |

**Minha recomendação, em ordem:**
1. Hoje à noite: juntar o PR #5 do sab-motor (motor V1.7b), dar o "pode gravar" e gravar a V1.8 (passo a passo em `registro/PLANO_GRAVACAO_V18.md` §6). A V1.8 melhora o viés da precipitação (exceto no Sul, com aviso), do vento, da ETo e do escoamento. Única piora fora do Sul: o KGE do vento (0,47 → 0,41), porque a correção reduz a variabilidade (γ 0,67 → 0,54) junto com o viés.
2. SAB_V2: entram o **M2r nas bacias**, o **LOCI95c** nos extremos e o **U0b** na umidade. Ficam fora: a fusão F2 (em todas as formas testadas), o M2 na grade, o U0T e o QM/QMf.
3. Motor 2026+: EQM para Tmax, Tmin, UR, radiação e vento (K19), numa mudança própria.
4. Ajustes que ainda fazem sentido testar (cada um com regra nova): M2g só no Norte e no Sul (passou nas duas metades nessas regiões); F2 com a detecção do F0 só no Nordeste e Centro-Oeste e o F2 nas outras (o F2reg melhorou o Brasil na conferência, −1,0 ponto, mas falhou na escolha); QC das estações que mais pioram na V18S antes de qualquer recuo no pixel.

## 2. V1.7 → V1.8 (2026, contra estações e bacias)

Fonte: `pesquisa/resultados_cascata/METRICAS_COMPLETAS.md` (escala mensal, Brasil) e `registro/VALORES_ATUAIS_E_V18.md` (por região).

| Variável (referência) | Pontos | Viés V1.7 | Viés V1.8 | \|viés\| mediano V1.7 → V1.8 | r (mediana) | KGE (conjunto) |
|---|---|---|---|---|---|---|
| Precipitação (INMET convencionais) | 60 | −11,6% | −7,1% | 21,4% → 21,2% | 0,89 → 0,90 | 0,76 → 0,79 |
| Precipitação (INMET automáticas) | 452 | −6,2% | −0,6% | 19,0% → 18,7% | 0,89 → 0,90 | 0,83 → 0,84 |
| Precipitação (ANA no Sul, independente) | 45 | −3,8% | +5,7% | 17,1% → 15,5% | 0,79 → 0,79 | 0,50 → 0,50 |
| Radiação solar | 49 | +1,2% | +1,2% | 3,2% → 3,2% | 0,95 → 0,95 | 0,89 → 0,89 |
| Vento a 2 m | 61 | +21,0% | +11,3% | 45,7% → 39,7% | 0,64 → 0,64 | 0,47 → 0,41 |
| ETo | 29 | +4,5% | +3,4% | 6,1% → 5,6% | 0,95 → 0,95 | 0,91 → 0,93 |
| Escoamento (vazão da ANA, independente) | 240 | −37,5% | −15,8% | 47,4% → 35,6% | 0,78 → 0,82 | 0,21 → 0,43 |
| Umidade do solo 0–5 cm (SMAP, independente) | 1.989 | −12,7% | −12,7% | 22,8% → 22,8% | 0,78 → 0,78 | 0,64 → 0,64 |

### 2a. Precipitação × INMET automáticas, por região (mm/mês)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no \|viés\| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 452 | 124.38 | 116.73 | 123.50 | -6.2% | -0.7% | -5.4 | 0.46 → 0.46 | -5.4 (-6.0 a -3.5) |
| Norte | 46 | 172.45 | 164.53 | 164.53 | -4.6% | -4.6% | +0.0 | 0.36 → 0.36 | +0.0 (+0.0 a +0.0); λ 1 |
| Nordeste | 70 | 88.78 | 79.05 | 87.89 | -11.0% | -1.0% | -10.0 | 0.34 → 0.34 | -9.8 (-10.9 a -0.0); λ 1 |
| Centro-Oeste | 94 | 105.54 | 85.43 | 101.10 | -19.1% | -4.2% | -14.9 | 0.36 → 0.36 | -14.3 (-15.8 a -12.7); λ 1 |
| Sudeste | 131 | 126.96 | 119.39 | 119.39 | -6.0% | -6.0% | +0.0 | 0.50 → 0.50 | +0.0 (+0.0 a +0.0); λ 1 |
| Sul | 111 | 133.63 | 138.63 | 150.64 | +3.7% | +12.7% | +9.0 | 0.56 → 0.57 | +9.0 (+8.2 a +9.6); λ 1 |

### 2b. Vento a 2 m, por região (m/s)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no \|viés\| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 61 | 1.14 | 1.37 | 1.27 | +21.0% | +11.6% | -9.4 | 0.42 → 0.42 | -9.4 (-12.4 a -5.4) |
| Norte | 17 | 0.76 | 0.98 | 0.98 | +28.3% | +28.3% | +0.0 | 0.21 → 0.21 | +0.0 (+0.0 a +0.0); λ 1 |
| Nordeste | 20 | 1.62 | 1.98 | 1.66 | +22.6% | +2.7% | -19.9 | 0.56 → 0.56 | -19.9 (-24.1 a +3.8); λ 1 |
| Centro-Oeste | 8 | 0.83 | 1.15 | 1.15 | +38.0% | +38.0% | +0.0 | 0.44 → 0.44 | +0.0 (+0.0 a +0.0); λ 1 |
| Sudeste | 13 | 1.04 | 1.11 | 1.11 | +7.0% | +7.0% | +0.0 | 0.45 → 0.45 | +0.0 (+0.0 a +0.0); λ 1 |
| Sul | 3 | 1.37 | 1.25 | 1.25 | -8.5% | -8.5% | +0.0 | 0.53 → 0.53 | +0.0 (+0.0 a +0.0); λ 1 |

### 2c. Escoamento, por região (mm)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no \|viés\| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 240 | 247.63 | 154.70 | ≈208.52 | -41.1% | ≈-17.4% | -23.7 | — → — | -21.7 (-24.2 a -19.4) |
| Norte | 20 | 466.03 | 260.79 | ≈423.57 | -50.5% | ≈-18.8% | -31.7 | — → — | -34.9 (-42.0 a -21.5); λ 1 |
| Nordeste | 61 | 141.69 | 82.63 | ≈114.91 | -47.5% | ≈-22.1% | -25.4 | — → — | -22.8 (-26.8 a -18.6); λ 1 |
| Centro-Oeste | 32 | 224.40 | 90.93 | ≈128.78 | -61.6% | ≈-47.6% | -14.0 | — → — | -16.9 (-19.2 a -14.7); λ 1 |
| Sudeste | 87 | 258.94 | 211.43 | ≈264.47 | -20.7% | ≈-2.1% | -18.6 | — → — | -16.2 (-22.4 a +0.6); λ 1 |
| Sul | 40 | 293.99 | 139.18 | ≈185.85 | -50.0% | ≈-26.2% | -23.8 | — → — | -15.9 (-20.0 a -12.2); λ 1 |

### 2d. Umidade do solo, por região (m³/m³)

| Região | Pontos | Verdade | SAB hoje | SAB V1.8 | Viés hoje | Viés V1.8 | Diferença no \|viés\| (pontos) | r hoje → V1.8 | Mudança no DECISAO (IC 95%) |
|---|---|---|---|---|---|---|---|---|---|
| Brasil | 1989 | 0.289 | 0.252 | 0.252 | -12.7% | -12.7% | +0.0 | — → — | +0.0033 (+0.0026 a +0.0040) |
| Norte | 911 | 0.389 | 0.317 | 0.317 | -18.6% | -18.6% | +0.0 | — → — | —; λ 0 |
| Nordeste | 341 | 0.150 | 0.136 | 0.136 | -9.1% | -9.1% | +0.0 | — → — | —; λ 0 |
| Centro-Oeste | 388 | 0.222 | 0.207 | 0.207 | -6.7% | -6.7% | +0.0 | — → — | —; λ 0 |
| Sudeste | 225 | 0.219 | 0.214 | 0.214 | -2.5% | -2.5% | +0.0 | — → — | —; λ 0 |
| Sul | 124 | 0.326 | 0.343 | 0.343 | +5.2% | +5.2% | +0.0 | — → — | —; λ 0 |

O que piora na V1.8: o **Sul** na precipitação (automáticas +3,7% → +12,7%; ANA −3,8% → +5,7%; decisão de 04/12 01h00: entra com aviso), o estrato de intensidade < 1 mm (garoa: o |viés| relativo explode com totais pequenos) e estações isoladas (lista em `TRATAMENTOS_POR_PONTO.md` §1, com QC pendente). O vento e o escoamento melhoram em todas as regiões em que a correção entra.

## 3. SAB_V2: escoamento

### 3a. M2 nas bacias (V4: 439 bacias, vazão da ANA 2019–2025)

| Lugar | n | Métrica | M0 | M2 | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| **Brasil** | 439 | KGE | 0.449 | 0.675 | +0.225 (+0.196 a +0.261) | melhora |
| **Brasil** | 439 | \|viés\| % | 29.9 | 17.4 | -12.5 (-14.3 a -10.0) | melhora |
| Norte | 34 | KGE | 0.562 | 0.730 | +0.168 (+0.069 a +0.260) | melhora |
| Norte | 34 | \|viés\| % | 26.7 | 14.5 | -12.3 (-17.2 a -0.3) | melhora |
| Nordeste | 72 | KGE | 0.091 | 0.332 | +0.242 (+0.026 a +0.566) | melhora |
| Nordeste | 72 | \|viés\| % | 36.7 | 29.5 | -7.2 (-18.6 a +2.2) | neutro |
| Centro-Oeste | 51 | KGE | 0.288 | 0.596 | +0.308 (+0.186 a +0.343) | melhora |
| Centro-Oeste | 51 | \|viés\| % | 52.7 | 29.2 | -23.5 (-29.4 a -15.4) | melhora |
| Sudeste | 163 | KGE | 0.369 | 0.719 | +0.350 (+0.261 a +0.415) | melhora |
| Sudeste | 163 | \|viés\| % | 28.6 | 17.3 | -11.3 (-16.6 a -7.7) | melhora |
| Sul | 119 | KGE | 0.628 | 0.730 | +0.102 (+0.065 a +0.137) | melhora |
| Sul | 119 | \|viés\| % | 24.8 | 13.2 | -11.6 (-14.7 a -8.8) | melhora |

### 3b. M2r (recuo para o M0 no Parnaíba), conferência em 2026 (240 bacias)

| Lugar | n | Métrica | M0 | M2r | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| **Brasil** | 240 | \|viés\| % | 35.9 | 25.8 | -10.0 (-16.1 a -5.5) | melhora |
| Norte | 20 | \|viés\| % | 29.4 | 25.5 | -3.9 (-13.5 a +3.8) | neutro |
| Nordeste | 61 | \|viés\| % | 46.1 | 34.6 | -11.5 (-24.9 a +3.5) | neutro |
| Centro-Oeste | 32 | \|viés\| % | 51.0 | 28.1 | -22.9 (-31.6 a -15.8) | melhora |
| Sudeste | 87 | \|viés\| % | 24.2 | 17.6 | -6.6 (-15.4 a -0.2) | melhora |
| Sul | 40 | \|viés\| % | 41.5 | 36.6 | -4.8 (-11.2 a +9.9) | neutro |

Decisão (emenda 5): **entra o M2r**. Aviso em western_ne_atlantic (+6,1 pontos, IC −33,4 a +22,8).

### 3c. M2 na grade (922 pixels, 2026)

| Região | Pixels | Pixel-meses | M0 (mm/mês, mediana) | M2 | Mudança M2 − M0 | Bacias 2026: M2 − M0 (viés %) | Mesma direção? | Cortados | No limite |
|---|---|---|---|---|---|---|---|---|---|
| Norte | 199 | 1990 | 37.2 | 50.6 | +4.1 | +3.5 | sim | 15.8% | 2.4% |
| Nordeste | 200 | 1999 | 0.8 | 0.9 | +0.0 | -7.0 | não | 6.2% | 10.0% |
| Centro-Oeste | 200 | 2000 | 3.8 | 8.1 | +1.5 | +18.6 | sim | 19.1% | 9.8% |
| Sudeste | 200 | 2000 | 8.3 | 17.8 | +3.8 | +2.8 | sim | 14.1% | 10.0% |
| Sul | 122 | 1220 | 39.1 | 40.7 | +4.5 | +9.3 | sim | 0.6% | 0.3% |

Não passa (emenda 5): 12,0% dos pixel-meses passam da precipitação, 7,0% no limite do modelo, Nordeste com direção oposta.

**M2g (emenda 6: limite na precipitação + recuo por pixel), metade de conferência:**

| Região | Pixels | Recuados | Volume cortado | No limite | M0 (mediana) | M2g (mediana) | M2g − M0 | Bacias 2026 (M2 − M0, viés %) | Mesma direção? | Decisão |
|---|---|---|---|---|---|---|---|---|---|---|
| Norte | 100 | 21% | 1.4% | 0.1% | 38.8 | 53.1 | +2.0 | +3.5 | sim | passa |
| Nordeste | 100 | 23% | 0.5% | 6.1% | 0.7 | 0.6 | +0.0 | -7.0 | não | não passa |
| Centro-Oeste | 100 | 63% | - | - | - | - | - | - | - | região no M0 (d) |
| Sudeste | 100 | 48% | - | - | - | - | - | - | - | região no M0 (d) |
| Sul | 61 | 0% | 0.0% | 0.3% | 39.7 | 39.5 | +4.3 | +9.3 | sim | passa |

Não passa: Centro-Oeste e Sudeste precisariam de recuo em mais de 30% dos pixels, e no Nordeste o M2g não muda nada (+0,0) enquanto nas bacias o M2 reduz o viés (−7,0). Norte e Sul passam nas duas metades. Achado: o próprio M0 passa da precipitação do mês em 6,4% dos pixel-meses.

## 4. SAB_V2: precipitação (fusão com a ANA, 687 automáticas)

| Candidato | O que é | Escolha | Conferência | Resultado |
|---|---|---|---|---|
| F2 | fusão com a ANA | \|viés\| −0,9 (IC −2,3 a +0,01) | — | não passa (A por 0,01) |
| F2o | F2 + dias de chuva do F0 | \|viés\| +6,7 (veto) | — | não passa |
| F2r | F2 com recuo nas regiões com veto na detecção | = F2 | — | não passa |
| F2h | ocorrência do F0, quantidade do F2 | \|viés\| +3,1 (veto) | +1,8 | não passa |
| F2reg | F2 só no N, NE, CO e Sul | não passa no A | \|viés\| −1,0 (IC −2,1 a −0,1), vetos na detecção no NE e CO | não passa |

Resultado: **fica o F0 com aviso**. O F2 melhora muito a correlação diária (0,43 → 0,60; Sul 0,49 → 0,81) e o alarme falso (47% → 38%), mas o |viés| mensal não melhora de forma firme e a detecção cai no Nordeste.

### 4a. F2reg na metade de conferência

| Lugar | n | Métrica | F0 | F2reg | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| **Brasil** | 340 | \|viés\| % | 10.1 | 9.1 | -1.0 (-2.1 a -0.1) | melhora |
| **Brasil** | 340 | detecção % | 80.8 | 80.7 | -0.2 (-1.0 a +0.7) | neutro |
| Norte | 44 | \|viés\| % | 8.1 | 7.8 | -0.4 (-1.8 a +1.4) | neutro |
| Norte | 44 | detecção % | 86.7 | 85.3 | -1.4 (-3.0 a -0.3) | neutro |
| Nordeste | 75 | \|viés\| % | 13.5 | 9.1 | -4.3 (-7.5 a -0.5) | melhora |
| Nordeste | 75 | detecção % | 80.8 | 76.4 | -4.4 (-7.8 a -1.7) | veto |
| Centro-Oeste | 71 | \|viés\| % | 12.0 | 11.3 | -0.8 (-5.1 a +1.8) | neutro |
| Centro-Oeste | 71 | detecção % | 81.3 | 78.3 | -3.0 (-6.0 a -1.0) | veto |
| Sudeste | 76 | \|viés\| % | 7.5 | 7.5 | +0.0 (+0.0 a +0.0) | neutro |
| Sudeste | 76 | detecção % | 81.3 | 81.3 | +0.0 (+0.0 a +0.0) | neutro |
| Sul | 74 | \|viés\| % | 10.1 | 10.2 | +0.1 (-2.0 a +2.3) | neutro |
| Sul | 74 | detecção % | 75.3 | 83.6 | +8.3 (+6.0 a +10.4) | melhora |

## 5. SAB_V2: extremos (p99 dos dias ≥ 1 mm; ajuste 2000–2012 na metade de escolha, medida 2013–2026 na outra)

| Candidato | Erro do p99 (Brasil) | \|viés\| mensal | Correlação | Alarme falso | Passa? |
|---|---|---|---|---|---|
| X1 (sem correção) | 37,2% | 9,8% | 0,432 | 46,9% | — |
| QM | 11,2% | 50,0% (veto em tudo) | 0,430 | — | não (defeito: não corrige a frequência) |
| QMc | 31,6% | 9,8% | 0,432 | 44,9% | sim |
| LOCI | 16,4% | 11,9% (vetos) | 0,402 | — | não |
| QMf | 12,0% | 12,3% (vetos N, CO) | 0,400 | 38,1% | não |
| QMfc | 12,2% | 9,8% | 0,397 (−0,035) | 38,2% | não (correlação) |
| **LOCI95c** | **27,2%** | 9,8% | 0,417 (−0,015) | 46,7% | **sim, entra** |

### 5a. LOCI95c por região

| Lugar | n | Métrica | X1 | LOCI95c | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| **Brasil** | 305 | erro do p99 % | 37.2 | 27.2 | -10.0 (-11.2 a -8.4) | melhora |
| **Brasil** | 340 | \|viés\| % | 9.8 | 9.8 | +0.0 (-0.2 a +0.2) | neutro |
| Norte | 44 | erro do p99 % | 39.3 | 23.5 | -15.8 (-19.6 a -11.9) | melhora |
| Norte | 44 | \|viés\| % | 8.1 | 8.1 | +0.0 (-0.3 a +0.2) | neutro |
| Nordeste | 74 | erro do p99 % | 35.4 | 27.3 | -8.2 (-10.6 a -5.5) | melhora |
| Nordeste | 75 | \|viés\| % | 13.5 | 13.5 | -0.0 (-0.1 a +0.1) | neutro |
| Centro-Oeste | 56 | erro do p99 % | 42.9 | 33.5 | -9.4 (-12.4 a -5.6) | melhora |
| Centro-Oeste | 71 | \|viés\| % | 10.4 | 10.5 | +0.1 (-0.2 a +0.4) | neutro |
| Sudeste | 76 | erro do p99 % | 41.2 | 29.2 | -12.0 (-13.6 a -10.2) | melhora |
| Sudeste | 76 | \|viés\| % | 9.7 | 9.7 | -0.0 (-0.3 a +0.2) | neutro |
| Sul | 55 | erro do p99 % | 23.1 | 20.0 | -3.1 (-5.4 a -0.3) | melhora |
| Sul | 74 | \|viés\| % | 9.6 | 9.5 | -0.0 (-0.1 a +0.1) | neutro |

Leitura: o QMfc é o que mais acerta os extremos (12,2%) sem mexer no total do mês, mas a correlação diária cai 0,035 (o limite fixado era 0,02). Se o responsável aceitar uma queda de correlação maior em troca dos extremos, esse é o candidato; pela regra, entra o LOCI95c.

## 6. SAB_V2: umidade do solo

### 6a. Contra o SMAP L3 (emenda 6): U0b na metade de conferência, 2026

| Lugar | n | Métrica | U0 | U0b | Mudança (IC 95%) | Situação |
|---|---|---|---|---|---|---|
| **Brasil** | 980 | \|viés\| m³/m³ | 0.062 | 0.054 | -0.008 (-0.014 a -0.002) | melhora |
| **Brasil** | 980 | ubRMSE m³/m³ | 0.061 | 0.054 | -0.006 (-0.008 a -0.004) | melhora |
| Norte | 443 | \|viés\| m³/m³ | 0.088 | 0.070 | -0.018 (-0.030 a -0.007) | melhora |
| Norte | 443 | ubRMSE m³/m³ | 0.082 | 0.078 | -0.005 (-0.008 a -0.002) | melhora |
| Nordeste | 172 | \|viés\| m³/m³ | 0.027 | 0.028 | +0.001 (-0.003 a +0.004) | neutro |
| Nordeste | 172 | ubRMSE m³/m³ | 0.041 | 0.039 | -0.001 (-0.003 a -0.000) | melhora |
| Centro-Oeste | 192 | \|viés\| m³/m³ | 0.048 | 0.053 | +0.006 (-0.009 a +0.012) | neutro |
| Centro-Oeste | 192 | ubRMSE m³/m³ | 0.056 | 0.047 | -0.009 (-0.011 a -0.006) | melhora |
| Sudeste | 112 | \|viés\| m³/m³ | 0.056 | 0.058 | +0.002 (-0.005 a +0.006) | neutro |
| Sudeste | 112 | ubRMSE m³/m³ | 0.050 | 0.040 | -0.010 (-0.013 a -0.008) | melhora |
| Sul | 61 | \|viés\| m³/m³ | 0.076 | 0.072 | -0.004 (-0.013 a +0.004) | neutro |
| Sul | 61 | ubRMSE m³/m³ | 0.060 | 0.060 | +0.000 (-0.005 a +0.003) | neutro |

Viés SAB − SMAP (2024–2026, todos os pontos): Norte −0,080; Nordeste −0,012; Centro-Oeste −0,013; Sudeste −0,007; Sul +0,020 m³/m³. Contra o GLDAS (1961–2025) o quadro é o oposto: Norte +0,008 e NE/CO/SE ≈ −0,07. Ressalva: sob floresta densa o SMAP é menos confiável, e o U0b se apoia nele.

### 6b. O que já se sabia (emenda 5)

- Degrau de 2015: +0,0043 m³/m³, **não é especial** (anos-placebo até 0,0072); o lado é o GLDAS.
- Porosidade da grade × do ponto: mediana −0,001 (mesmo teto).
- U0T (teto na porosidade): ubRMSE 0,0618 → 0,0614 no V4, mas +0,0033 na cascata (E5); só no Norte (U0Tn) não passa na escolha.

## 7. Motor 2026+ e auditorias

| Item | Resultado | Situação |
|---|---|---|
| K19 D5: EQM × correção atual (teste 2024–2025, 150 pixels A) | Tmax 1,10 → 1,03 °C; Tmin 0,79 → 0,78 °C; UR 4,40 → 3,42 (razão dos desvios 1,24 → 1,03); radiação 2,34 → 2,19; vento 0,363 → 0,239 m/s (razão 1,71 → 1,19); chuva 4,01 → 4,24 mm (piora) | EQM recomendado para as cinco variáveis; chuva fica |
| K7: Tmax do GFS corrigida (set–nov/2025) | 4 de 7 números reproduzem; diferença máxima nacional 2,3 e 1,95 °C (roteiro: 2,9 e 2,6) | conclusão mantida, efeito ~0,6 °C menor |
| K17, K19 D1–D6 e K1–K7 | ver `TRATAMENTOS_POR_PONTO.md` §10 | documentar e corrigir na leitura onde couber |
| MODIS (resolução nativa) | 12 exportações sem memória; divididas em grupos de 4 estados e religadas às 06h57 | rodando |

## 8. Pontos que pioram (resumo; lista completa no inventário)

- **Precipitação, V18S:** convencionais c:82890 (+53,9 pontos de \|viés\|), c:82296 (+27,5), c:83097 (+15,3); automáticas a:A819 (+6.917,9, defeito provável da estação), A837 (+117,1), A901 (+80,3); ANA n:3055019 (+1.235,2), 2956017 (+242,9). Tratamento: QC da estação antes de qualquer recuo no pixel.
- **Escoamento:** Parnaíba (recuo no M2r); western_ne_atlantic (aviso); bacias 33330000 (+117,9), 17090000 (+77,8), 18200000 (+74,5).
- **Umidade:** 1.293 pontos com \|viés\| > 0,05 contra o GLDAS (o U0b trata o viés contra o SMAP); mais secos: 984 (Norte), 813 (Sudeste), 1503 (Centro-Oeste).
- **Grade do M2:** Centro-Oeste (19% dos pixel-meses passam da precipitação), Norte (16%), Sudeste (14%).

## 9. Arquivos

`pesquisa/resultados_cascata/METRICAS_COMPLETAS.md`, `registro/VALORES_ATUAIS_E_V18.md`, `pesquisa/resultados_sab_v2/` (D35_*.csv, TRATAMENTO_*.md/csv, M2_PIXELS.md, E6_F_X.md, E6_M2G.md, E6_U.md, E6_*.csv), `pesquisa/resultados_d13/` (DEGRAU_2015_VIES_SECO.md, CONFERENCIA_POROSIDADE_GLDAS.md), `rotinas/resultados/k19/2026-12-03/`, `rotinas/resultados/k1_k7/k7/`, `pesquisa/PROTOCOLO_D35_EVIDENCIAS.md` (emendas 5 e 6), `registro/AUDITORIA_PROJETO.md`.
