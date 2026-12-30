#!/usr/bin/env bash
# Aus dem Projektstamm nach varianten.py aufrufen.
set -euo pipefail
ziel="${1:?Verzeichnis mit den drei Modellen angeben}"

pruefe() {
  local ordner="$ziel/modell/$1"
  local plan="$ordner/plan.json"
  python3 -m skyline pruefen --plan "$plan" --ldraw "$ordner/ibiza.ldr"
  python3 -m skyline abgleich --plan "$plan" "$ordner/pick-a-brick.csv"
  python3 -m skyline verbund --plan "$plan" --katalog insel/daten/katalog.json --streng
  python3 -m skyline kosten --plan "$plan" --katalog insel/daten/kosten.json --streng --json "$ordner/kosten.json"
  python3 -m skyline stabilitaet --plan "$plan" --bis 3 --zusammenhaengend --volle-auflage \
    --max-fugen "$2" --max-engstellen "$3" --max-abtrennbar "$4" --json "$ordner/bis3.json"
  python3 -m skyline stabilitaet --plan "$plan" --gesamt --zusammenhaengend --volle-auflage \
    --max-fugen "$5" --max-engstellen "$6" --max-abtrennbar "$7" --json "$ordner/gesamt.json"
}

# Jeweils maximal deckungsgleiche Abschnitte, kritische Kontakte und
# abtrennbare Teile. Erst Lagen 1–3, dann das vollständige Modell.
pruefe 1x   340 205 1  1127 573 3
pruefe 2-5x 239 199 2  2206 865 4
pruefe 5x   196 138 2  2957 987 9

# Identischer Zweilagensockel (siehe test_varianten.py). Die bisherigen
# direkten Downloadadressen bleiben als Kopien der 1×-Referenz erhalten.
python3 -m skyline stabilitaet --plan "$ziel/modell/1x/plan.json" --zusammenhaengend \
  --volle-auflage --max-fugen 0 --max-engstellen 29 --max-abtrennbar 1 \
  --biegung --json "$ziel/stabilitaet.json"
for slug in 1x 2-5x 5x; do
  cp "$ziel/stabilitaet.json" "$ziel/modell/$slug/"
done
cp "$ziel"/modell/1x/{ibiza.ldr,pick-a-brick.csv,plan.json,gesamt.json,kosten.json} "$ziel/"
