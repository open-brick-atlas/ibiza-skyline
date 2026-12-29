"""Form des Wasserbandes und Fliesenmosaik am südwestlichen Rand."""

import json
from pathlib import Path

RADIUS = 4
NAME = "EIVISSA"
X, Y = 15, 75
GLYPHEN = {
    "E": ("111", "100", "111", "100", "111"),
    "I": ("1", "1", "1", "1", "1"),
    "V": ("10001", "10001", "10001", "01010", "00100"),
    "S": ("111", "100", "111", "001", "111"),
    "A": ("010", "101", "111", "101", "101"),
}
FLIESEN = json.loads((Path(__file__).parent / "daten" / "fliesen.json").read_text(encoding="utf-8"))


def schild():
    """Weiße Schrift auf dunkelblauen Fliesen, je eine bzw. zwei Noppen Rand."""
    zeilen = ["00" + "0".join(GLYPHEN[c][j] for c in NAME) + "00" for j in range(5)]
    leer = "0" * len(zeilen[0])
    return {
        (X + i, Y + j): "W" if c == "1" else "M"
        for j, row in enumerate([leer, *zeilen, leer])
        for i, c in enumerate(row)
    }


def umriss(land):
    """Scheibe im Noppenraster. Die Entfernung bezieht sich auf die Zellmitten."""
    kreis = [
        (i, j)
        for i in range(-RADIUS, RADIUS + 1)
        for j in range(-RADIUS, RADIUS + 1)
        if i * i + j * j <= RADIUS * RADIUS
    ]
    return {(x + i, y + j) for x, y in land for i, j in kreis}


def sockelflaeche(land):
    tafel = schild()
    if not tafel.keys().isdisjoint(land):
        raise ValueError("Die Schrift darf keine Landfläche überdecken")
    maske = umriss(land) | tafel.keys()
    # Nach dem Verbinden der Küsten und der Tafel können umschlossene Löcher
    # bleiben. Nur das von außen über Kanten erreichbare Meer bleibt frei.
    xs, ys = zip(*maske)
    links, rechts = min(xs) - 1, max(xs) + 1
    oben, unten = min(ys) - 1, max(ys) + 1
    rest = {(x, y) for y in range(oben, unten + 1) for x in range(links, rechts + 1)}
    stapel = [(links, oben)]
    while stapel:
        x, y = stapel.pop()
        if (x, y) in rest and (x, y) not in maske:
            rest.remove((x, y))
            stapel.extend(((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)))
    return rest
