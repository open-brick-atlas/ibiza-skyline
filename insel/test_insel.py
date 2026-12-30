"""Prüfung der gespeicherten Dateien, einschließlich Geometrie und Ausfalltests."""

import math
import unittest
from collections import Counter

from bauen import (
    BASIS,
    DSM,
    FARBEN,
    HIER,
    KATALOG,
    MEER,
    META,
    OSM,
    PALETTE,
    STUFE,
    B,
    T,
    architektur,
    baue,
    bestand,
    export,
    gestalte,
    hoehen_dm,
    lade,
    relief,
    verbund,
    vorschau,
)
from kueste import FLIESEN, NAME, schild
from skyline import stabilitaet
from skyline.pruefung import pruefe_ldraw
from vergleich import bild

ORDNER = HIER / "modell"


def check(ok, text):
    if not ok:
        raise ValueError(text)


def unterste(nr, z):
    """Im Plan ist z die Oberkante. Ein Standardstein belegt drei Plattenlagen."""
    return z - 2 if KATALOG[nr][0].startswith("Brick ") else z


def platten(plan):
    """Plan nach Noppenlagen auflösen. Lücken, doppelte Belegung und fehlende Auflage erkennen."""
    schichten = {}
    nummern = {}
    folge = Counter()
    letzte = 0
    bauten = {o["name"]: o["sockel"] for o, _ in architektur(relief(plan["massstab"]["meter_pro_platte"]))}
    begonnen = set()
    abschnitt = None
    sockel = {"Küstensockel": 1, "Mittelmeer": 2}
    for s, seite in enumerate(plan["pages"], 1):
        check(s == seite["s"] and 0 < len(seite["items"]) <= 16, "Schrittfolge")
        nr, *_, z = seite["items"][0]
        start = unterste(nr, z)
        if seite["name"] != abschnitt:
            abschnitt = seite["name"]
            if abschnitt in bauten:
                check(abschnitt not in begonnen, "Bauwerk in mehreren Abschnitten")
                begonnen.add(abschnitt)
                check(start == bauten[abschnitt] + 1, "Anschluss am Fundament")
                letzte = start
            else:
                check(not begonnen, "Gelände nach Bauwerk")
        if abschnitt in sockel:
            check(
                letzte == 0 and start == sockel[abschnitt], "Sockel nach Relief oder falsche Lage"
            )
        else:
            # Zwischen zwei Unterkanten können zwei bereits belegte Steinlagen liegen.
            check(start >= max(letzte, MEER), "Reihenfolge der Unterkanten")
            letzte = start
        for nr, x, y, b, t, z in seite["items"]:
            check(all(type(n) is int for n in (x, y, b, t, z)), "Noppenraster")
            check(unterste(nr, z) == start, "Verschiedene Unterkanten im selben Schritt")
            check(0 <= x < x + b <= B and 0 <= y < y + t <= T, "Außerhalb des Rasters")
            art = "Tile" if nr in FLIESEN else "Brick" if z > start else "Plate"
            check(abschnitt not in sockel or art == "Plate", "Sockel aus Platten")
            check(
                KATALOG[nr] == plan["parts"][nr]
                and KATALOG[nr][0].removesuffix(" with Groove")
                == f"{art} {min(b, t)} × {max(b, t)}",
                "Teileform",
            )
            teil = len(nummern)
            nummern[teil] = nr
            folge[nr] += 1
            darunter = schichten.get(start - 1, {})
            for i in range(x, x + b):
                for j in range(y, y + t):
                    if start > 1:
                        check((i, j) in darunter, f"Freie Unterseite in Schritt {s}")
                        check(nummern[darunter[i, j]] not in FLIESEN, "Auf glatter Fliese")
                    for lage in range(start, z + 1):
                        feld = schichten.setdefault(lage, {})
                        check((i, j) not in feld, f"Überlappung in Schritt {s}, Lage {lage}")
                        feld[i, j] = teil
    check(begonnen == bauten.keys(), "Bauwerk fehlt")
    check(set(folge) == set(plan["parts"]), "Unbenutzte Teile")
    return schichten, nummern, folge


