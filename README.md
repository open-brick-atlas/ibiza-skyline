# Eivissa · Ibiza

**[Die Insel in 3D erkunden](https://open-brick-atlas.github.io/ibiza-skyline/)**

[Open Brick Atlas](https://github.com/open-brick-atlas) · [Skyline Toolset](https://github.com/open-brick-atlas/skyline-toolset) · [Juist](https://github.com/uwarring82/juist-skyline)

[![Eivissa mit einem dunkelblauen Küstensaum, dem weißen Fliesenschriftzug im Südwesten und dem Leuchtturm im Norden](insel/ibiza.jpg)](https://open-brick-atlas.github.io/ibiza-skyline/)

Die ganze Hauptinsel mit ihren Buchten, den Höhenzügen im Norden und Westen und den Salinen im Süden. 19 vergrößerte Bauwerke und Ensembles dienen der Orientierung. Vor der Küste liegen sa Conillera, Es Vedrà und Tagomago.

Der dunkelblaue Sockel folgt den vier Inseln mit einem vier Noppen breiten Saum. Im Südwesten trägt er den katalanischen Namen **EIVISSA** als Mosaik aus 78 glatten Fliesen.

**108 × 87 Noppen** · 86,4 × 69,6 cm · **4.297 Teile** in 82 Sorten · 24 Lagen · 436 Bauschritte

[3D-Modell in LDraw](insel/modell/ibiza.ldr) · [Teilebedarf als CSV](insel/modell/pick-a-brick.csv) · [Bauplan](insel/modell/plan.json) · [Geodaten und Prüfungen](insel/README.md)

[Sockelvergleich und Biegemodell](insel/VERBUND.md) · 474 Sockelplatten · 1.788 von 1.788 unteren Fugenabschnitten überbrückt

## Vom Gelände zum einzelnen Bauwerk

Nach Sockel, Schriftzug und Relief folgen ab Schritt 241 die [19 Bauabschnitte](insel/README.md#bauwerke-und-standorte). Öffne einen Ort und wähle **Einzeln ansehen**, um die Miniatur zu drehen. Mit **Bauabschnitt starten** springst du zu ihrer ersten Lage auf der Insel.

- **Dalt Vila** wächst in 18 Schritten von den Bastionen über die weißen Häuser bis zum Glockenturm der Kathedrale. Direkt westlich liegen die Grabschächte des **Puig des Molins**. In **sa Caleta** bleiben die Grundrisse der phönizischen Siedlung offen.
- **Sant Josep** zeigt drei dunkle Bögen, die gelbe Sonnenuhr und den weißen Glockengiebel. Im Inselinneren führt eine schmale Gasse zwischen den Bauernhäusern und Türmen von **Balàfia** hindurch.
- **Sieben Küstenwachtürme** und **vier Leuchttürme** markieren die Küste. In der Nähe von Portinatx läuft ein schwarzes Band um den weißen Far des Moscarter. Gegenüber der Torre d’en Valls steht der Far de Tagomago auf einer eigenen kleinen Insel.

## Die Insel erkunden

Die [3D-Ansicht](https://open-brick-atlas.github.io/ibiza-skyline/) lässt sich ohne Anmeldung direkt im Browser öffnen. Auf dem Smartphone kannst du die Insel mit einem Finger drehen und mit zwei Fingern zoomen oder verschieben.

Die öffentliche Seite folgt dem Stand auf `main`. Für eine Vorschau eines anderen Branches wähle den zugehörigen Workflow-Lauf. Das [CI-Artefakt Ibiza-Skyline](https://github.com/open-brick-atlas/ibiza-skyline/actions/workflows/modell.yml) enthält nach einem erfolgreichen Lauf die eigenständige Datei `Ibiza-Skyline.html`. Zum Herunterladen über GitHub Actions ist eine Anmeldung erforderlich. Die entpackte HTML-Datei läuft offline.

- **Küstenlinie** legt den vereinfachten OSM-Umriss über die Draufsicht. Heranzoomen zeigt, welche Buchten auf dem Raster erhalten bleiben.
- **Orte entdecken** zeigt die Lage, Merkmale und Bauschritte der einzelnen Orte.
- **Bauschritte und Teile** zeigt bis zu 16 neue Teile pro Schritt in Farbe. Die Liste nennt Elementnummern und Einbaupositionen. Ein Klick springt zum gewählten Teil.
- **Sockel prüfen** zeigt die Fugen beider Lagen und führt zu den 29 kritischen Noppen mit den zugehörigen Bauschritten.
- **Modell & Quellen** bietet LDraw-Modell, CSV, zwei gerenderte Ansichten und die Quellen zu den Bauwerken.

![Die Kathedrale mit rotem Dach, Bastionen und weiße Häuser von Dalt Vila an der Küste](insel/dalt-vila.jpg)

## Was der Maßstab leistet

Eine Noppe steht für 400 m in beiden horizontalen Richtungen. Die Hauptinsel belegt 3.551 Noppen. Ihr Raster und das Küstenpolygon erreichen eine Schnittfläche von 97,35 % ihrer Vereinigungsfläche. Schmale Landzungen, kleine Buchten und winzige Inseln gehen teils verloren. Höhen sind fünffach überhöht. Die Bauwerke zeigen ausgewählte Merkmale an den zugehörigen Standorten und haben eigene Proportionen.

**Stand des Entwurfs.** Die Geometrie, der gemeinsame Noppenverbund und der rechnerische Bedarf sind geprüft. Der Probebau und der Abgleich der Elementnummern mit einem tatsächlich verfügbaren Warenkorb stehen aus. Einige Randstücke hängen an einer einzigen Noppe. Auf einer ebenen, festen Unterlage bauen und beim Transport flächig unterstützen.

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
