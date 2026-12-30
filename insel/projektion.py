"""Ortskoordinaten separat und ohne Download der GIS-Rohdaten projizieren."""

import argparse
import json
from pathlib import Path

from pyproj import Transformer

DATEN = Path(__file__).resolve().parent / "daten"
M, B, T = 400, 112, 88
X, Y = 340450, 4332500  # NW-Ecke in UTM 31N
utm = Transformer.from_crs(4326, 32631, always_xy=True).transform
# Referenzpunkte im Inselinneren als Zellindizes. Die Reihenfolge ist die stabile ID.
INSELN = {"Eivissa": (54, 37), "sa Conillera": (11, 40), "Es Vedrà": (8, 72), "Tagomago": (106, 27)}


def positionen(orte):
    pos = {}
    for ort in orte:
        x, y = utm(ort["lon"], ort["lat"], errcheck=True)
        if ort["id"] in pos or not (X <= x < X + B * M and Y - T * M < y <= Y):
            raise ValueError(f"Doppelter oder ungültiger Ort: {ort['id']}")
        pos[ort["id"]] = [round((x - X) / M, 4), round((Y - y) / M, 4)]
    return pos


def berechne():
    return positionen(json.loads((DATEN / "orte.json").read_text(encoding="utf-8")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Nur prüfen, nichts schreiben")
    args = parser.parse_args()
    ziel = DATEN / "positionen.json"
    daten = berechne()
    if args.check:
        if json.loads(ziel.read_text(encoding="utf-8")) != daten:
            parser.error("Positionen veraltet. Neu erzeugen mit python3 insel/projektion.py")
    else:
        ziel.write_text(json.dumps(daten, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"{len(daten)} Standorte in WGS 84 / UTM 31N")