def fugen(schichten):
    kreuz, gleich = 0, 0
    for z, lage in schichten.items():
        oben = schichten.get(z + 1, {})
        kontakt = {p for p in oben if oben[p] != lage[p]}
        for (x, y), nr in lage.items():
            for n in ((x + 1, y), (x, y + 1)):
                if (x, y) in kontakt and n in kontakt and nr != lage[n]:
                    if oben[x, y] == oben[n]:
                        kreuz += 1
                    else:
                        gleich += 1
    return kreuz, gleich


def zusammenhang(feld, nachbarn):
    offen = set(feld)
    stapel = [offen.pop()]
    while stapel:
        for q in nachbarn(stapel.pop()):
            if q in offen:
                offen.remove(q)
                stapel.append(q)
    return not offen


def gepruefter_verband(schichten):
    # Klemmkontakt ist nur vertikal möglich. Jeder Graphknoten steht für ein eigenes Teil.
    graph = {}
    for z, feld in sorted(schichten.items()):
        for punkt, nr in feld.items():
            graph.setdefault(nr, set())
            if z > 1:
                unten = schichten[z - 1][punkt]
                if nr != unten:
                    graph[nr].add(unten)
                    graph[unten].add(nr)
        if z in (2, len(schichten)):
            check(zusammenhang(graph, graph.get), f"Getrennte Baugruppen nach Lage {z}")


def geometrie(plan, ldraw):
    """Vom lokalen LDraw-Ursprung über alle Matrizen zurück zu Noppen und Schritt."""
    pruefe_ldraw(plan, ldraw, FARBEN)
    formate = {}
    erwartet = Counter()
    for seite in plan["pages"]:
        for nr, x, y, b, t, z in seite["items"]:
            _, c, _, part = KATALOG[nr]
            formate[part + ".dat"] = max(b, t), min(b, t)
            erwartet[seite["s"], x, y, b, t, z, FARBEN[c], part + ".dat"] += 1
    ist = Counter()
    schritt = 1
    for zeile in ldraw.splitlines():
        p = zeile.split()
        if p[:2] == ["0", "STEP"]:
            schritt += 1
        elif p[0] == "1":
            mx, my, mz, *m = map(int, p[2:-1])
            check(
                m in ([1, 0, 0, 0, 1, 0, 0, 0, 1], [0, 0, -1, 0, 1, 0, 1, 0, 0]),
                "Drehmatrix",
            )
            w, d = formate[p[-1]]
            b, t = (w, d) if m[0] else (d, w)
            x, y, z = 1 + mx / 20 - b / 2, 3 + mz / 20 - t / 2, -my / 8
            ist[schritt, x, y, b, t, z, int(p[1]), p[-1]] += 1
    check(ist == erwartet, "LDraw-Position oder Orientierung")


