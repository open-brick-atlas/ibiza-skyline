"""Einmaliger Neuaufbau des geografischen Rasters. Ohne Netzzugriff aus lokalen Quelldateien."""

import hashlib
import json
import lzma
from pathlib import Path

import numpy as np
import osmium as osm
import projektion
import shapely as s
import tifffile
from projektion import INSELN, B, M, T, X, Y, utm

HIER = Path(__file__).resolve().parent
DATEN = HIER / "daten"
PBF = "islas-baleares-261228.osm.pbf"
ARCHIV = "eivissa-261228.wkb.xz"


def zuordnen(polygone):
    """Jede Insel muss genau einen bekannten Referenzpunkt enthalten."""
    ergebnis = []
    for name, (x, y) in INSELN.items():
        treffer = [p for p in polygone if s.contains_xy(p, X + (x + 0.5) * M, Y - (y + 0.5) * M)]
        if len(treffer) != 1 or treffer[0] in ergebnis:
            raise ValueError(f"Inselidentität prüfen: {name}")
        ergebnis.extend(treffer)
    if len(ergebnis) != len(polygone):
        raise ValueError("Unbekannte Insel")
    return ergebnis


def lade(ordner, datei):
    quelle = json.loads((DATEN / "quellen.json").read_text(encoding="utf-8"))[datei]
    pfad = ordner / datei
    if hashlib.sha256(pfad.read_bytes()).hexdigest() != quelle["sha256"]:
        raise ValueError(f"Prüfsumme der Quelldatei {datei} stimmt nicht")
    return pfad


def proj(g):
    return s.transform(g, utm, interleaved=False)


def kuesten(pfad):
    wege = (
        osm.FileProcessor(str(pfad))
        .with_locations()
        .with_filter(osm.filter.EntityFilter(osm.osm.WAY))
        .with_filter(osm.filter.TagFilter(("natural", "coastline")))
    )
    linien = [
        s.LineString([(p.lon, p.lat) for p in w.nodes])
        for w in wege
        if 1.1 < w.nodes[0].lon < 1.7 and 38.815 < w.nodes[0].lat < 39.17
    ]
    inseln = sorted(
        (proj(s.Polygon(g.exterior)) for g in s.get_parts(s.polygonize(linien))),
        key=lambda g: -g.area,
    )
    auswahl = [p for p in inseln if p.area >= 500000]
    if len(auswahl) != 4 or not all(
        p.is_valid and s.box(X, Y - T * M, X + B * M, Y).contains(p) for p in auswahl
    ):
        raise ValueError("Küstengeometrien oder Ausschnitt prüfen")
    return zuordnen(auswahl)


def nutzung(pfad):
    """Thematische OSM-Flächen. Mit Multipolygonen und Innenringen."""
    polys = {k: [] for k in ("wald", "ort", "salz", "feld", "busch")}
    geo = osm.geom.WKBFactory()
    for a in (
        osm.FileProcessor(str(pfad))
        .with_areas()
        .with_filter(osm.filter.EntityFilter(osm.osm.AREA))
        .with_filter(osm.filter.KeyFilter("landuse", "natural"))
    ):
        n = a.tags.get("natural")
        l = a.tags.get("landuse")
        if l == "salt_pond":
            k = "salz"
        elif n == "scrub":
            k = "busch"
        elif n == "wood" or l == "forest":
            k = "wald"
        elif l in ("residential", "industrial", "retail", "commercial"):
            k = "ort"
        elif l in ("farmland", "vineyard", "orchard"):
            k = "feld"
        else:
            continue
        p = next(iter(next(iter(a.outer_rings()))))
        if not (1.1 < p.lon < 1.7 and 38.81 < p.lat < 39.17):
            continue
        g = proj(s.from_wkb(geo.create_multipolygon(a)))
        polys[k].append(g if g.is_valid else s.make_valid(g))
    return polys


def gitter():
    j, i = np.indices((T, B))
    return s.box(X + i * M, Y - (j + 1) * M, X + (i + 1) * M, Y - j * M)


def anteile(polys, zellen):
    """Jede Themenklasse innerhalb einer Zelle nur einmal zählen."""
    ij = s.STRtree(polys).query(zellen.ravel(), predicate="intersects")
    gruppen = {}
    for i, j in ij.T:
        gruppen.setdefault(i, []).append(polys[j])
    result = np.zeros(zellen.size)
    for i, gs in gruppen.items():
        result[i] = s.union_all(s.intersection(zellen.flat[i], gs)).area / M**2
    return result.reshape(T, B)


