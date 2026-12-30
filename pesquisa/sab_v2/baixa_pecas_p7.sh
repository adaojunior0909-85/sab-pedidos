#!/usr/bin/env bash
# Baixa de OUTRA rodada os pacotes cifrados cujo nome começa com o prefixo, sem abrir nenhum: cada um em DESTINO/<nome>/.
# [30/12/2026] No lugar da actions/download-artifact@v4, que leu só os primeiros 100 artefatos da rodada (eram 132).
# Uso: baixa_pecas_p7.sh RODADA PREFIXO DESTINO   (precisa de GH_TOKEN com actions: read)
set -eo pipefail
rodada=$1; prefixo=$2; destino=$3
base="repos/$GITHUB_REPOSITORY/actions/runs/$rodada/artifacts?per_page=100&page="
lista=$(mktemp); zip=$(mktemp)
total=$(gh api "${base}1" --jq .total_count)
pg=1
while :; do
  antes=$(wc -l < "$lista")
  gh api "$base$pg" --jq '.artifacts[]|[.id,.name]|@tsv' >> "$lista"
  [ "$(wc -l < "$lista")" -gt "$antes" ] || break
  pg=$((pg + 1))
done
[ "$(wc -l < "$lista")" -eq "$total" ] || { echo "a lista trouxe $(wc -l < "$lista") artefatos de $total"; exit 1; }
n=0
while IFS=$'\t' read -r id nome; do
  case "$nome" in "$prefixo"*) ;; *) continue ;; esac
  for t in 1 2 3; do                                   # o GitHub às vezes responde 503: até 3 tentativas
    if gh api "repos/$GITHUB_REPOSITORY/actions/artifacts/$id/zip" > "$zip"; then break; fi
    echo "baixar $nome falhou (tentativa $t de 3)"
    [ "$t" -lt 3 ] || exit 1
    sleep "${ESPERA:-60}"
  done
  mkdir -p "$destino/$nome"
  unzip -q -o "$zip" -d "$destino/$nome"
  n=$((n + 1))
done < <(sort -n "$lista")           # do mais velho ao mais novo: num nome repetido fica o mais novo
echo "baixados: $n de $total artefatos da rodada $rodada"
[ "$n" -gt 0 ] || { echo "nenhum artefato começa com $prefixo"; exit 1; }
