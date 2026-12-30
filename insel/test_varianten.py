"""Den einzigen Bauplan mit den tatsächlichen Teilen und den Pages-Dateien abgleichen."""

import json
import tempfile
import unittest
from collections import Counter
from pathlib import Path

import bauen as b
from bauhilfe import seiten
from test_insel import geometrie, platten
from varianten import erzeugen


class Massstab(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        lagen, cls.orte = b.gestalte()
        cls.plan = b.baue(lagen)

    def test_keine_ueberhoehung(self):
        self.assertEqual(b.STUFEN, {"1x": 160})
        self.assertEqual(self.plan["massstab"], {
            "meter_pro_noppe": 400, "meter_pro_platte": 160, "meer": 3,
        })
        self.assertEqual(b.massstab.pruefe(self.plan)["nenner"], 50000)
        for stufe in (0, 32, 64, 159, 161):
            with self.subTest(stufe=stufe):
                with self.assertRaises(ValueError):
                    b.gestalte(stufe)
                falsche_skala = {**self.plan["massstab"], "meter_pro_platte": stufe}
                with self.assertRaises(ValueError):
                    b.export({**self.plan, "massstab": falsche_skala})

    def test_bauplan_und_bestellung(self):
        plan = self.plan
        self.assertEqual(plan, b.bestand.lesen(b.HIER / "modell/plan.json"))
        self.assertEqual(len(self.orte), 19)
        raster, nummern, bedarf = platten(plan)
        self.assertEqual(bedarf.total(), 3113)
        self.assertEqual(len(plan["pages"]), 557)
        gruppen = seiten(plan)
        self.assertEqual(len(gruppen), 394)
        self.assertEqual([s for g in gruppen for s in g], list(range(1, 558)))

        # Die erste Landplatte liegt bündig mit Wasser und Schriftzug.
        land = {
            p for p, k in raster[b.MEER].items()
            if nummern[k] not in b.FLIESEN and
            (p in raster[b.MEER + 1] or b.KATALOG[nummern[k]][1] != "Dark Blue")
        }
        self.assertEqual(land, set(b.hoehen_dm()))
        for pos, soll in [((24, 60), 3), ((8, 72), 2)]:
            self.assertEqual(max(z for z, lage in raster.items() if pos in lage) - 3, soll)

        # Unabhängig vom Toolset jede Geländeoberkante einschließlich des
        # Höhenausgleichs unter den vergrößerten Gebäuden nachrechnen.
        hoehen = {p: 3 + (dm + 800) // 1600 for p, dm in b.hoehen_dm().items()}
        for ort, formen in b.architektur(b.relief()):
            for p in formen[0]:
                hoehen[p] = ort["sockel"]
        gebaut = {}
        for s in plan["pages"]:
            if s["name"].startswith("Relief · "):
                for _, x, y, w, t, z in s["items"]:
                    self.assertEqual(s["name"], f"Relief · {(z-3)*160} m")
                    for i in range(x, x+w):
                        for j in range(y, y+t):
                            if (i, j) in land:
                                gebaut[i, j] = z
        self.assertEqual(gebaut, hoehen)
        dateien = b.export(plan)
        geometrie(plan, dateien["ibiza.ldr"])
        self.assertIn("400 m/stud, 160 m/plate", dateien["ibiza.ldr"])
        self.assertEqual(b.bestand.importiere(dateien["pick-a-brick.csv"]), Counter(bedarf))

    def test_veroeffentlichung(self):
        with tempfile.TemporaryDirectory() as tmp:
            ziel = Path(tmp) / "site"
            erzeugen(ziel)
            infos = json.loads((ziel / "varianten.json").read_bytes())
            self.assertEqual(len(infos), 1)
            info = infos[0]
            self.assertEqual((info["slug"], info["label"], info["stufe"]), ("1x", "1×", 160))
            self.assertEqual((info["sa_talaia"], info["es_vedra"]), (3, 2))
            self.assertEqual((info["teile"], info["schritte"], info["seiten"]), (3113, 557, 394))
            self.assertEqual(info["csv"], ["pick-a-brick.csv"])
            self.assertEqual(list(ziel.rglob("plan.json")), [ziel / "modell/1x/plan.json"])
            for name in ("plan.json", "pick-a-brick.csv", "ibiza.ldr"):
                self.assertEqual((ziel / "modell/1x" / name).read_bytes(),
                                 (b.HIER / "modell" / name).read_bytes())
            for art in ("modell", "bauhilfe"):
                self.assertTrue((ziel / art / "1x" / "index.html").is_file())
                # Alte Links aus früheren Bauanleitungen müssen ihren Stand benennen.
                for slug in ("2-5x", "5x"):
                    archiv = ziel / art / slug
                    self.assertEqual([p.name for p in archiv.iterdir()], ["index.html"])
                    html = (archiv / "index.html").read_text(encoding="utf-8")
                    self.assertIn("2e28aeb967c5eed8ea95ee5ba8654bae76360a0b", html)
                    self.assertIn("Früherer Entwurf", html)
