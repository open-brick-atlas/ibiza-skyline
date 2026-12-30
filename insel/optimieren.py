"""Optionale Suche nach günstigeren, verzahnten Reliefplatten (HiGHS)."""

import argparse
from collections import defaultdict
from pathlib import Path

import numpy as np
from bauen import (
    BASIS,
    FORMEN,
    MEER,
    baue,
    fusion,
    gestalte,
    kompakt,
    lade,
    relief,
)
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import csc_matrix


def zellen(x, y, b, t):
    return [(u, v) for u in range(x, x + b) for v in range(y, y + t)]


def platten(plan, z):
    return [
        tuple(t[:5])
        for s in plan["pages"]
        if s["name"].startswith("Relief ·")
        for t in s["items"]
        if t[5] == z
    ]


def eigentuemer(teile):
    return {p: i for i, (_, x, y, b, t) in enumerate(teile) for p in zellen(x, y, b, t)}


def belegung(z, start, unten, oben, boden, lage, preis, limit):
    # Genau eine katalogisierte Platte je Zelle. Eine Farbe ist nur im
    # überdeckten Teil des Reliefs frei. Das Wasser bleibt dunkelblau.
    maske = set(eigentuemer(start))
    sichtbar = {p: lage[p] for p in maske if p not in boden or BASIS + boden[p] <= z}
    forderung = defaultdict(list)
    katalog = defaultdict(dict)
    for k, liste in FORMEN.items():
        for e, w, h in liste:
            for b, t in [(w, h), (h, w)]:
                katalog[b, t][k] = e

    angebote = []
    kosten = []

    # Eine eingesparte Platte zählt wie 12 ct, eine vermiedene 1×1 wie
    # weitere 20 ct. Fugen belohnen, die innerhalb eines Teils enden.
    naht = defaultdict(int)
    for nachbar, gewicht in [(unten, 10 if z == MEER else 5), (oben, 4)]:
        for (x, y), id in nachbar.items():
            for dx, dy in [(1, 0), (0, 1)]:
                p = x + dx, y + dy
                if p in nachbar and nachbar[p] != id:
                    naht[x, y, dx, dy] += gewicht
    for (w, h), ids in sorted(katalog.items()):
        guenstig = min(ids.values(), key=lambda e: (preis[e], e))
        for x, y in sorted(maske):
            if (x + w - 1, y + h - 1) not in maske:
                continue
            punkte = zellen(x, y, w, h)
            if not all(p in maske for p in punkte):
                continue
            farben = {sichtbar[p] for p in punkte if p in sichtbar}
            if len(farben) > 1:
                continue
            e = ids.get(next(iter(farben))) if farben else guenstig
            if not e:
                continue
            teil = (e, x, y, w, h)
            wert = preis[e] + 12 + 20 * (w * h == 1)
            for i, j in punkte:
                if i < x + w - 1:
                    wert -= naht.get((i, j, 1, 0), 0)
                if j < y + h - 1:
                    wert -= naht.get((i, j, 0, 1), 0)
            var = len(angebote)
            for p in punkte:
                forderung[p].append(var)
            angebote.append(teil)
            kosten.append(wert)
    if maske != forderung.keys():
        raise ValueError(f"Unbelegbare Zellen in Lage {z}")
    i, j = zip(*((n, t) for n, ids in enumerate(forderung.values()) for t in ids))
    matrix = csc_matrix((np.ones(len(i)), (i, j)), shape=(len(maske), len(angebote)))
    r = milp(
        kosten,
        integrality=1,
        bounds=Bounds(0, 1),
        constraints=LinearConstraint(matrix, 1, 1),
        options={"node_limit": int(limit), "mip_rel_gap": 0.001},
    )
    print(z, len(angebote), r.message, flush=True)
    if r.x is None:
        raise ValueError("Keine zulässige Lösung innerhalb des Suchbudgets")
    return sorted(fusion([t for t, v in zip(angebote, r.x) if v > 0.5]), key=lambda t: (t[2], t[1]))


def suche(ziel, limit):
    lagen, _ = gestalte()
    boden = relief()
    plan = baue(lagen, cache=False)
    neu = {z: platten(plan, z) for z in range(MEER, BASIS + max(boden.values()) + 1)}
    preis = {
        e: min(a["cent"] for a in angebote) for e, angebote in lade("kosten")["angebote"].items()
    }

    def bericht(l):
        return len(l), sum(preis[e] for e, *_ in l), sum(w * h == 1 for e, x, y, w, h in l)

    # Ein Durchgang je Lage, dann die beiden flächenreichsten mit den
    # neuen Nachbarlagen erneut lösen. Kein globales 3D-Optimum.
    for z in list(neu) + list(neu)[:2]:
        unten = eigentuemer(neu[z - 1] if z > MEER else lade("sockel")[1])
        oben = eigentuemer(neu.get(z + 1, []))
        teile = belegung(z, neu[z], unten, oben, boden, lagen[z - 1][1], preis, limit)
        print("Teile, Cent, Einzelplatten", bericht(neu[z]), "→", bericht(teile), flush=True)
        neu[z] = teile
    with ziel.open("x", encoding="utf-8") as f:
        f.write(kompakt(neu))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("ziel", type=Path)
    p.add_argument("--limit", type=int, default=30)
    args = p.parse_args()
    if args.limit < 1 or args.ziel.exists():
        p.error("Positive Knotenzahl und einen neuen Zielpfad wählen")
    suche(args.ziel, args.limit)
