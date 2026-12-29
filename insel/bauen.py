"""Erzeugt den Inselentwurf ohne Netzzugriff aus den versionierten Noppenrastern."""

import argparse
import json
import sys
from pathlib import Path

from bauwerke import BAUTEN
from belegung import belegen
from steg import streifen

HIER = Path(__file__).resolve().parent
DATEN = HIER / "daten"
if (HIER.parents[1] / "skyline-toolset" / "skyline").is_dir():
    sys.path.append(str(HIER.parents[1] / "skyline-toolset"))
import skyline
from skyline import bestand, entwurf, verbund

CREDIT = (
    "© OpenStreetMap-Mitwirkende, ODbL 1.0, https://www.openstreetmap.org/copyright · "
    "produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence "
    "and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved."
)
PALETTE = {
    "A": "Light Bluish Grey",
    "M": "Dark Blue",
    "T": "Tan",
    "F": "Dark Tan",
    "S": "Sand Blue",
    "G": "Green",
    "D": "Dark Green",
    "H": "Dark Bluish Grey",
    "R": "Dark Red",
    "W": "White",
    "B": "Black",
    "L": "Yellow",
}


def lade(name):
    return bestand.lesen(DATEN / f"{name}.json")


OSM = lade("osm")
DSM = lade("dsm")
META = OSM["meta"]
B, T = META["breite"], META["tiefe"]
KATALOG = lade("katalog")
FARBEN = bestand.lesen(Path(skyline.__file__).with_name("ldrawfarben.json"))
FORMEN = {
    k: [
        (eid, *map(int, name.split(" ")[1::2]))
        for eid, (name, f, _, _) in KATALOG.items()
        if f == farbe
    ]
    for k, farbe in PALETTE.items()
}
ZELLEN = [(x, y) for y in range(T) for x in range(B)]
BASIS = 2
STUFE = 32


def oberflaeche(x, y):
    """Farbklassen als Gestaltungshilfe. OSM-Lücken erhalten einen neutralen Sandton."""
    if OSM["salz"][y][x] >= 15:
        return "S"
    if OSM["ort"][y][x] >= 35:
        return "W"
    wald = OSM["wald"][y][x]
    if wald >= 75:
        return "D"
    if wald >= 35:
        return "G"
    if OSM["feld"][y][x] >= 25:
        return "T"
    if DSM["mittel_dm"][y][x] > 1700:
        return "F"
    return "T"


def relief():
    """Eine Lage Land plus ein Höhenschritt pro volle 32 m über Meer."""
    peaks = {}
    for x, y in ZELLEN:
        insel = OSM["land"][y][x]
        if insel in (1, 3):
            peaks[insel] = max(peaks.get(insel, (-1,)), (DSM["maximum_dm"][y][x], x, y))
    spitzen = {(x, y): h for h, x, y in peaks.values()}
    boden = {}
    for x, y in ZELLEN:
        if OSM["land"][y][x]:
            dm = spitzen.get((x, y), DSM["mittel_dm"][y][x])
            boden[x, y] = 1 + max(0, dm) // (10 * STUFE)
    return boden


def gestalte():
    boden = relief()
    lagen = [
        ("Grundplatte", dict.fromkeys(ZELLEN, "A")),
        ("Mittelmeer", dict.fromkeys(ZELLEN, "M")),
    ]
    for z in range(1, max(boden.values()) + 1):
        feld = {p: (oberflaeche(*p) if h == z else "T") for p, h in boden.items() if h >= z}
        lagen.append((f"Relief · ab {(z - 1) * STUFE} m", feld))

    pos = lade("positionen")
    orte = lade("orte")
    sockel = set()
    for ort in orte:
        k = ort["id"]
        u, v = pos[k]
        dx, dy, stapel = BAUTEN[k]
        ox, oy = int(u) + dx, int(v) + dy
        formen = []
        for n, raster in stapel:
            zellen = {
                (ox + i, oy + j): c
                for j, row in enumerate(raster.split())
                for i, c in enumerate(row)
                if c != "."
            }
            if not zellen or (formen and not zellen.keys() <= formen[-1].keys()):
                raise ValueError(f"Auskragung an {k} in Schicht {len(formen) + 1}")
            formen.extend([zellen] * n)
        punkte = set(formen[0])
        if (int(u), int(v)) not in punkte or not punkte <= boden.keys() or punkte & sockel:
            raise ValueError(
                f"Fundament {k} prüfen, Konflikt bei {(punkte - boden.keys()) | (punkte & sockel)}"
            )
        sockel.update(punkte)
        hoch = max(boden[p] for p in punkte)

        def ergaenze(z, feld, k=k):
            while len(lagen) < BASIS + z:
                lagen.append(("Bauwerke · Lage " + str(len(lagen) + 1), {}))
            ziel = lagen[BASIS + z - 1][1]
            if feld.keys() & ziel.keys():
                raise ValueError(f"Kollision bei {k}")
            ziel.update(feld)

        for z in range(min(boden[p] for p in punkte) + 1, hoch + 1):
            ergaenze(z, {p: "T" for p in punkte if boden[p] < z})
        for i, f in enumerate(formen, 1):
            ergaenze(hoch + i, f)
        ort.update(
            x=int(u) + 0.5,
            y=int(v) + 0.5,
            z=BASIS + hoch + len(formen),
            sockel=BASIS + hoch,
            grundflaeche=len(punkte),
        )
    return lagen, orte


