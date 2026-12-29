# Eivissa · Ibiza

**[Die Insel in 3D erkunden](https://open-brick-atlas.github.io/ibiza-skyline/)** · Die Website zeigt den veröffentlichten Stand auf `main`.

*The island of Ibiza at 1:50,000, built from interlocking bricks. Choose **Gelände → 1× real** to compare the unrounded elevation grid with the coastline. The 19 landmarks are enlarged for recognition.*

[Open Brick Atlas](https://github.com/open-brick-atlas) · [Skyline Toolset](https://github.com/open-brick-atlas/skyline-toolset) · [Juist](https://github.com/uwarring82/juist-skyline)

[![Eivissa mit einem dunkelblauen Küstensaum, dem weißen Fliesenschriftzug im Südwesten und dem Leuchtturm im Norden](insel/ibiza.jpg)](https://open-brick-atlas.github.io/ibiza-skyline/)

Die ganze Hauptinsel mit ihren Buchten, den Höhenzügen im Norden und Westen und den Salinen im Süden. 19 vergrößerte Bauwerke und Ensembles dienen der Orientierung. Vor der Küste liegen sa Conillera, Es Vedrà und Tagomago.

Der dunkelblaue Sockel folgt den vier Inseln mit einem vier Noppen breiten Saum. Im Südwesten trägt er den katalanischen Namen **EIVISSA** als Mosaik aus 78 glatten Fliesen.

**108 × 87 Noppen** · 86,4 × 69,6 cm · **3.113 Teile** in 91 Sorten · 21 Lagen · 557 Bauschritte

**Geschätzte Masse 2,89 kg** · **Warenwert 410,92 €** nach [Katalogdaten](insel/daten/kosten.json) vom 29.12.2026. BrickLink-Massen je Form und Preise von LEGO Pick a Brick Deutschland, ohne Versand und Service. Verfügbarkeit und Liefermengen sind offen.

[3D-Modell in LDraw](insel/modell/ibiza.ldr) · [Teilebedarf als CSV](insel/modell/pick-a-brick.csv) · [Bauplan](insel/modell/plan.json) · [Geodaten und Prüfungen](insel/README.md)

| [Prüfung der Verbindungen](insel/VERBUND.md) | Teile | Kritische Einzelkontakte | Größte abtrennbare Gruppe |
|---|---:|---:|---:|
| Sockel allein | 474 | 29 | 1 Teil |
| Sockel, Gelände und alle Bauwerke | 3.113 | 573 | 3 Teile |

Eine einzelne Noppe ist hier kritisch, wenn ihr Ausfall eine Gruppe vom restlichen Modell trennt. Von den 573 Kontakten halten 556 jeweils ein Teil. Der Sockel überbrückt alle 1.788 unteren Fugenabschnitte. In Schritt 2 verbindet eine 6 × 6-Platte bereits die ersten beiden Grundplatten.

## Vom Gelände zum einzelnen Bauwerk

Nach Sockel, Schriftzug und Relief folgen ab Schritt 369 die [19 Bauabschnitte](insel/README.md#bauwerke-und-standorte). Öffne einen Ort und wähle **Einzeln ansehen**, um die Miniatur zu drehen. Mit **Bauabschnitt starten** springst du zu ihrer ersten Lage auf der Insel.

- **Dalt Vila** wächst in 18 Schritten von den Bastionen über die weißen Häuser bis zum Glockenturm der Kathedrale. Direkt westlich liegen die Grabschächte des **Puig des Molins**. In **sa Caleta** bleiben die Grundrisse der phönizischen Siedlung offen.
- **Sant Josep** zeigt drei dunkle Bögen, die gelbe Sonnenuhr und den weißen Glockengiebel. Im Inselinneren führt eine schmale Gasse zwischen den Bauernhäusern und Türmen von **Balàfia** hindurch.
- **Sieben Küstenwachtürme** und **vier Leuchttürme** markieren die Küste. In der Nähe von Portinatx läuft ein schwarzes Band um den weißen Far des Moscarter. Gegenüber der Torre d’en Valls steht der Far de Tagomago auf einer eigenen kleinen Insel.

## Die Insel erkunden

Die [3D-Ansicht](https://open-brick-atlas.github.io/ibiza-skyline/) lässt sich ohne Anmeldung direkt im Browser öffnen. Auf dem Smartphone kannst du die Insel mit einem Finger drehen und mit zwei Fingern zoomen oder verschieben.

Die öffentliche Seite folgt dem Stand auf `main`. Für eine Vorschau eines anderen Branches wähle den zugehörigen Workflow-Lauf. Das [CI-Artefakt Ibiza-Skyline](https://github.com/open-brick-atlas/ibiza-skyline/actions/workflows/modell.yml) enthält nach einem erfolgreichen Lauf die eigenständige Datei `Ibiza-Skyline.html`. Zum Herunterladen über GitHub Actions ist eine Anmeldung erforderlich. Die entpackte HTML-Datei läuft offline.

- **Gelände** blendet die Miniaturen aus. Wähle **1× real** und tippe auf die Insel, um die Höhe der Rasterzelle mit der Bauhöhe zu vergleichen. **5× Höhe** verstärkt die Höhen nur in dieser Ansicht.
- **Küstenlinie** legt den vereinfachten OSM-Umriss über die Draufsicht. Heranzoomen zeigt, welche Buchten auf dem Raster erhalten bleiben.
- **Orte entdecken** zeigt die Lage, Merkmale und Bauschritte der einzelnen Orte.
- **Bauschritte und Teile** zeigt bis zu 16 neue Teile pro Schritt in Farbe. Die Liste nennt Elementnummern und Einbaupositionen. Ein Klick springt zum gewählten Teil.
- **Verbindungen prüfen** zeigt Sockel und Gesamtmodell getrennt. Wähle die Mindestgröße der abtrennbaren Gruppe und springe zu den zugehörigen Schritten.
- **Modell & Quellen** bietet LDraw-Modell, CSV, zwei gerenderte Ansichten und die Quellen zu den Bauwerken.

![Die Kathedrale mit rotem Dach, Bastionen und weiße Häuser von Dalt Vila an der Küste](insel/dalt-vila.jpg)

## Was der Maßstab leistet

Küstenlinie und Relief haben den Maßstab **1 ∶ 50.000**. Ein Noppenabstand von 8 mm steht für 400 m, eine Plattenhöhe von 3,2 mm für 160 m. Das tiefste Land liegt auf derselben Höhe wie der Wassersaum. So entsteht am Strand keine künstliche Stufe.

Die [Geländeansicht](insel/README.md#relief-und-rundung) verwendet die Höhen der 400-m-Zellen vor der Rundung. Das Baurelief hat vier Stufen bei 0, 160, 320 und 480 m. Die Rundung verändert die Höhe einer Landzelle um höchstens 80 m. Die beiden [Gipfel](insel/daten/gipfel.json) sa Talaia (475 m) und Es Vedrà (382 m) liegen damit bei drei und zwei Platten über dem Wasser. Die Fundamente der vergrößerten Bauwerke gleichen das Gelände unter den Gebäuden zusätzlich aus.

Die Hauptinsel belegt 3.551 Noppen. Ihr Raster und das Küstenpolygon erreichen eine Schnittfläche von 97,35 % ihrer Vereinigungsfläche. Schmale Landzungen, kleine Buchten und winzige Inseln gehen teils verloren. Die Bauwerke zeigen ausgewählte Merkmale an den zugehörigen Standorten und haben eigene Proportionen.

**Stand des Entwurfs.** Die Geometrie, der gemeinsame Noppenverbund und der rechnerische Bedarf sind geprüft. Der Probebau und der Abgleich der Elementnummern mit einem tatsächlich verfügbaren Warenkorb stehen aus. Einige Randstücke hängen an einer einzigen Noppe. Auf einer ebenen, festen Unterlage bauen und beim Transport flächig unterstützen.

## Selbst erzeugen

Vom Projektstamm mit Python 3.12 oder 3.13 ausführen. Die zweite Zeile stellt dieselbe Version des externen Werkzeugs wie in der CI ein. Bei vorhandenem Checkout den ersten Befehl überspringen und vor dem Versionswechsel eigene Änderungen sichern.

```sh
git clone https://github.com/open-brick-atlas/skyline-toolset.git ../skyline-toolset
git -C ../skyline-toolset checkout --detach "$(awk '/^ +ref:/ {print $2; exit}' .github/workflows/modell.yml)"
python3 -m unittest discover -s insel -v
python3 insel/bauen.py ausgabe/insel
```

Der Zielordner muss neu sein. Die Geodaten sind auf das Noppenraster verdichtet und liegen im Repository. Für diesen Schritt sind keine weiteren Downloads nötig. Die ältere [16-Teile-Skizze](skizze/SKIZZE.md) bleibt als kleiner Testfall unter `skizze/` erhalten. Nur die Dateien in `insel/modell/` gehören zum Gesamtmodell.

## Quellen und Nutzung

Küste und Landnutzung © [OpenStreetMap-Mitwirkende](https://www.openstreetmap.org/copyright), ODbL 1.0, via [Geofabrik](https://download.geofabrik.de/europe/spain/islas-baleares.html). Höhen und Wasserflächen aus [Copernicus GLO-30](https://copernicus-dem-30m.s3.amazonaws.com/readme.html).

produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

Programmcode unter [MIT](LICENSE), eigene Texte und Entwurfsbeiträge unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Datenquellen und Bedingungen je Datei](LICENSES.md) bleiben gesondert ausgewiesen. LEGO® ist eine Marke der LEGO Gruppe. Dieses unabhängige Projekt wird von ihr weder gesponsert noch autorisiert oder unterstützt.
