"""Prüfung der drei realen Baupläne unabhängig von der Umschaltung im Browser."""

import unittest
from collections import Counter

import bauen as b
from bauhilfe import seiten
from test_insel import geometrie, platten


class Varianten(unittest.TestCase):
    def test_massstaebe_und_bestellungen(self):
        erwartet = {
            "1x": (160, 3, 2, 3113, 557, 394),
            "2-5x": (64, 7, 6, 3846, 603, 440),
            "5x": (32, 15, 12, 4671, 660, 496),
        }
        self.assertEqual(list(b.STUFEN), list(erwartet))
        referenz = b.bestand.lesen(b.HIER / "modell/plan.json")

        def sockel(plan):
            return [s for s in plan["pages"] if s["items"][0][-1] <= b.BASIS]

        for slug, (stufe, berg, fels, anzahl, schritte, umfang) in erwartet.items():
            with self.subTest(slug=slug):
                self.assertEqual(b.STUFEN[slug], stufe)
                lagen, orte = b.gestalte(stufe)
                plan = b.baue(lagen, stufe=stufe)
                self.assertEqual(plan["massstab"], {
                    "meter_pro_noppe": 400, "meter_pro_platte": stufe, "meer": 3,
                })
                self.assertEqual(sockel(plan), sockel(referenz))
                self.assertEqual(len(orte), 19)
                raster, nummern, bedarf = platten(plan)
                self.assertEqual(bedarf.total(), anzahl)
                self.assertEqual(len(plan["pages"]), schritte)
                gruppen = seiten(plan)
                self.assertEqual(len(gruppen), umfang)
                self.assertEqual([s for g in gruppen for s in g], list(range(1, schritte+1)))
                # Land über dem Meer und bündige, nicht blaue Landplatten.
                land = {
                    p for p, k in raster[b.MEER].items()
                    if nummern[k] not in b.FLIESEN and
                    (p in raster[b.MEER + 1] or b.KATALOG[nummern[k]][1] != "Dark Blue")
                }
                self.assertEqual(land, set(b.hoehen_dm()))
                for pos, soll in [((24, 60), berg), ((8, 72), fels)]:
                    self.assertEqual(max(z for z, lage in raster.items() if pos in lage) - 3, soll)
                # Für jede Zelle die tatsächlich gebaute Oberfläche des Reliefs
                # einschließlich des Höhenausgleichs unter den Gebäuden prüfen.
                hoehen = {p: b.MEER + (dm + 5*stufe) // (10*stufe) for p, dm in b.hoehen_dm().items()}
                for ort, formen in b.architektur(b.relief(stufe)):
                    for p in formen[0]:
                        hoehen[p] = ort["sockel"]
                gebaut = {}
                for s in plan["pages"]:
                    if s["name"].startswith("Relief · "):
                        for _, x, y, w, t, z in s["items"]:
                            self.assertEqual(s["name"], f"Relief · {(z-3)*stufe} m")
                            for i in range(x, x+w):
                                for j in range(y, y+t):
                                    if (i, j) in land:
                                        gebaut[i, j] = z
                self.assertEqual(gebaut, hoehen)
                dateien = b.export(plan)
                geometrie(plan, dateien["ibiza.ldr"])
                self.assertIn(f"{stufe} m/plate", dateien["ibiza.ldr"])
                self.assertEqual(b.bestand.importiere(dateien["pick-a-brick.csv"]), Counter(bedarf))