def fusion(teile):
    """Vollständige Rechtecke zusammenfassen, solange sich die Stückzahl reduziert."""
    while True:
        plan = {
            "parts": KATALOG,
            "pages": [{"s": 1, "name": "Lage", "items": [[*t, 1] for t in teile]}],
        }
        r = verbund.analysiere(plan)
        if not r["auswahl"]:
            return teile
        entfernen, neu = set(), []
        for i in r["auswahl"]:
            k = r["kandidaten"][i]
            entfernen.update(a["position"] - 1 for a in k["teile"])
            neu.append((k["ersatz"], k["x"], k["y"], k["breite"], k["tiefe"]))
        teile = [t for j, t in enumerate(teile) if j not in entfernen] + neu


def baue(lagen, optimieren=True):
    darunter, seiten, teile = [], [], {}
    boden = relief()
    for z, (name, feld) in enumerate(lagen, 1):
        raster = ["".join(feld.get((x, y), ".") for x in range(B)) for y in range(T)]
        platten = fusion(belegen(raster, FORMEN, darunter))
        if optimieren and z > BASIS:
            gedeckt = lagen[z][1] if z < len(lagen) else {}
            fix = {
                p: c
                for p, c in feld.items()
                if p not in gedeckt or c != "T" or z >= BASIS + boden[p]
            }
            platten = fusion(streifen(platten, fix, darunter, FORMEN))
        darunter = sorted(platten, key=lambda a: (a[2] // 12, a[1] // 16, a[2], a[1]))
        for offset in range(0, len(darunter), 16):
            charge = darunter[offset : offset + 16]
            for eid, *_ in charge:
                teile[eid] = KATALOG[eid]
            seiten.append({"s": len(seiten) + 1, "name": name, "items": [[*p, z] for p in charge]})
    return {"pages": seiten, "parts": teile}


def vorschau(plan, orte):
    dateien = export(plan)
    return {
        "name": "Ibiza",
        "breite": B,
        "tiefe": T,
        "meter": META["meter"],
        "ldr": dateien["ibiza.ldr"],
        "csv": dateien["pick-a-brick.csv"],
        "schritte": [s["s"] for s in plan["pages"] for _ in s["items"]],
        "teile": [
            [x, y, z - 1, b, t, 1, KATALOG[eid][2], eid]
            for s in plan["pages"]
            for eid, x, y, b, t, z in s["items"]
        ],
        "orte": orte,
        "quelle": CREDIT,
        "kueste": lade("kueste"),
        "note": "Eine Noppe entspricht 400 m. Die Höhen sind fünffach überhöht. "
        "Die Bauwerke sind vergrößerte Symbole am jeweiligen Standort. "
        "Im Süden markieren blaugraue Platten die Salzbecken. "
        "Die dunklen und hellen Grüntöne zeigen unterschiedliche Waldanteile.",
    }


def kompakt(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n"


def export(plan):
    """Der kompakte Plan braucht keine wiederholten Listen der Standardnoppen."""
    gesamt = bestand.summen(bestand.bedarf(plan))
    kopf = (
        "0 Ibiza - Open Brick Atlas\n0 Name: ibiza.ldr\n0 !LDRAW_ORG Unofficial_Model\n"
        "0 // 400 m/stud, vertical exaggeration 5x, overscale landmarks\n0 // " + CREDIT + "\n"
    )
    ldr = kopf + entwurf.ldraw(plan, FARBEN).split("\n", 1)[1]
    return {"plan.json": kompakt(plan), "ibiza.ldr": ldr, **bestand.bestellungen(gesamt)}


def ausgabe():
    parser = argparse.ArgumentParser(description="Ibiza aus dem geografischen Raster bauen")
    parser.add_argument("ziel", type=Path, help="neuer Zielordner")
    args = parser.parse_args()
    lagen, orte = gestalte()
    plan = baue(lagen)
    daten = kompakt(vorschau(plan, orte))
    html = (HIER / "ansicht.html").read_text(encoding="utf-8")
    if html.count("__MODELL__") != 1:
        raise ValueError("Vorlage prüfen")
    payload = daten.replace("<", r"\u003c")
    dateien = {
        **export(plan),
        "Ibiza-Skyline.html": html.replace("__MODELL__", payload),
        "ansicht.json": daten,
    }
    args.ziel.mkdir(exist_ok=False, parents=True)
    for name, inhalt in dateien.items():
        (args.ziel / name).write_bytes(inhalt.encode("utf-8"))
    print(
        f"{len(lagen)} Lagen · {len(plan['pages'])} Schritte · "
        f"{sum(len(s['items']) for s in plan['pages'])} Teile"
    )


if __name__ == "__main__":
    ausgabe()
