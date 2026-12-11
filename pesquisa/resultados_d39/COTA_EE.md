# Cota e ocupação do Earth Engine no projeto clima-492922 (só leitura)

Tarefa `d39_cota_ee` (item 8 do "Pode tudo" de 11/12/2026, 16h00). Nada foi gravado no Earth Engine.

## 1. Cota da raiz

- `getAssetRootQuota`:

```
{
 "asset_count": {
  "usage": 28114,
  "limit": 50000
 },
 "asset_size": {
  "usage": 114994856543,
  "limit": 268435456000
 }
}
```

- número de assets: uso 28.114 de 50.000 (56,2 %)
- tamanho: uso 114,99 GB de 268,44 GB (42,8 %)

- `getAsset(raiz)`:

```
{
 "type": "FOLDER",
 "name": "projects/clima-492922/assets",
 "id": "projects/clima-492922/assets",
 "quota": {
  "sizeBytes": "114994856543",
  "maxSizeBytes": "268435456000",
  "assetCount": "28114",
  "maxAssets": "50000"
 }
}
```


## 2. Assets da raiz

| Asset | Tipo | Filhos | Soma de sizeBytes dos filhos | Filhos sem sizeBytes |
|---|---|---|---|---|
| `Baselines` | FOLDER | 4 | 0,00 GB | 4 |
| `Baselines/Limiares_Historico_1961_1990` | IMAGE_COLLECTION | 12 | 0,37 GB | 0 |
| `Baselines/Limiares_Operacional_1991_2020` | IMAGE_COLLECTION | 12 | 0,37 GB | 0 |
| `Baselines/Normais_Historico_1961_1990` | IMAGE_COLLECTION | 12 | 0,28 GB | 0 |
| `Baselines/Normais_Operacional_1991_2020` | IMAGE_COLLECTION | 12 | 0,28 GB | 0 |
| `RONI_CPC_v6` | TABLE | — | — | 1 |
| `RONI_Calibrado_Sazonal_1950_1980` | TABLE | — | — | 1 |
| `SAB_BACKUP_2026_V17` | IMAGE_COLLECTION | 352 | 1,51 GB | 0 |
| `SAB_MASCARA_QUALIDADE` | IMAGE | — | — | 1 |
| `SAB_SIM` | FOLDER | 15 | 0,00 GB | 15 |
| `SAB_SIM/E0` | IMAGE_COLLECTION | 350 | 1,50 GB | 0 |
| `SAB_SIM/E1` | IMAGE_COLLECTION | 350 | 1,50 GB | 0 |
| `SAB_SIM/E2` | IMAGE_COLLECTION | 350 | 1,50 GB | 0 |
| `SAB_SIM/E3` | IMAGE_COLLECTION | 350 | 1,50 GB | 0 |
| `SAB_SIM/E4` | IMAGE_COLLECTION | 350 | 1,53 GB | 0 |
| `SAB_SIM/E5` | IMAGE_COLLECTION | 350 | 1,53 GB | 0 |
| `SAB_SIM/ENSAIO` | IMAGE_COLLECTION | 18 | 0,08 GB | 0 |
| `SAB_SIM/M7REG_2026` | IMAGE_COLLECTION | 0 | 0,00 GB | 0 |
| `SAB_SIM/M7REG_2026_ETAPAS` | IMAGE_COLLECTION | 35 | 0,10 GB | 0 |
| `SAB_SIM/M7REG_2026_MESES` | IMAGE_COLLECTION | 11 | 0,02 GB | 0 |
| `SAB_SIM/V18D_PROVA` | IMAGE_COLLECTION | 2 | 0,01 GB | 0 |
| `SAB_SIM/V18E` | IMAGE_COLLECTION | 350 | 1,53 GB | 0 |
| `SAB_SIM/V18S` | IMAGE_COLLECTION | 350 | 1,53 GB | 0 |
| `SAB_SIM/V19R` | IMAGE_COLLECTION | 305 | 1,35 GB | 0 |
| `SAB_SIM/V19S` | IMAGE_COLLECTION | 350 | 1,53 GB | 0 |
| `SAB_V1` | IMAGE_COLLECTION | 24.101 | 96,20 GB | 0 |
| `SAB_V1_TMP` | IMAGE_COLLECTION | 0 | 0,00 GB | 0 |
| `SICSB_1986_2025` | IMAGE_COLLECTION | 12 | 0,09 GB | 0 |
| `SICSB_EQM_1986_2025` | IMAGE_COLLECTION | 12 | 0,27 GB | 0 |
| `SICSB_MATRIZ_GFS` | IMAGE_COLLECTION | 12 | 0,08 GB | 0 |
| `SICSB_MATRIZ_GFS_V2` | IMAGE_COLLECTION | 12 | 0,30 GB | 0 |
| `SICSB_SOLO_2015_2025` | IMAGE_COLLECTION | 12 | 0,06 GB | 0 |

- Assets contados (raiz + dois níveis): 28.114
- Soma de sizeBytes lida: 114,99 GB (1 GB = 10⁹ bytes; abaixo de dois níveis nada foi aberto)

## 3. SAB_V1

- imagens na coleção: 24.101
- imagem lida: `projects/clima-492922/assets/SAB_V1/SAB_2026_12_26`; sizeBytes: 3.446.031 bytes (0,00 GB)

| Banda | Tipo do pixel |
|---|---|
| RH | `{"type": "PixelType", "precision": "float"}` |
| et_potencial | `{"type": "PixelType", "precision": "float"}` |
| et_real | `{"type": "PixelType", "precision": "float"}` |
| pr_mm | `{"type": "PixelType", "precision": "float"}` |
| rs | `{"type": "PixelType", "precision": "float"}` |
| runoff_sub_mm | `{"type": "PixelType", "precision": "float"}` |
| runoff_sup_mm | `{"type": "PixelType", "precision": "float"}` |
| soil_moisture_0_100cm_m3_m3 | `{"type": "PixelType", "precision": "float"}` |
| soil_moisture_0_5cm_m3_m3 | `{"type": "PixelType", "precision": "float"}` |
| tfolha_C | `{"type": "PixelType", "precision": "float"}` |
| tmax_C | `{"type": "PixelType", "precision": "float"}` |
| tmin_C | `{"type": "PixelType", "precision": "float"}` |
| transpiracao_mm | `{"type": "PixelType", "precision": "float"}` |
| tsolo_C | `{"type": "PixelType", "precision": "float"}` |
| u2 | `{"type": "PixelType", "precision": "float"}` |
| vpd | `{"type": "PixelType", "precision": "float"}` |