def hoehen(ordner, land):
    """Pixelzentren gemäß GeoTIFF PixelIsPoint. Höhen auf die OSM-Landfläche beschränken."""
    daten = []
    for lat in [38, 39]:
        name = f"Copernicus_DSM_COG_10_N{lat}_00_E001_00_"

        def band(b, name=name, lat=lat):
            with tifffile.TiffFile(lade(ordner, name + b + ".tif")) as tif:
                t = tif.geotiff_metadata
                if (
                    list(t["ModelTiepoint"]) != [0, 0, 0, 1, lat + 1, 0]
                    or t["GTRasterTypeGeoKey"] != 2
                    or t["GeographicTypeGeoKey"] != 4326
                    or list(t["ModelPixelScale"][:2]) != [1 / 3600] * 2
                ):
                    raise ValueError("Unerwartetes GeoTIFF-Raster")
                return tif.pages[0].asarray()

        d, w = band("DEM"), band("WBM")
        # Ausschließlich Außenozean ausschließen. Salzbecken gehören zum Inselinneren.
        j, i = np.where(w != 1)
        x, y = utm(1 + i / 3600, lat + 1 - j / 3600)
        drin = s.contains_xy(land, x, y)
        daten.append((x[drin], y[drin], d[j[drin], i[drin]]))
    x, y, z = [np.concatenate(a) for a in zip(*daten)]
    k = ((Y - y) // M * B + (x - X) // M).astype(int)
    n = np.bincount(k, minlength=B * T)
    mittel = np.bincount(k, weights=z, minlength=B * T) / n.clip(min=1)
    maximum = np.full(B * T, -100.0)
    np.maximum.at(maximum, k, z)
    print("DSM-Maximum", z.max(), "m bei", x[z.argmax()], y[z.argmax()])
    return [v.reshape(T, B) for v in (n, mittel, maximum)]


def speichere(name, daten):
    (DATEN / name).write_text(
        json.dumps(daten, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8"
    )


def osm_auszug(ordner):
    """Nur die ausgewerteten Geometrien in UTM 31N, keine Kontodaten oder Metadaten."""
    pbf = lade(ordner, PBF)
    return {"kueste": kuesten(pbf), **nutzung(pbf)}


def archivieren(ordner):
    objekte = osm_auszug(ordner)
    # Reproduzierbares Standard-WKB mit einem deterministischen Kopf pro Themengruppe.
    with lzma.open(DATEN / ARCHIV, "wb") as out:
        for name, gs in objekte.items():
            wkb = s.to_wkb(s.GeometryCollection(gs), byte_order=1)
            out.write(f"{name} {len(wkb)}\n".encode("ascii"))
            out.write(wkb)


def archiv():
    objekte = {}
    with lzma.open(lade(DATEN, ARCHIV), "rb") as f:
        while zeile := f.readline():
            name, n = zeile.decode("ascii").split()
            objekte[name] = list(s.from_wkb(f.read(int(n))).geoms)
    return objekte


def berechne(ordner, original=False):
    objekte = osm_auszug(ordner) if original else archiv()
    umrisse = zuordnen(objekte.pop("kueste"))
    land = s.MultiPolygon(umrisse)
    s.prepare(land)
    z = gitter()
    an = np.stack([s.area(s.intersection(z, p)) / M**2 for p in umrisse])
    idx = np.argmax(an, axis=0)
    fl = an.sum(axis=0)
    maske = fl >= 0.5
    print(
        "Noppen je Insel",
        [(int(((idx == i) & maske).sum()), round(g.area / 1e6, 3)) for i, g in enumerate(umrisse)],
        flush=True,
    )
    anzahl, mittel, hoch = hoehen(ordner, land)
    if not np.all(anzahl[maske] > 0):
        raise ValueError("Landzelle ohne Höhenmessungen")
    themen = {k: anteile(gs, z) for k, gs in objekte.items()}
    print("Themen", [(k, int((a > 0.3).sum())) for k, a in themen.items()])

    # Werte je Noppe, Prozent der Gesamtzellfläche. Küstenanteil auch für Meerzellen sichern.
    def bild(a):
        return np.where(maske, np.rint(a), 0).astype(int).tolist()

    umriss = [
        [[round((a - X) / M, 3), round((Y - b) / M, 3)] for a, b in g.simplify(20).exterior.coords]
        for g in umrisse
    ]
    haupt = (idx == 0) & maske
    verein = s.union_all(z[haupt])
    iou = verein.intersection(umrisse[0]).area / verein.union(umrisse[0]).area
    meta = {
        "crs": "EPSG:32631",
        "inseln": list(INSELN),
        "west": X,
        "nord": Y,
        "meter": M,
        "breite": B,
        "tiefe": T,
        "flaechen_m2": [round(p.area) for p in umrisse],
        "haupt_noppen": int(haupt.sum()),
        "iou": round(iou, 6),
        "randpunkte": len(umrisse[0].exterior.coords),
        "messpunkte": int(anzahl[maske].sum()),
    }
    print(meta)
    speichere("kueste.json", umriss)
    speichere(
        "osm.json",
        dict(
            meta=meta,
            land=bild(idx + 1),
            anteil=np.rint(fl * 1000).astype(int).tolist(),
            **{k: bild(a * 100) for k, a in themen.items()},
        ),
    )
    speichere(
        "dsm.json",
        {"mittel_dm": bild(mittel * 10), "maximum_dm": bild(hoch * 10), "anzahl": bild(anzahl)},
    )
    speichere("positionen.json", projektion.berechne())


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ordner", type=Path)
    gruppe = parser.add_mutually_exclusive_group()
    gruppe.add_argument("--pbf", action="store_true", help="Direkt aus dem Originalauszug")
    gruppe.add_argument(
        "--archivieren",
        action="store_true",
        help="Nur das lokale WKB-Archiv aus dem Original erzeugen",
    )
    args = parser.parse_args()
    if args.archivieren:
        archivieren(args.ordner)
    else:
        berechne(args.ordner, args.pbf)
