# Ibiza · Eivissa

[Open Brick Atlas](https://github.com/open-brick-atlas) · [Skyline Toolset](https://github.com/open-brick-atlas/skyline-toolset) · [Juist](https://github.com/uwarring82/juist-skyline)

![Das Gesamtmodell von Südosten mit den Bergen im Südwesten, der Bucht von Sant Antoni und dem Leuchtturm im Norden](insel/ibiza.jpg)

Die ganze Hauptinsel mit ihren Buchten, den Höhenzügen im Norden und Westen und den Salinen im Süden. Neun vergrößerte Bauwerke dienen der Orientierung. Vor der Küste liegen sa Conillera, Es Vedrà und Tagomago.

**112 × 88 Noppen** · 89,6 × 70,4 cm · **3.567 Platten** in 64 Sorten · 19 Lagen · 233 Bauschritte

[3D-Modell in LDraw](insel/modell/ibiza.ldr) · [Teilebedarf als CSV](insel/modell/pick-a-brick.csv) · [Bauplan](insel/modell/plan.json) · [Geodaten und Prüfungen](insel/README.md)

## Die Insel erkunden

Das [CI-Artefakt Ibiza-Skyline](https://github.com/open-brick-atlas/ibiza-skyline/actions/workflows/modell.yml?query=branch%3Afeature%2Finselrelief) enthält nach einem erfolgreichen Lauf die eigenständige Datei `Ibiza-Skyline.html`. Zum Herunterladen über GitHub Actions ist eine Anmeldung erforderlich. Die entpackte HTML-Datei läuft offline.

- **Küstenlinie** legt den vereinfachten OSM-Umriss über die Draufsicht. Heranzoomen zeigt, welche Buchten auf dem Raster erhalten bleiben.
- **Orte entdecken** führt zur Kathedrale und den Bastionen von Dalt Vila, zum Far des Moscarter und sieben weiteren Bauwerken.
- **Bauschritte und Teile** zeigt bis zu 16 neue Platten pro Schritt in Farbe. Die Liste nennt Elementnummern und Einbaupositionen. Ein Klick springt zur gewählten Platte.
- **Modell & Quellen** bietet LDraw-Modell, CSV und die Quellen zu den Bauwerken.

![Die Salinen und der Torre de ses Portes im Vordergrund, dahinter die Kathedrale und die Stadtmauer von Dalt Vila](insel/dalt-vila.jpg)

## Was der Maßstab leistet

Eine Noppe steht für 400 m in beiden horizontalen Richtungen. Die Hauptinsel belegt 3.551 Noppen. Ihr Raster und das Küstenpolygon erreichen eine Schnittfläche von 97,35 % ihrer Vereinigungsfläche. Schmale Landzungen, kleine Buchten und winzige Inseln gehen teils verloren. Höhen sind fünffach überhöht. Die Bauwerke zeigen ausgewählte Merkmale an den zugehörigen Standorten und haben eigene Proportionen.

**Stand des Entwurfs.** Die Geometrie, der gemeinsame Noppenverbund und der rechnerische Bedarf sind geprüft. Der Probebau und der Abgleich der Elementnummern mit einem tatsächlich verfügbaren Warenkorb stehen aus. Die Grundfläche ist groß. Auf einer ebenen, festen Unterlage bauen und beim Transport flächig unterstützen.

## Selbst erzeugen

Vom Projektstamm mit Python 3.12 ausführen. Die zweite Zeile stellt dieselbe Version des externen Werkzeugs wie in der CI ein. Bei vorhandenem Checkout den ersten Befehl überspringen und vor dem Versionswechsel eigene Änderungen sichern.

```sh
git clone https://github.com/open-brick-atlas/skyline-toolset.git ../skyline-toolset
git -C ../skyline-toolset checkout --detach "$(awk '/^ +ref:/ {print $2; exit}' .github/workflows/modell.yml)"
python3 -m unittest discover -s insel -v
python3 insel/bauen.py ausgabe/insel
```

Der Zielordner muss neu sein. Die Geodaten sind auf das Noppenraster verdichtet und liegen im Repository. Für diesen Schritt sind keine weiteren Downloads nötig. Die ältere [16-Teile-Skizze](SKIZZE.md) bleibt als kleiner Testfall unter `modell/` erhalten. Nur die Dateien in `insel/modell/` gehören zum Gesamtmodell.

## Quellen und Nutzung

Küste und Landnutzung © [OpenStreetMap-Mitwirkende](https://www.openstreetmap.org/copyright), ODbL 1.0, via [Geofabrik](https://download.geofabrik.de/europe/spain/islas-baleares.html). Höhen und Wasserflächen aus [Copernicus GLO-30](https://copernicus-dem-30m.s3.amazonaws.com/readme.html).

produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

Programmcode unter [MIT](LICENSE), eigene Texte und Entwurfsbeiträge unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Datenquellen und Bedingungen](insel/README.md) bleiben gesondert ausgewiesen. LEGO® ist eine Marke der LEGO Gruppe. Dieses unabhängige Projekt wird von ihr weder gesponsert noch autorisiert oder unterstützt.
