"""Tests ohne externe Daten für die Belegung einer Insellage."""

import unittest
from functools import cache

if __package__:
    from .belegung import belegen
    from .sockel import grundlagen
else:
    from belegung import belegen
    from sockel import grundlagen


def flaeche(x, y, b, t):
    return {(i, j) for i in range(x, x + b) for j in range(y, y + t)}


class BelegungTest(unittest.TestCase):
    def pruefe(self, raster, legende, teile):
        soll = {
            (x, y): material
            for y, zeile in enumerate(raster)
            for x, material in enumerate(zeile)
            if material != "."
        }
        for eid, x, y, b, t in teile:
            farbe = soll[x, y]
            self.assertTrue((eid, b, t) in legende[farbe] or (eid, t, b) in legende[farbe])
            for punkt in flaeche(x, y, b, t):
                self.assertEqual(soll.pop(punkt), farbe)
        self.assertFalse(soll)

    def test_luecken_farben_und_beide_ausrichtungen(self):
        r = ["AAB.A", "A.B.A", "...BA"]
        formen = {"A": [("1", 1, 1), ("2", 1, 2), ("3", 3, 1)], "B": [("4", 1, 1), ("5", 1, 2)]}
        teile = belegen(r, formen)
        self.pruefe(r, formen, teile)
        self.assertIn(("3", 4, 0, 1, 3), teile)
        self.assertEqual(teile, belegen(r, {k: v[::-1] for k, v in reversed(formen.items())}))
        self.assertEqual(belegen(["..."], {}), [])

    def test_ohne_einzelform_zurueckgehen(self):
        # Alle acht Richtungen wählen zunächst 1 × 3. Nur 1 × 2 passt zweimal.
        self.assertEqual(
            belegen(["XXXX"], {"X": [("3", 1, 3), ("2", 1, 2)]}),
            [("2", 0, 0, 2, 1), ("2", 2, 0, 2, 1)],
        )

    def test_gegen_vollstaendige_suche_aller_drei_mal_drei_masken(self):
        teile = {"X": [("2", 1, 2), ("3", 1, 3)]}
        lagen = [
            flaeche(x, y, b, t)
            for b, t in ((1, 2), (2, 1), (1, 3), (3, 1))
            for x in range(4 - b)
            for y in range(4 - t)
        ]

        @cache
        def loesbar(rest):
            return not rest or any(loesbar(rest - lage) for lage in lagen if lage <= rest)

        for maske in range(512):
            rest = frozenset((i % 3, i // 3) for i in range(9) if maske & (1 << i))
            r = ["".join("X" if (x, y) in rest else "." for x in range(3)) for y in range(3)]
            if loesbar(rest):
                self.pruefe(r, teile, belegen(r, teile))
            else:
                with self.assertRaisesRegex(ValueError, "Material 'X'"):
                    belegen(r, teile)

    def test_gleiche_elementnummern_bilden_trotzdem_eine_fuge(self):
        unten = [("a", 0, 0, 2, 1), ("a", 0, 1, 2, 1)]
        self.assertEqual(
            belegen(["XX", "XX"], {"X": [("a", 1, 2)]}, unten),
            [("a", 0, 0, 1, 2), ("a", 1, 0, 1, 2)],
        )

    def pruefe_sockel(self, raster, masse, anzahl):
        formen = {"M": [(f"{b}x{t}", b, t) for b, t in masse]}
        feld = {(x, y) for y, z in enumerate(raster) for x, c in enumerate(z) if c == "M"}
        lagen = grundlagen(feld, formen)
        self.assertEqual(len(lagen), anzahl)
        self.assertEqual(lagen, grundlagen(feld, {"M": formen["M"][::-1]}))
        # Ein Kontakt im Graphen erfordert dieselbe Noppe in zwei Nachbarlagen.
        unten, graph = {}, []
        for lage in lagen:
            self.pruefe(raster, formen, lage)
            oben = {}
            for _, *ort in lage:
                j = len(graph)
                graph.append(set())
                for punkt in flaeche(*ort):
                    oben[punkt] = j
                    if punkt in unten:
                        graph[unten[punkt]].add(j)
                        graph[j].add(unten[punkt])
            unten = oben

            # Kein Katalogrechteck darf zwei oder mehr ganze Teile ersetzen.
            for x, y in feld:
                for w, h in masse:
                    for b, t in {(w, h), (h, w)}:
                        ziel = flaeche(x, y, b, t)
                        teile = [flaeche(*ort) for _, *ort in lage if flaeche(*ort) <= ziel]
                        self.assertFalse(len(teile) > 1 and set().union(*teile) == ziel)
        offen, besucht = {0}, set()
        while offen:
            k = offen.pop()
            besucht.add(k)
            offen.update(graph[k] - besucht)
        self.assertEqual(len(besucht), len(graph))

    def test_kuestensockel_mit_buchten_und_aussparung(self):
        self.pruefe_sockel(
            [".MMM.", "MMMMM", "MM.MM", "MMMMM", ".MMM."],
            [(1, 1), (1, 2), (2, 2), (1, 3), (2, 4), (1, 4)],
            2,
        )

    def test_dritte_lage_an_dreiarmiger_engstelle(self):
        # Bei einer maximalen Länge von zwei Noppen kann jede Lage nur einen
        # der drei Arme mit der Mitte verbinden.
        self.pruefe_sockel(["MMM", ".M."], [(1, 1), (1, 2)], 3)

    def test_getrennte_sockelflaechen_werden_abgewiesen(self):
        with self.assertRaisesRegex(ValueError, "zusammenhängender Sockel"):
            grundlagen({(0, 0), (2, 0)}, {"M": [("a", 1, 1), ("b", 1, 2)]})

    def test_eingabefehler(self):
        for r, legende in [
            ([], {}),
            ([".", ".."], {}),
            (["X"], {}),
            (["X"], {"X": []}),
            (["X"], {"X": [("a", 0, 1)]}),
        ]:
            with self.assertRaises(ValueError):
                belegen(r, legende)
        with self.assertRaisesRegex(ValueError, "Überlappende"):
            belegen(["."], {}, [("a", 0, 0, 1, 1)] * 2)
