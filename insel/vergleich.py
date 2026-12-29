"""Vergleiche die ersten beiden Plattenlagen zweier Eivissa-Baupläne als SVG."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

TINTE, MEER, NAHT, PUNKT = "#163437", "#468b88", "#d24415", "#182955"


def sockel(plan):
    """Pro Zelle ist der Index der physischen Platte maßgeblich."""
    lagen = [{}, {}]
    rechtecke = []
    for seite in plan["pages"]:
        for eid, x, y, b, t, z in seite["items"]:
            if any(type(n) is not int for n in (x, y, b, t, z)):
                raise ValueError(f"Unzulässige Rasterdaten für {eid}")
            if z > 2:
                continue
            name = plan["parts"][eid][0]
            if z not in (1, 2) or min(b, t) < 1 or name != f"Plate {min(b, t)} × {max(b, t)}":
                raise ValueError(f"Unerwartete Platte {eid} in Lage {z}")
            feld = lagen[z - 1]
            for i in range(x, x + b):
                for j in range(y, y + t):
                    if (i, j) in feld:
                        raise ValueError(f"Doppelte Belegung bei {(i, j, z)}")
                    feld[i, j] = len(rechtecke)
            rechtecke.append((x, y, b, t, z))
    unten, oben = lagen
    if not unten or unten.keys() != oben.keys():
        raise ValueError("Der Sockel benötigt zwei deckungsgleiche Lagen")
    # Ein Fugenabschnitt wird durch Anfangspunkt und Richtung im Zellraster definiert.
    versetzt, gleich = [], []
    for x, y in sorted(unten):
        for dx, dy in ((1, 0), (0, 1)):
            q = x + dx, y + dy
            if q in unten and unten[x, y] != unten[q]:
                ziel = versetzt if oben[x, y] == oben[q] else gleich
                ziel.append(f"M{x + dx} {y + dy}" + ("v1" if dx else "h1"))
    kontakte = defaultdict(list)
    for p in unten:
        kontakte[unten[p], oben[p]].append(p)
    kritisch = ausfaelle(kontakte)
    form = "".join(f"M{x} {y}h{b}v{t}h-{b}Z" for x, y, b, t, z in rechtecke if z == 1)
    return unten.keys(), form, versetzt, gleich, kritisch, len(rechtecke)


def ausfaelle(kontakte):
    """Gegenprobe durch Entfernen jeder einzelnen Noppe ohne Parallelkontakt."""
    graph = defaultdict(set)
    for a, b in kontakte:
        graph[a].add(b)
        graph[b].add(a)

    def reichweite(start):
        erreicht, offen = {start}, [start]
        while offen:
            neu = graph[offen.pop()] - erreicht
            erreicht.update(neu)
            offen.extend(neu)
        return len(erreicht)

    if reichweite(next(iter(graph))) != len(graph):
        raise ValueError("Der Sockel ist bereits in mehrere Gruppen geteilt")
    punkte = []
    for (a, b), orte in kontakte.items():
        if len(orte) == 1:
            graph[a].remove(b)
            graph[b].remove(a)
            if reichweite(a) < len(graph):
                punkte.append(orte[0])
            graph[a].add(b)
            graph[b].add(a)
    return sorted(punkte)


def zahl(n):
    return f"{n:,}".replace(",", ".")


def bild(vorher, nachher):
    links, rechts = sockel(vorher), sockel(nachher)
    if links[0] != rechts[0]:
        raise ValueError("Die beiden Sockel haben unterschiedliche Umrisse")
    xs, ys = zip(*links[0])
    w, h = max(xs) - min(xs) + 1, max(ys) - min(ys) + 1
    k = min(730 / w, 600 / h)
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1680" height="1240" viewBox="0 0 1680 1240" role="img" aria-labelledby="titel text">',
        '<title id="titel">Eivissa · Fugen im zweilagigen Sockel</title>',
        f'<rect width="1680" height="1240" fill="#faf7ef"/><g fill="{TINTE}" font-family="Arial, Helvetica, sans-serif">',
    ]

    def text(x, y, s, gr=24, anker="start", fett=400, farbe=TINTE):
        svg.append(
            f'<text x="{x}" y="{y}" text-anchor="{anker}" font-size="{gr}" font-weight="{fett}" fill="{farbe}">{s}</text>'
        )

    text(64, 54, "OPEN BRICK ATLAS    /    EIVISSA", 21, fett=700, farbe="#126b69")
    text(61, 115, "Fugen im zweilagigen Sockel", 54, fett=700)
    text(1445, 69, f"{zahl(len(xs))} Noppen je Lage", 24, "end")
    text(1445, 106, "Draufsicht", 22, "end")
    text(1556, 93, "N", 26, "middle", 700)
    svg.append(
        f'<path d="M1515 112V54m-13 15 13-15 13 15" fill="none" stroke="{TINTE}" stroke-width="4"/>'
    )
    svg.append(
        '<path d="M64 150H1616M840 180V870M64 904H1616M64 1130H1616" stroke="#b8c5ba" stroke-width="2"/>'
    )
    legende = []
    for cx, titel, (_, form, versetzt, gleich, punkte, anzahl) in [
        (448, "Ausgangsplan", links),
        (1232, "Neue Anordnung", rechts),
    ]:
        n = len(versetzt) + len(gleich)
        anteil = f"{100 * len(versetzt) / n:.1f}".replace(".", ",") + " %" if n else "–"
        text(cx, 205, titel, 32, "middle", 700)
        text(cx, 249, f"{anteil} überbrückt  ·  {zahl(anzahl)} Platten", 26, "middle")
        legende.append(
            f"{titel} mit {len(versetzt)} von {n} überbrückten Fugenabschnitten und {len(punkte)} kritischen Noppen."
        )
        ox, oy = cx - k * (min(xs) + w / 2), 575 - k * (min(ys) + h / 2)
        svg.append(f'<g transform="translate({ox:.4f} {oy:.4f}) scale({k:.6f})">')
        svg.append(f'<path fill="#c8e3dd" d="{form}"/>')
        for teile, farbe, dicke in ((versetzt, MEER, 0.15), (gleich, NAHT, 0.48)):
            if teile:
                svg.append(f'<path stroke="{farbe}" stroke-width="{dicke}" d="{"".join(teile)}"/>')
        svg.append(f'<g fill="{PUNKT}" stroke="white" stroke-width=".08">')
        for x, y in punkte:
            svg.append(f'<circle cx="{x + 0.5}" cy="{y + 0.5}" r=".42"/>')
        svg.append("</g></g>")
        spalte = cx - 60 if cx < 840 else cx + 60
        for y, s in (
            (962, f"{zahl(len(versetzt))} von {zahl(n)}"),
            (1026, zahl(len(gleich))),
            (1090, zahl(len(punkte))),
        ):
            text(spalte, y, s, 32, "middle", 700)

    svg.append(f'<path d="M583 954h36" stroke="{MEER}" stroke-width="4"/>')
    svg.append(f'<path d="M583 1018h36" stroke="{NAHT}" stroke-width="8"/>')
    svg.append(f'<circle cx="601" cy="1082" r="10" fill="{PUNKT}"/>')
    text(642, 962, "Überbrückte Fugenabschnitte", 26)
    text(642, 1026, "Deckungsgleiche Fugenabschnitte", 26)
    text(642, 1090, "Kritische Noppen", 26)
    text(
        64,
        1173,
        "Ein Abschnitt ist einen Noppenabstand lang. Bei Ausfall einer kritischen Noppe löst sich mindestens ein Teil.",
        22,
    )
    text(
        64,
        1210,
        "Die Analyse umfasst nur die beiden Sockellagen. Sie erfasst weder Klemmkräfte noch Durchbiegung.",
        22,
    )
    return "\n".join(
        [*svg, "</g>", '<desc id="text">' + " ".join(legende) + "</desc>", "</svg>", ""]
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vorher", type=Path)
    parser.add_argument("nachher", type=Path)
    parser.add_argument("ziel", type=Path)
    args = parser.parse_args()
    if args.ziel.suffix.lower() != ".svg":
        parser.error("Bitte eine SVG-Datei als Ziel angeben")
    plaene = (json.loads(p.read_bytes()) for p in (args.vorher, args.nachher))
    args.ziel.write_bytes(bild(*plaene).encode())