class Insel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lagen, cls.orte = gestalte()
        cls.plan = bestand.lesen(ORDNER / "plan.json")
        cls.schichten, cls.nummern, cls.bedarf = platten(cls.plan)
        cls.modell = vorschau(cls.plan, cls.orte)

    def test_geografie(self):
        land = {(x, y) for y, row in enumerate(OSM["land"]) for x, v in enumerate(row) if v}
        haupt = {p for p in land if OSM["land"][p[1]][p[0]] == 1}
        self.assertEqual(META["meter"], 400)
        self.assertEqual(len(haupt), 3551)
        self.assertTrue(
            zusammenhang(
                haupt,
                lambda p: ((p[0] + i, p[1] + j) for i, j in [(0, 1), (0, -1), (1, 0), (-1, 0)]),
            )
        )
        # Wasser und niedriges Land teilen sich die Lage MEER. Unter höherem
        # Gelände können auch dunkelblaue Platten verborgen sein.
        modell_land = {
            p
            for p, k in self.schichten[MEER].items()
            if self.nummern[k] not in FLIESEN
            and (p in self.schichten[MEER + 1] or KATALOG[self.nummern[k]][1] != "Dark Blue")
        }
        self.assertEqual(land, modell_land)
        self.assertEqual(len(land), 3564)
        self.assertEqual(len(lade("kueste")), 4)
        for y in range(T):
            for x in range(B):
                f = OSM["anteil"][y][x]
                if f != 500:
                    self.assertEqual(f > 500, (x, y) in land)
                if (x, y) in land:
                    self.assertGreater(DSM["anzahl"][y][x], 0)
                    self.assertLessEqual(DSM["mittel_dm"][y][x], DSM["maximum_dm"][y][x])
        # Numerische Kontrolle der Flächenüberdeckung aus den gerundeten Noppenanteilen.
        schnitt = sum(OSM["anteil"][y][x] for x, y in haupt) / 1000 * 400**2
        iou = schnitt / (META["flaechen_m2"][0] + len(haupt) * 400**2 - schnitt)
        self.assertAlmostEqual(iou, META["iou"], places=4)
        self.assertGreater(iou, 0.97)
        pos = lade("positionen")
        self.assertEqual(len(self.orte), 19)
        ausnahmen = set()
        for o in self.orte:
            u, v = pos[o["id"]]
            anker = (int(o["x"]), int(o["y"]))
            self.assertIn(anker, land)
            if (int(u), int(v)) != anker:
                self.assertNotIn((int(u), int(v)), land)
                self.assertIn("hinweis", o)
                ausnahmen.add(o["id"])
            self.assertEqual(
                anker,
                min(land, key=lambda p: math.hypot(u - p[0] - 0.5, v - p[1] - 0.5)),
            )
            self.assertEqual(OSM["land"][anker[1]][anker[0]] == 1, o["id"] != "tagomago")
            self.assertLessEqual(math.hypot(u - o["x"], v - o["y"]), math.sqrt(0.5))
            self.assertGreaterEqual(len(o["quellen"]), 2)

        self.assertEqual(ausnahmen, {"valls", "tagomago", "botafoc"})

    def test_massstab_und_gipfel(self):
        # 8 mm Noppenabstand, 3,2 mm Plattenhöhe. Beide Achsen 1 : 50.000.
        self.assertEqual((META["meter"], STUFE, MEER), (400, 160, 3))
        self.assertEqual(STUFE * 20, META["meter"] * 8)
        self.assertEqual(
            self.plan["massstab"],
            {
                "meter_pro_noppe": 400,
                "meter_pro_platte": 160,
                "meer": 3,
            },
        )
        self.assertEqual(self.modell["meer"], MEER)
        gipfel = {tuple(g["zelle"]): (g["name"], g["meter"]) for g in lade("gipfel")}
        self.assertEqual(gipfel, {(24, 60): ("sa Talaia", 475), (8, 72): ("Es Vedrà", 382)})
        dm, hoch = hoehen_dm(), relief()
        self.assertEqual(len(dm), 3564)
        self.assertEqual(hoch.keys(), dm.keys())
        self.assertEqual((hoch[24, 60], hoch[8, 72], hoch[52, 82]), (4, 3, 1))
        self.assertEqual(Counter(hoch.values()), {1: 1364, 2: 1940, 3: 257, 4: 3})

        # Die Webansicht enthält auch die ungerundete Höhe vor dem Ausgleich
        # unter einem Bauwerk. Jede Landzelle einzeln gegen das DSM prüfen.
        raster = self.modell["relief"]
        self.assertEqual(len(raster), len(dm))
        self.assertEqual({(x, y) for x, y, *_ in raster}, dm.keys())
        for x, y, z, _, meter in raster:
            p = (x, y)
            self.assertTrue(OSM["land"][y][x], p)
            soll = 10 * gipfel[p][1] if p in gipfel else max(0, DSM["mittel_dm"][y][x])
            self.assertEqual(dm[p], soll, p)
            self.assertEqual(meter, soll / 10, p)
            self.assertEqual(z, BASIS + hoch[p], p)
            fehler_dm = (z - MEER) * STUFE * 10 - soll
            self.assertLessEqual(abs(fehler_dm), 800, p)
            self.assertNotEqual(fehler_dm, -800, f"Halbe Stufe bei {p} aufrunden")

        # Nur unter einem Bauwerk wird bis zur höchsten Zelle seines
        # Fundaments aufgefüllt. Die tatsächlich verbauten Platten nachzählen.
        soll = {p: BASIS + z for p, z in hoch.items()}
        for ort, lagen in architektur(hoch):
            niveau = max(BASIS + hoch[p] for p in lagen[0])
            self.assertEqual(ort["sockel"], niveau)
            soll.update(dict.fromkeys(lagen[0], niveau))
        ist = {}
        for seite in self.plan["pages"]:
            if seite["name"].startswith("Relief · "):
                for nr, x, y, b, t, z in seite["items"]:
                    self.assertEqual(seite["name"], f"Relief · {(z - MEER) * STUFE} m")
                    for i in range(x, x + b):
                        for j in range(y, y + t):
                            if (i, j) in hoch:
                                ist[i, j] = z
        self.assertEqual(ist, soll)

    def test_bauabschnitte(self):
        # Die Kulturstätten liegen jeweils auf der Zelle des UNESCO-Bezugspunkts.
        anker = {o["id"]: (int(o["x"]), int(o["y"])) for o in self.orte}
        self.assertEqual(anker["dalt-vila"], (59, 62))
        self.assertEqual(anker["puig-des-molins"], (58, 62))
        self.assertEqual(anker["sa-caleta"], (37, 72))
        self.assertEqual(anker["sant-josep"], (28, 57))
        self.assertEqual(len(anker), len(self.orte))
        self.assertEqual(set(anker), set(lade("positionen")))
        plan = self.plan["pages"]
        modell = self.modell
        ab = 369
        for o, (ort, lagen) in zip(modell["orte"], architektur(relief()), strict=True):
            self.assertEqual(o["start"], ab)
            self.assertEqual(ort["id"], o["id"])
            soll = {
                (x, y, z): PALETTE[c]
                for z, lage in enumerate(lagen, ort["sockel"] + 1)
                for (x, y), c in lage.items()
            }
            ist = {}
            for seite in plan[ab - 1 : o["ende"]]:
                self.assertEqual(seite["name"], o["name"])
                for nr, x, y, b, t, z in seite["items"]:
                    for i in range(x, x + b):
                        for j in range(y, y + t):
                            for lage in range(unterste(nr, z), z + 1):
                                ist[i, j, lage] = KATALOG[nr][1]
            self.assertEqual(soll, ist)
            ab = o["ende"] + 1
        self.assertEqual(ab, len(plan) + 1)

    def test_kuestensaum(self):
        land = set(relief())
        kreis = {
            (x + i, y + j)
            for x, y in land
            for i in range(-4, 5)
            for j in range(-4, 5)
            if math.hypot(i, j) <= 4
        }
        tafel = {(i, j) for i in range(15, 44) for j in range(75, 82)}
        self.assertTrue(land.isdisjoint(tafel))
        umschlossen = {(9, 67), (24, 74), (25, 74), (26, 74)}
        soll = kreis | tafel | umschlossen
        self.assertEqual(len(soll), 5086)
        for z in (1, 2, MEER):
            self.assertEqual(self.schichten[z].keys(), soll)
        for z in (1, 2):
            self.assertEqual(
                {KATALOG[self.nummern[k]][1] for k in self.schichten[z].values()},
                {"Dark Blue"},
            )
        self.assertEqual(NAME, "EIVISSA")
        self.assertEqual(set(schild()), tafel)
        fliesen = {
            (z, p): KATALOG[self.nummern[k]][1]
            for z, f in self.schichten.items()
            for p, k in f.items()
            if self.nummern[k] in FLIESEN
        }
        self.assertEqual(fliesen.keys(), {(3, p) for p in tafel})
        self.assertEqual(Counter(fliesen.values()), {"White": 62, "Dark Blue": 141})
        self.assertEqual(
            [s["s"] for s in self.plan["pages"] if s["name"] == NAME],
            list(range(239, 244)),
        )

    def test_sockelaufbau(self):
        # Zu jeder Deckplatte prüfen, was im Moment des Aufsetzens bereits
        # zusammenhängt. Gleichzeitige Teile desselben Schritts einzeln prüfen.
        lose, fest = set(), set()
        for seite in self.plan["pages"]:
            if seite["name"] not in {"Küstensockel", "Mittelmeer"}:
                break
            for _, x, y, b, t, z in seite["items"]:
                if z == 1:
                    lose.add(self.schichten[1][x, y])
                    self.assertLessEqual(len(lose), 6 if fest else 2, seite["s"])
                    continue
                griff = {self.schichten[1][i, j] for i in range(x, x + b) for j in range(y, y + t)}
                if fest:
                    self.assertTrue(griff & fest, f"Getrennte Gruppe in Schritt {seite['s']}")
                self.assertEqual(griff - fest, lose, f"Lose Platte in Schritt {seite['s']}")
                fest.update(griff)
                lose.clear()
        self.assertFalse(lose)
        self.assertEqual(fest, set(self.schichten[1].values()))

    @classmethod
    def referenz(cls):
        if not hasattr(cls, "_alt"):
            cls._alt = baue(cls.lagen, referenz=True)
        return cls._alt

    def test_sockelvergleich(self):
        alt, neu = self.referenz(), self.plan

        def aufbau(plan):
            return [(s["name"], t) for s in plan["pages"] for t in s["items"] if t[5] > 2]

        self.assertEqual(aufbau(alt), aufbau(neu))
        self.assertEqual(bild(alt, neu).encode(), (HIER / "sockelvergleich.svg").read_bytes())
        a, b = [stabilitaet.analysiere(p) for p in (alt, neu)]
        self.assertEqual((a["teile"], a["bruecken"], a["max_abtrennbar"]), (480, 122, 4))
        self.assertEqual((a["fugen"][0]["durchgehend"], a["fugen"][0]["laengste"]), (232, 24))
        self.assertEqual(
            (b["gruppen"], b["teile"], b["bruecken"], b["max_abtrennbar"]),
            (1, 474, 29, 1),
        )
        f = b["fugen"][0]
        self.assertEqual(f["durchgehend"], 0)
        for k, anzahl in [("unten", 1788), ("oben", 1768)]:
            self.assertEqual((f[k]["gesamt"], f[k]["ueberbrueckt"]), (anzahl, anzahl))
        spitzen = {(p["x"], p["y"]) for p in f["spitzen"]}
        self.assertEqual(len(spitzen), 17)
        self.assertTrue(spitzen <= {(p["x"], p["y"]) for p in b["engstellen"]})
        for plan, engstellen, anzahl, lang in [(alt, 239, 531, 21), (neu, 205, 340, 9)]:
            r = stabilitaet.analysiere(plan, bis=3)
            self.assertEqual(
                (
                    r["gruppen"],
                    r["bruecken"],
                    r["fugen"][1]["durchgehend"],
                    r["fugen"][1]["laengste"],
                ),
                (1, engstellen, anzahl, lang),
            )

    def test_biegung(self):
        try:
            from importlib.util import find_spec

            import numpy

            if find_spec("scipy") is None:
                raise ImportError
        except ImportError:
            self.skipTest("Optionaler Vergleich erfordert NumPy und SciPy")
        from skyline.biegung import vergleiche

        for r in vergleiche(self.referenz(), self.plan):
            # Die Differenz der 2×2-Nachgiebigkeitsmatrizen soll positiv
            # definit sein, auch für Mischungen der beiden Lastfälle.
            def matrix(c):
                return numpy.array([[c["x"], c["xy"]], [c["xy"], c["y"]]])

            alt, neu = map(matrix, (r["vorher"], r["nachher"]))
            self.assertGreater(numpy.linalg.eigvalsh(alt - neu)[0], 0)
            self.assertLess(max(r["relativ"].values()), 0.80)

    def test_verbund_und_farbe(self):
        self.assertEqual(len(self.schichten), len(self.lagen))
        gepruefter_verband(self.schichten)
        result = verbund.analysiere(self.plan, KATALOG)
        glatt = sum(self.bedarf[k] for k in FLIESEN)
        steine = sum(n for k, n in self.bedarf.items() if KATALOG[k][0].startswith("Brick "))
        self.assertEqual((glatt, steine), (78, 7))
        self.assertEqual(result["uebersprungen"], glatt)
        self.assertEqual(result["geprueft"], sum(self.bedarf.values()) - glatt)
        self.assertFalse(result["kandidaten"])
        boden = relief()
        for z, (_, lage) in enumerate(self.lagen, 1):
            self.assertEqual(lage.keys(), self.schichten[z].keys())
            for p, farbe in lage.items():
                nr = self.nummern[self.schichten[z][p]]
                # Nur die verdeckten, beige geplanten Innenzellen dürfen anders gefärbt werden.
                if z <= BASIS or p not in boden or z >= BASIS + boden[p] or farbe != "T":
                    self.assertEqual(KATALOG[nr][1], PALETTE[farbe])

    def test_ldraw(self):
        ldr = (ORDNER / "ibiza.ldr").read_text(encoding="utf-8")
        geometrie(self.plan, ldr)
        zeile = next(x for x in ldr.splitlines() if x.startswith("1 "))
        felder = zeile.split()
        felder[2] = str(int(felder[2]) + 20)
        with self.assertRaisesRegex(ValueError, "LDraw-Position"):
            geometrie(self.plan, ldr.replace(zeile, " ".join(felder), 1))

    def test_csv_und_fehlen_einer_sorte(self):
        ist = bestand.importiere((ORDNER / "pick-a-brick.csv").read_text())
        self.assertEqual(ist, self.bedarf)
        self.assertEqual((len(ist), sum(ist.values())), (91, 3113))
        self.assertFalse(bestand.abgleich(self.plan, ist))
        self.assertEqual(ist.pop("346028"), 2)
        (diff,) = bestand.abgleich(self.plan, ist)
        self.assertEqual((diff["element"], diff["fehlt"], diff["fehlt_ab"]), ("346028", 2, 341))
        ist["346028"] = 1
        (diff,) = bestand.abgleich(self.plan, ist)
        self.assertEqual((diff["fehlt"], diff["fehlt_ab"]), (1, 344))

    def test_neubau(self):
        neu = baue(self.lagen)
        self.assertEqual(neu, self.plan)
        for name, inhalt in export(neu).items():
            self.assertEqual((ORDNER / name).read_bytes(), inhalt.encode("utf-8"))
        vorlage = (HIER / "ansicht.html").read_text(encoding="utf-8")
        self.assertEqual(vorlage.count("__MODELL__"), 1)
        m = self.modell
        self.assertEqual(len(m["teile"]), len(m["schritte"]))
        self.assertEqual(Counter(t[-1] for t in m["teile"]), self.bedarf)
        self.assertEqual(len(m["orte"]), 19)
        self.assertEqual(m["mass"], [108, 87])
        self.assertEqual(m["name"], "Eivissa")
        self.assertEqual(m["basis"], 2)
        self.assertEqual(set(m["fliesen"]), set(FLIESEN))
        self.assertEqual(max(m["schritte"]), 557)
        self.assertEqual(len(self.schichten), 21)
        self.assertEqual(
            m["teile"],
            [
                [x, y, unterste(nr, z) - 1, b, t, z - unterste(nr, z) + 1, KATALOG[nr][2], nr]
                for seite in neu["pages"]
                for nr, x, y, b, t, z in seite["items"]
            ],
        )

    def test_optimierung(self):
        # Ohne den gespeicherten Reliefplan die beiden vorherigen Suchstufen
        # wirklich durchlaufen. Alle Varianten müssen denselben Raum füllen.
        vorher = None
        for name, plan in [
            ("Grundbelegung", baue(self.lagen, optimieren=False, cache=False)),
            ("Streifensuche", baue(self.lagen, cache=False)),
            ("Ganze Lagen", self.plan),
        ]:
            lagen, _, mengen = platten(plan)
            self.assertEqual(lagen.keys(), self.schichten.keys())
            for z, lage in lagen.items():
                self.assertEqual(lage.keys(), self.schichten[z].keys(), (name, z))
            kreuz, gleich = fugen(lagen)
            anzahl = sum(mengen.values())
            print(
                f"{name}: {anzahl} Teile, {kreuz} überbrückte und {gleich} durchgehende Fugenabschnitte"
            )
            anteil = kreuz / (kreuz + gleich)
            if vorher:
                alte_anzahl, alte_fugen, alter_anteil = vorher
                self.assertLess(anzahl, alte_anzahl, name)
                self.assertLess(gleich, alte_fugen, name)
                self.assertGreater(anteil, alter_anteil, name)
            vorher = anzahl, gleich, anteil


if __name__ == "__main__":
    unittest.main()
