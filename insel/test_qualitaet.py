"""Grenzwerte für das fertige Modell. Größere Entwürfe neu begutachten."""

import hashlib
import re
import unittest
from collections import Counter

from bauen import DATEN, HIER, KATALOG, bestand, export, lade
from skyline import kosten, stabilitaet

ROOT = HIER.parent


class Gesamtmodell(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan = bestand.lesen(HIER / "modell/plan.json")
        cls.verbund = stabilitaet.analysiere(cls.plan, bis=None)

    def test_einzelkontakte(self):
        r = self.verbund
        # Bis zur höchsten Oberkante prüfen, auch bei zusätzlichen Lagen.
        teile = [t for s in self.plan["pages"] for t in s["items"]]
        self.assertEqual(
            (r["gruppen"], r["teile"], r["bis"]), (1, len(teile), max(t[5] for t in teile))
        )
        self.assertTrue(all(f["ohne_auflage"] == 0 for f in r["fugen"]))
        self.assertLessEqual(r["bruecken"], 573)
        self.assertLessEqual(r["max_abtrennbar"], 3)
        groessen = Counter(p["teile"] for p in r["engstellen"])
        self.assertLessEqual(groessen[3], 6)
        self.assertLessEqual(groessen[2] + groessen[3], 17)
        self.assertLessEqual(sum(f["durchgehend"] for f in r["fugen"]), 1127)
        self.assertGreaterEqual(r["fugen"][1]["unten"]["ueberbrueckt"], 1428)
        self.assertEqual(r["fugen"][1]["unten"]["offen"], 0)

    def test_gipfel_und_leuchttuerme(self):
        for p in self.verbund["engstellen"]:
            if (p["x"], p["y"]) in {(24, 60), (8, 72)}:
                self.assertLessEqual(p["teile"], 1)
        # 1×2 über drei Plattenhöhen in jedem der vormals schlanken Türme.
        schafte = {
            s["name"] for s in self.plan["pages"] if any(t[0] == "300401" for t in s["items"])
        }
        self.assertTrue(
            {"Far de Botafoc", "Far de Tagomago", "Far de ses Coves Blanques"} <= schafte
        )

    def test_kosten(self):
        k = lade("kosten")
        self.assertEqual(set(KATALOG), set(k["angebote"]))
        self.assertEqual({v[3] for v in KATALOG.values()}, set(k["formen"]))
        r = kosten.analysiere(self.plan, k)
        self.assertTrue(r["vollstaendig"])
        self.assertEqual((r["teile"], r["sorten"]), (3113, 91))
        self.assertEqual((r["masse_mg"], r["preis_cent"]), (2887920, 41092))
        mengen = bestand.summen(bestand.bedarf(self.plan))
        self.assertEqual(mengen["300501"] + mengen["300401"], 7)
        self.assertEqual(sum(p["anzahl"] for p in r["einkauf"]), sum(mengen.values()))
        del k["angebote"]["346028"]
        ohne = kosten.analysiere(self.plan, k)
        self.assertEqual(ohne["ohne_preis"], {"346028": 2})
        self.assertIsNone(ohne["preis_cent"])

    def test_quellen_im_export(self):
        self.assertIn("OpenStreetMap", self.plan["credit"])
        self.assertIn("WorldDEM-30", self.plan["credit"])
        self.assertIn("ODbL", self.plan["lizenz"])
        text = export(self.plan)["ibiza.ldr"]
        self.assertIn("0 Author: Open Brick Atlas", text)
        self.assertIn("0 !LICENSE Design CC BY 4.0", text)
        self.assertIn(self.plan["credit"], text)


class Reproduktion(unittest.TestCase):
    def test_wkb_archiv(self):
        quellen = lade("quellen")
        name = quellen["islas-baleares-261228.osm.pbf"]["auszug"]
        self.assertEqual(
            hashlib.sha256((DATEN / name).read_bytes()).hexdigest(), quellen[name]["sha256"]
        )
        self.assertIn("ODbL", quellen[name]["lizenz"])

    def test_toolset_stand(self):
        ci = (ROOT / ".github/workflows/modell.yml").read_text(encoding="utf-8")
        refs = re.findall(r"^\s*ref: ([a-f0-9]{40})$", ci, re.MULTILINE)
        self.assertEqual(len(set(refs)), 1)
        for zeile in ci.splitlines():
            if "uses: actions/" in zeile:
                self.assertRegex(zeile, r"@[a-f0-9]{40}\b")
        for datei in [HIER / "VERBUND.md", HIER / "README.md"]:
            links = re.findall(
                r"skyline-toolset/(?:tree|blob)/([a-f0-9]{40})", datei.read_text(encoding="utf-8")
            )
            self.assertEqual(set(links), set(refs), datei.name)
