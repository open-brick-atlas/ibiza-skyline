"""Unabhängige Prüfung der Skizze, dann Neubau mit dem externen Skyline-Werkzeug."""

from collections import Counter
import csv
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

WURZEL = Path(__file__).resolve().parent
MODELL = WURZEL / "modell"


def pruefe(ok, meldung):
    if not ok:
        raise ValueError(meldung)


def lade(pfad):
    return json.loads(pfad.read_text(encoding="utf-8"))


def skizze():
    """Vom Stück zurück zur einzelnen Noppe, ohne Import aus skyline."""
    raster = lade(WURZEL / "ibiza.json")
    katalog = lade(WURZEL / "katalog.json")
    plan = lade(MODELL / "plan.json")
    pruefe(len(plan["pages"]) == len(raster["lagen"]) == 4, "Vier Lagen erwartet")
    bedarf = Counter()
    unten = set()
    for schritt, (seite, lage, oben, flaeche) in enumerate(zip(
            plan["pages"], raster["lagen"], [1, 2, 5, 6], [60, 25, 15, 6]), 1):
        ort = f"Schritt {schritt}"
        pruefe(seite["s"] == schritt and seite["name"] == lage["name"], f"{ort} falsch zugeordnet")
        zeilen = lage["zeilen"]
        pruefe(len(zeilen) == 6 and all(len(z) == 10 for z in zeilen), f"{ort} erwartet 10 × 6")
        soll = {(x, y): raster["farben"][c] for y, z in enumerate(zeilen)
                for x, c in enumerate(z) if c != "."}
        pruefe(len(soll) == flaeche, f"{ort} hat eine abweichende Grundfläche")
        ist = {}
        for nr, x, y, b, t, z, noppen, extras in seite["items"]:
            bedarf[nr] += 1
            pruefe(plan["parts"][nr] == katalog[nr], f"Abweichende Katalogdaten für {nr}")
            name, farbe, _, _ = katalog[nr]
            art, a, mal, c = name.split()
            pruefe(art == lage["art"] and mal == "×" and sorted([int(a), int(c)]) == sorted([b, t]),
                   f"{ort} mit falschem Format für {nr}")
            pruefe(z == oben and not extras, f"{ort} mit falscher Höhe oder Sondergeometrie")
            erwartet = sorted([i + .5, j + .5] for i in range(b) for j in range(t))
            pruefe(sorted(noppen) == erwartet, f"{ort} mit falschem Noppenbild für {nr}")
            for i in range(x, x + b):
                for j in range(y, y + t):
                    pruefe((i, j) not in ist, f"{ort} überlappt bei ({i}, {j})")
                    ist[i, j] = farbe
        pruefe(ist == soll, f"{ort} weicht in Farbe oder Umriss vom Raster ab")
        pruefe(schritt == 1 or ist.keys() <= unten, f"{ort} hat ungestützte Noppen")
        unten = set(ist)

    pruefe(sum(bedarf.values()) == 16 and len(bedarf) == 12, "16 Teile in zwölf Sorten erwartet")
    pruefe(set(bedarf) == set(plan["parts"]), "Abweichende Elementliste im Plan")
    with (MODELL / "pick-a-brick.csv").open(newline="", encoding="utf-8") as datei:
        zeilen = csv.reader(datei)
        pruefe(next(zeilen) == ["elementId", "quantity"], "Unerwartete CSV-Spalten")
        pruefe(sorted((nr, int(n)) for nr, n in zeilen) == sorted(bedarf.items()),
               "Bestellliste und Stückzahlen stimmen nicht überein")
    print("Alle vier Lagen und zwölf Bestellpositionen stimmen mit der Skizze überein.", flush=True)


def reproduzieren():
    umgebung = os.environ.copy()
    # Der Unterprozess wechselt nach skizze/. Relative Suchpfade vorher auflösen.
    pfade = [os.path.abspath(p) for p in umgebung.get("PYTHONPATH", "").split(os.pathsep) if p]
    pfade.append(str(WURZEL.parent.parent / "skyline-toolset"))
    umgebung["PYTHONPATH"] = os.pathsep.join(pfade)

    def skyline(*args):
        subprocess.run([sys.executable, "-B", "-m", "skyline", *args],
                       cwd=WURZEL, env=umgebung, check=True)

    skyline("pruefen", "--plan", "modell/plan.json", "--ldraw", "modell/modell.ldr")
    skyline("abgleich", "--plan", "modell/plan.json", "modell/pick-a-brick.csv")
    skyline("verbund", "--plan", "modell/plan.json", "--katalog", "katalog.json", "--streng")
    with TemporaryDirectory() as tmp:
        neu = Path(tmp) / "modell"
        skyline("entwurf", "ibiza.json", "--katalog", "katalog.json", "--ziel", neu)
        pruefe({p.name for p in neu.iterdir()} == {p.name for p in MODELL.iterdir()},
               "Dateien in modell/ stimmen nicht mit dem Neubau überein")
        for datei in neu.iterdir():
            pruefe(datei.read_bytes() == (MODELL / datei.name).read_bytes(),
                   f"Abweichung beim Neubau von {datei.name}")
    print("Plan, LDraw und Bestellliste sind bytegenau reproduzierbar.")


if __name__ == "__main__":
    skizze()
    reproduzieren()
