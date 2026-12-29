"""Verzahnte Grundplatten für einen unregelmäßigen Küstenumriss."""

from collections import Counter


def _punkte(x, y, b, t):
    for j in range(y, y + t):
        for i in range(x, x + b):
            yield i, j


def _index(teile):
    return {p: nr for nr, (_, *masse) in enumerate(teile) for p in _punkte(*masse)}


def _legen(feld, katalog, richtung, paare):
    """Große Rechtecke zuerst. Eine erzwungene Brücke darf nie geteilt werden.

    Ein später zusammenlegbares Rechteck wäre beim Durchlauf seiner Größe
    bereits frei gewesen und hätte alle darin liegenden Paare ganz enthalten.
    """
    sx, sy, quer = richtung
    formen = {
        (b * t, b if quer else t, b, t, e) for e, w, h in katalog for b, t in ((w, h), (h, w))
    }
    frei, teile = set(feld), []

    def reihenfolge(p):
        x, y = p[0] * sx, p[1] * sy
        return (y, x) if quer else (x, y)

    ecken = sorted(feld, key=reihenfolge)
    for _, _, b, t, e in sorted(formen, reverse=True):
        for x, y in ecken:
            if (x, y) not in frei or (x + b - 1, y + t - 1) not in frei:
                continue
            zellen = set(_punkte(x, y, b, t))
            if zellen <= frei and all(p not in paare or paare[p] in zellen for p in zellen):
                teile.append((e, x, y, b, t))
                frei.difference_update(zellen)
        ecken = [p for p in ecken if p in frei]
    if frei:
        raise ValueError(f"Sockel bei {min(frei)} nicht belegbar. Katalog prüfen.")
    return teile


def _gruppen(unten, teile):
    """Nummeriert die über gemeinsame Noppen verbundenen Gruppen nach Fläche."""
    eltern = {i: i for i in set(unten.values())}

    def wurzel(i):
        while eltern[i] != i:
            eltern[i] = eltern[eltern[i]]
            i = eltern[i]
        return i

    for _, x, y, b, t in teile:
        anker = wurzel(unten[x, y])
        for p in _punkte(x, y, b, t):
            eltern[wurzel(unten[p])] = anker
    gruppe = {p: wurzel(i) for p, i in unten.items()}
    groesse = Counter(gruppe.values())
    reihe = sorted(groesse, key=lambda g: (-groesse[g], g))
    rang = {g: i for i, g in enumerate(reihe)}
    return {p: rang[g] for p, g in gruppe.items()}


def _verbinden(unten, katalog, richtung):
    """Bei abgetrennten Randstücken die obere Lage mit Brücken neu belegen."""
    flaechen = Counter(unten.values())
    paare = {}
    while True:
        teile = _legen(unten, katalog, richtung, paare)
        gruppen = _gruppen(unten, teile)
        if max(gruppen.values()) == 0:
            return teile, gruppen

        # Bevorzugt zur größten Gruppe und dort zu einer großen Platte.
        nachbarn = {}
        for (x, y), g in gruppen.items():
            if g == 0 or (x, y) in paare:
                continue
            for q in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                if gruppen.get(q, g) < g and q not in paare:
                    nachbarn.setdefault(g, []).append((gruppen[q], -flaechen[unten[q]], (x, y), q))

        vorher = len(paare)
        for g in sorted(nachbarn):
            for _, _, p, q in sorted(nachbarn[g]):
                if p not in paare and q not in paare:
                    paare[p], paare[q] = q, p
                    break
        if len(paare) == vorher:
            return teile, gruppen


def _fugen(unten, oben):
    return sum(
        1
        for (x, y), i in unten.items()
        for q in ((x + 1, y), (x, y + 1))
        if q in unten and unten[q] != i and oben[q] != oben[x, y]
    )


def grundlagen(feld, formen):
    """Zwei dunkelblaue Lagen über der gleichen Maske, bei Bedarf eine dritte.

    Jedes Element ist (Elementnummer, x, y, Breite, Tiefe). Die geometrische
    Verbindung ist eine notwendige Bedingung für die Stabilität des Modells.
    """
    if not feld:
        raise ValueError("Leere Sockelfläche")
    katalog = formen["M"]
    if not {(1, 1), (1, 2)} <= {tuple(sorted((b, t))) for _, b, t in katalog}:
        raise ValueError("Der Sockel benötigt Platten 1 × 1 und 1 × 2.")
    richtungen = [(sx, sy, quer) for quer in (True, False) for sx in (1, -1) for sy in (1, -1)]
    varianten = [(_legen(feld, katalog, r, {}), r) for r in richtungen]
    treffer, reste = [], []
    for unten, richtung in sorted(varianten, key=lambda v: len(v[0]))[:3]:
        basis = _index(unten)
        for r in richtungen:
            if r[2] == richtung[2]:
                continue
            oben, gruppen = _verbinden(basis, katalog, r)
            # Sechs zusätzliche übereinanderliegende Fugen kosten ein Teil.
            kosten = 6 * (len(unten) + len(oben)) + _fugen(basis, _index(oben))
            if max(gruppen.values()) == 0:
                treffer.append((kosten, [unten, oben]))
            else:
                reste.append((max(gruppen.values()), kosten, [unten, oben], gruppen))
    if not treffer:
        _, kosten, lagen, gruppen = min(reste, key=lambda v: v[:2])
        for richtung in richtungen:
            decke, rest = _verbinden(gruppen, katalog, richtung)
            if max(rest.values()) == 0:
                wert = kosten + 6 * len(decke) + _fugen(_index(lagen[-1]), _index(decke))
                treffer.append((wert, [*lagen, decke]))
    if not treffer:
        raise ValueError("Kein zusammenhängender Sockel gefunden. Umriss und Engstellen prüfen.")
    return min(treffer, key=lambda v: v[0])[1]
