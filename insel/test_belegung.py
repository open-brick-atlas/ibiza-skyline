"""Tests ohne externe Daten für die Belegung einer Insellage."""

from functools import cache
import unittest

if __package__:
    from .belegung import belegen
else:
    from belegung import belegen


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

    def test_grundplatte_mit_durchgehendem_verbund(self):
        r = ["X" * 112] * 88
        unten = belegen(r, {"X": [("Basis", 8, 16)]})
        palette = {
            "X": [
                (f"{b}x{t}", b, t)
                for b, laengen in [
                    (1, [1, 2, 3, 4, 6, 8, 10]),
                    (2, [2, 3, 4, 6, 8, 12]),
                    (4, [4, 8, 12]),
                    (6, [6, 8, 10]),
                ]
                for t in laengen
            ]
        }
        oben = belegen(r, palette, unten)
        self.pruefe(r, palette, oben)
        self.assertEqual(len(unten), 77)
        # Kanten nur bei direkter Überdeckung durch Noppen der jeweils anderen Lage.
        raster = {z: i for i, (_, *masse) in enumerate(unten) for z in flaeche(*masse)}
        graph = [set() for _ in unten + oben]
        for j, (_, *masse) in enumerate(oben, len(unten)):
            for z in flaeche(*masse):
                graph[raster[z]].add(j)
                graph[j].add(raster[z])
        offen, besucht = {0}, set()
        while offen:
            k = offen.pop()
            besucht.add(k)
            offen.update(graph[k] - besucht)
        self.assertEqual(len(besucht), len(graph))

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
