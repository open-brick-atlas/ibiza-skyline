"""Erzeugt den Inselentwurf ohne Netzzugriff aus den versionierten Noppenrastern."""

import argparse
import json
import sys
from pathlib import Path

from bauwerke import BAUTEN
from belegung import belegen
from kueste import FLIESEN, NAME, RADIUS, schild, sockelflaeche
from steg import streifen

HIER = Path(__file__).resolve().parent
DATEN = HIER / "daten"
if (HIER.parents[1] / "skyline-toolset" / "skyline").is_dir():
    sys.path.append(str(HIER.parents[1] / "skyline-toolset"))
import skyline
from skyline import bestand, entwurf, stabilitaet, verbund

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
KATALOG = lade("katalog") | FLIESEN
FARBEN = bestand.lesen(Path(skyline.__file__).with_name("ldrawfarben.json"))
FORMEN = {
    k: [
        (eid, *map(int, name.split(" ")[1::2]))
        for eid, (name, f, _, _) in KATALOG.items()
        if f == farbe and eid not in FLIESEN
    ]
    for k, farbe in PALETTE.items()
}
MOSAIK = {
    k: [
        (eid, 1, int(name.split()[3]))
        for eid, (name, f, _, _) in FLIESEN.items()
        if f == PALETTE[k]
    ]
    for k in ("W", "M")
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


def unterbau(boden):
    from sockel import grundlagen

    feld = sockelflaeche(boden)
    if not feld <= set(ZELLEN):
        raise ValueError("Die Küste braucht einen größeren Ausschnitt")
    platten = grundlagen(feld, FORMEN)
    if len(platten) != BASIS:
        raise ValueError("Falsche Lagenzahl am Sockel")
    return platten


def architektur(boden):
    """Ermittle die Fundamente und voneinander getrennten Bauabschnitte."""
    pos = lade("positionen")
    orte = lade("orte")
    sockel = set()
    for ort in orte:
        k = ort["id"]
        u, v = pos[k]
        dx, dy, stapel = BAUTEN[k]
        # Schmale Landzungen verschwinden unter der 50-%-Grenze.
        # Die nächstgelegene Landmitte muss innerhalb einer halben Diagonale liegen.
        x, y = min(boden, key=lambda p: (p[0] + 0.5 - u) ** 2 + (p[1] + 0.5 - v) ** 2)
        if (x + 0.5 - u) ** 2 + (y + 0.5 - v) ** 2 > 0.5:
            raise ValueError(f"Zu großer Versatz bei {k}")
        ox, oy = x + dx, y + dy
        formen = []
        for n, raster in stapel:
            zellen = {
                (ox + i, oy + j): c
                for j, row in enumerate(raster.split())
                for i, c in enumerate(row)
                if c != "."
            }
            if n < 1 or not zellen or (formen and not zellen.keys() <= formen[-1].keys()):
                raise ValueError(f"Auskragung an {k} in Schicht {len(formen) + 1}")
            formen.extend([zellen] * n)
        punkte = set(formen[0])
        if (x, y) not in punkte or not punkte <= boden.keys() or punkte & sockel:
            raise ValueError(
                f"Fundament {k} prüfen, Konflikt bei {(punkte - boden.keys()) | (punkte & sockel)}"
            )
        sockel.update(punkte)
        hoch = max(boden[p] for p in punkte)

        ort.update(
            x=x + 0.5,
            y=y + 0.5,
            z=BASIS + hoch + len(formen),
            sockel=BASIS + hoch,
            grundflaeche=len(punkte),
        )
        yield ort, formen


def gestalte():
    boden = relief()
    farbcode = {name: k for k, name in PALETTE.items()}
    lagen = []
    for z, teile in enumerate(unterbau(boden), 1):
        punkte = {
            (i, j): farbcode[KATALOG[eid][1]]
            for eid, x, y, b, t in teile
            for i in range(x, x + b)
            for j in range(y, y + t)
        }
        lagen.append(("Mittelmeer" if z == BASIS else "Küstensockel", punkte))
    for z in range(1, max(boden.values()) + 1):
        feld = {p: (oberflaeche(*p) if h == z else "T") for p, h in boden.items() if h >= z}
        lagen.append((f"Relief · ab {(z - 1) * STUFE} m", feld))

    lagen[BASIS][1].update(schild())
    orte = []
    for ort, formen in architektur(boden):
        orte.append(ort)
        punkte = set(formen[0])
        hoch = ort["sockel"] - BASIS

        def ergaenze(z, feld, k=ort["id"]):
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


def raster(feld):
    return ["".join(feld.get((x, y), ".") for x in range(B)) for y in range(T)]


def baue(lagen, optimieren=True, *, referenz=False):
    darunter, seiten, teile = [], [], {}
    boden = relief()
    start = unterbau(boden)
    sockel = start if referenz else lade("sockel")
    if len(sockel) != BASIS:
        raise ValueError("Falsche Lagenzahl des Verlegeplans")
    tafel = schild()

    def schritte(gruppe, name, z):
        for offset in range(0, len(gruppe), 16):
            charge = gruppe[offset : offset + 16]
            for eid, *_ in charge:
                teile[eid] = KATALOG[eid]
            seiten.append({"s": len(seiten) + 1, "name": name, "items": [[*p, z] for p in charge]})

    # Das Relief einschließlich des Höhenausgleichs bleibt ein eigener Bauabschnitt.
    landschaft = [(name, feld.copy()) for name, feld in lagen]
    bauten = list(architektur(boden))
    for ort, formen in bauten:
        for i, form in enumerate(formen, ort["sockel"]):
            for p, farbe in form.items():
                if landschaft[i][1].pop(p) != farbe:
                    raise ValueError(f"Falsche Farbe bei {ort['name']}")
    unterlagen = {}
    for z, (name, feld) in enumerate(landschaft, 1):
        if not feld:
            continue
        if z == BASIS + 1:
            # Glatte Fliesen bilden eine eigene Gruppe auf Höhe der ersten Landplatte.
            mosaik = belegen(raster(tafel), MOSAIK, darunter)
            schritte(mosaik, NAME, z)
            feld = {p: c for p, c in feld.items() if p not in tafel}
        if z <= BASIS:
            platten = sockel[z - 1]
            belegung = [
                (i, j)
                for e, x, y, b, t in platten
                for i in range(x, x + b)
                for j in range(y, y + t)
            ]
            if (
                len(belegung) != len(feld)
                or set(belegung) != feld.keys()
                or any((e, min(b, t), max(b, t)) not in FORMEN["M"] for e, x, y, b, t in platten)
            ):
                raise ValueError(f"Sockel für Lage {z} neu prüfen")
        else:
            platten = fusion(belegen(raster(feld), FORMEN, darunter))
        if optimieren and z > BASIS:
            gedeckt = lagen[z][1] if z < len(lagen) else {}
            fix = {
                p: c
                for p, c in feld.items()
                if p not in gedeckt or c != "T" or z >= BASIS + boden[p]
            }
            platten = fusion(streifen(platten, fix, darunter, FORMEN))
        darunter = sorted(platten, key=lambda a: (a[2] // 12, a[1] // 16, a[2], a[1]))
        schritte(darunter, name, z)
        unterlagen[z] = darunter
        if z == BASIS:
            # Feste Referenz für die Gestaltung ab Lage 3. So bleiben alle
            # oberen Platten und Fliesen beim Austausch des Sockels erhalten.
            darunter = sorted(start[z - 1], key=lambda a: (a[2] // 12, a[1] // 16, a[2], a[1]))
    # Keine Höhenlage zweier Bauwerke in einem Bauschritt vermischen.
    # Auch am Übergang vom Relief die tatsächlichen Fugen berücksichtigen.
    for ort, formen in bauten:
        darunter = unterlagen[ort["sockel"]]
        for z, form in enumerate(formen, ort["sockel"] + 1):
            darunter = fusion(belegen(raster(form), FORMEN, darunter))
            schritte(darunter, ort["name"], z)
    return {"pages": seiten, "parts": teile}


def vorschau(plan, orte):
    dateien = export(plan)
    basis = stabilitaet.analysiere(plan)
    fugen = basis["fugen"][0]
    orte = [o.copy() for o in orte]
    for ort in orte:
        sequenz = [s["s"] for s in plan["pages"] if s["name"] == ort["name"]]
        ort.update(start=sequenz[0], ende=sequenz[-1])
    return {
        "sockel": {
            "unten": fugen["unten"],
            "oben": fugen["oben"],
            "teile": basis["teile"],
            "punkte": basis["engstellen"],
        },
        "name": "Eivissa",
        "mass": [max(v) - min(v) + 1 for v in zip(*sockelflaeche(relief()))],
        "basis": BASIS,
        "fliesen": list(FLIESEN),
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
        "note": f"Das Wasserband ist {RADIUS} Noppen breit. Für den Schriftzug EIVISSA ist es im Südwesten erweitert. "
        "Die Höhen sind fünffach überhöht. "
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
        "0 Eivissa (Ibiza) - Open Brick Atlas\n0 Name: ibiza.ldr\n0 !LDRAW_ORG Unofficial_Model\n"
        "0 // 400 m/stud, vertical exaggeration 5x, overscale landmarks\n0 // " + CREDIT + "\n"
    )
    # Das Toolset kennt für die Koordinaten nur rechteckige Platten und Steine.
    # Die sieben flachen Fliesen haben dieselben Außenmaße und denselben Ursprung.
    # Nur die Maßbezeichnung anpassen. LDraw-Dateiname und Farbe bleiben erhalten.
    masse = dict(plan["parts"])
    for eid in FLIESEN.keys() & masse.keys():
        name, *rest = masse[eid]
        masse[eid] = [
            name.replace("Tile ", "Plate ").removesuffix(" with Groove"),
            *rest,
        ]
    ldr = kopf + entwurf.ldraw({**plan, "parts": masse}, FARBEN).split("\n", 1)[1]
    return {
        "plan.json": kompakt(plan),
        "ibiza.ldr": ldr,
        **bestand.bestellungen(gesamt),
    }


def ausgabe():
    parser = argparse.ArgumentParser(description="Ibiza aus dem geografischen Raster bauen")
    parser.add_argument("ziel", type=Path, help="neuer Zielordner")
    parser.add_argument(
        "--referenz",
        action="store_true",
        help="ursprünglichen Sockel für den Vergleich erzeugen",
    )
    args = parser.parse_args()
    lagen, orte = gestalte()
    plan = baue(lagen, referenz=args.referenz)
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
