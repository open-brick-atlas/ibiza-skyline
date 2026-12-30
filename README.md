# Eivissa · Ibiza

**[Die drei Bauhöhen vergleichen](https://open-brick-atlas.github.io/ibiza-skyline/)**

*Explore Ibiza at 1:50,000 in plan view. Select 1×, 2.5× or 5× terrain height for a different build, parts list and stability report. All 19 landmarks are enlarged for recognition.*

[Open Brick Atlas](https://github.com/open-brick-atlas) · [Skyline Toolset](https://github.com/open-brick-atlas/skyline-toolset) · [Juist](https://github.com/uwarring82/juist-skyline)

[![Eivissa mit einem dunkelblauen Küstensaum, dem weißen Fliesenschriftzug im Südwesten und dem Leuchtturm im Norden](insel/ibiza.jpg)](https://open-brick-atlas.github.io/ibiza-skyline/)

Die ganze Hauptinsel mit ihren Buchten, dem gerasterten Relief und den Salinen im Süden. 19 vergrößerte Bauwerke und Ensembles dienen der Orientierung. Vor der Küste liegen sa Conillera, Es Vedrà und Tagomago.

Der dunkelblaue Sockel folgt den vier Inseln mit einem vier Noppen breiten Saum. Im Südwesten trägt er den katalanischen Namen **EIVISSA** als Mosaik aus 78 glatten Fliesen.

## Drei Baupläne für dieselbe Insel

Der gemeinsame Umriss misst **108 × 87 Noppen** (86,4 × 69,6 cm). Mit dem Höhenfaktor ändern sich das gebaute Relief, die Fundamente und der Teilebedarf. Für alle drei Varianten gelten dieselben geografischen Bezugspunkte und dasselbe Wasserband.

| 3D-Modell | Höhe je Platte | sa Talaia / Es Vedrà in Platten | Teile | Bauhilfe | Masse | Warenwert | [Einzelkontakte](insel/VERBUND.md) / max. abtrennbar |
|---|---:|---:|---:|---|---:|---:|---:|
| [1×](https://open-brick-atlas.github.io/ibiza-skyline/modell/1x/) | 160 m | 3 / 2 | 3.113 | [557 Schritte](https://open-brick-atlas.github.io/ibiza-skyline/bauhilfe/1x/) | 2,89 kg | 410,92 € | 573 / 3 |
| [2,5×](https://open-brick-atlas.github.io/ibiza-skyline/modell/2-5x/) | 64 m | 7 / 6 | 3.846 | [603 Schritte](https://open-brick-atlas.github.io/ibiza-skyline/bauhilfe/2-5x/) | 3,58 kg | 509,87 € | 865 / 4 |
| [5×](https://open-brick-atlas.github.io/ibiza-skyline/modell/5x/) | 32 m | 15 / 12 | 4.671 | [660 Schritte](https://open-brick-atlas.github.io/ibiza-skyline/bauhilfe/5x/) | 4,61 kg | 642,70 € | 987 / 9 |

Im **3D-Modell** enthält „Modell & Quellen“ die zur gewählten Höhe passenden Downloads. Die **Bauhilfe** bündelt aufeinanderfolgende Schritte auf 394, 440 bzw. 496 Seiten. Die Schrittfolge bleibt erhalten. Der Vergleich öffnet zunächst 1× neben 2,5×.

[Katalogdaten](insel/daten/kosten.json) vom 29.12.2026 mit Massen je Form von BrickLink und Preisen von LEGO Pick a Brick Deutschland, ohne Versand und Service. Verfügbarkeit und Liefermengen sind offen. Bei 1× wurde die Plattenwahl zusätzlich lagenweise optimiert. Die Differenzen im Materialbedarf enthalten auch diesen Effekt.

Eine einzelne Noppe ist kritisch, wenn ihr Ausfall Teile vom übrigen Modell trennt. Der gemeinsame Sockel überbrückt alle 1.788 unteren Fugenabschnitte. Der erhöhte Felsen [Es Vedrà bei 5×](https://open-brick-atlas.github.io/ibiza-skyline/bauhilfe/5x/#schritt-398) trägt an seiner schwächsten Stelle neun Teile auf einem Einzelkontakt.

[Referenzplan 1×](insel/modell/plan.json) · [LDraw 1×](insel/modell/ibiza.ldr) · [Teile 1×](insel/modell/pick-a-brick.csv) · [Geodaten und Prüfungen](insel/README.md)

## Vom Gelände zum einzelnen Bauwerk

Nach Sockel, Schriftzug und Relief folgen bei 1× ab Schritt 369 die [19 Bauabschnitte](insel/README.md#bauwerke-und-standorte). Öffne einen Ort und wähle **Einzeln ansehen**, um die Miniatur zu drehen. Mit **Bauabschnitt starten** springst du zu ihrer ersten Lage auf der Insel.

- **Dalt Vila** wächst in 18 Schritten von den Bastionen über die weißen Häuser bis zum Glockenturm der Kathedrale. Direkt westlich liegen die Grabschächte des **Puig des Molins**. In **sa Caleta** bleiben die Grundrisse der phönizischen Siedlung offen.
- **Sant Josep** zeigt drei dunkle Bögen, die gelbe Sonnenuhr und den weißen Glockengiebel. Im Inselinneren führt eine schmale Gasse zwischen den Bauernhäusern und Türmen von **Balàfia** hindurch.
- **Sieben Küstenwachtürme** und **vier Leuchttürme** markieren die Küste. In der Nähe von Portinatx läuft ein schwarzes Band um den weißen Far des Moscarter. Gegenüber der Torre d’en Valls steht der Far de Tagomago auf einer eigenen kleinen Insel.

## Die Insel erkunden

Der [Höhenvergleich](https://open-brick-atlas.github.io/ibiza-skyline/) lässt sich ohne Anmeldung direkt im Browser öffnen. Auf dem Smartphone kannst du die Insel mit einem Finger drehen und mit zwei Fingern zoomen oder verschieben.

Die öffentliche Seite folgt dem Stand auf `main`. Für eine Vorschau eines anderen Branches wähle den zugehörigen Workflow-Lauf. Das [CI-Artefakt Ibiza-Skyline](https://github.com/open-brick-atlas/ibiza-skyline/actions/workflows/modell.yml) enthält nach einem erfolgreichen Lauf die eigenständige 1×-Datei `Ibiza-Skyline.html` und alle drei Modelle unter `_site/modell/`. Zum Herunterladen über GitHub Actions ist eine Anmeldung erforderlich. Die entpackte HTML-Datei läuft offline.

- **Gelände** blendet die Miniaturen aus. Tippe auf die Insel, um die Höhe der Rasterzelle mit der Bauhöhe zu vergleichen. In den beiden überhöhten Modellen stellt **1× real** das ungerundete Gelände vorübergehend mit gleichem Maßstab auf allen Achsen dar.
- **Küstenlinie** legt den vereinfachten OSM-Umriss über die Draufsicht. Heranzoomen zeigt, welche Buchten auf dem Raster erhalten bleiben.
- **Orte entdecken** zeigt die Lage, Merkmale und Bauschritte der einzelnen Orte.
- **Bauschritte und Teile** zeigt bis zu 16 neue Teile pro Schritt in Farbe. Die Liste nennt Elementnummern und Einbaupositionen. Ein Klick springt zum gewählten Teil.
- **Verbindungen prüfen** zeigt Sockel und Gesamtmodell getrennt. Wähle die Mindestgröße der abtrennbaren Gruppe und springe zu den zugehörigen Schritten.
- **Modell & Quellen** bietet LDraw-Modell, CSV, zwei Vergleichsbilder und die Quellen zu den Bauwerken.

![Die Kathedrale mit rotem Dach, Bastionen und weiße Häuser von Dalt Vila an der Küste](insel/dalt-vila.jpg)

## Was der Maßstab leistet

Im Referenzmodell 1× haben Küstenlinie und Relief den Maßstab **1 ∶ 50.000**. Ein Noppenabstand von 8 mm steht für 400 m, eine Plattenhöhe von 3,2 mm für 160 m. Das tiefste Land liegt auf derselben Höhe wie der Wassersaum. So entsteht am Strand keine künstliche Stufe.

Die [Geländeansicht](insel/README.md#relief-und-rundung) verwendet die Höhen der 400-m-Zellen vor der Rundung. Bei 1× hat das Baurelief vier Stufen bei 0, 160, 320 und 480 m. Die Rundung verändert die Höhe einer Landzelle um höchstens 80 m. Die beiden [Gipfel](insel/daten/gipfel.json) sa Talaia (475 m) und Es Vedrà (382 m) liegen damit bei drei und zwei Platten über dem Wasser. Die Fundamente der vergrößerten Bauwerke gleichen das Gelände unter den Gebäuden zusätzlich aus.

Die Hauptinsel belegt 3.551 Noppen. Ihr Raster und das Küstenpolygon erreichen eine Schnittfläche von 97,35 % ihrer Vereinigungsfläche. Schmale Landzungen, kleine Buchten und winzige Inseln gehen teils verloren. Die Bauwerke zeigen ausgewählte Merkmale an den zugehörigen Standorten und haben eigene Proportionen.

**Stand des Entwurfs.** Die Geometrie, der gemeinsame Noppenverbund und der rechnerische Bedarf sind geprüft. Der Probebau und der Abgleich der Elementnummern mit einem tatsächlich verfügbaren Warenkorb stehen aus. Einige Randstücke hängen an einer einzigen Noppe. Auf einer ebenen, festen Unterlage bauen und beim Transport flächig unterstützen.

## Selbst erzeugen

Vom Projektstamm mit Python 3.12 oder 3.13 ausführen. Die zweite Zeile stellt dieselbe Version des externen Werkzeugs wie in der CI ein. Bei vorhandenem Checkout den ersten Befehl überspringen und vor dem Versionswechsel eigene Änderungen sichern.

```sh
git clone https://github.com/open-brick-atlas/skyline-toolset.git ../skyline-toolset
git -C ../skyline-toolset checkout --detach "$(awk '/^ +ref:/ {print $2; exit}' .github/workflows/modell.yml)"
python3 -m unittest discover -s insel -v
python3 insel/varianten.py ausgabe/website
bash insel/pruefen.sh ausgabe/website
```

Für das Biegemodell in der Prüfung vorher `python3 -m pip install "../skyline-toolset[mechanik]"` ausführen. Der Zielordner muss neu sein. Die Geodaten sind auf das Noppenraster verdichtet und liegen im Repository. Für diesen Schritt sind keine weiteren Downloads nötig. Die ältere [16-Teile-Skizze](skizze/SKIZZE.md) bleibt als kleiner Testfall unter `skizze/` erhalten. Die eingecheckten Dateien in `insel/modell/` gehören zur 1×-Referenz. Alle Modelle lassen sich auch einzeln mit `python3 insel/bauen.py ausgabe/insel --variante 5x` erzeugen. Zulässig sind `1x`, `2-5x` und `5x`.

## Quellen und Nutzung

Küste und Landnutzung © [OpenStreetMap-Mitwirkende](https://www.openstreetmap.org/copyright), ODbL 1.0, via [Geofabrik](https://download.geofabrik.de/europe/spain/islas-baleares.html). Höhen und Wasserflächen aus [Copernicus GLO-30](https://copernicus-dem-30m.s3.amazonaws.com/readme.html).

produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

Programmcode unter [MIT](LICENSE), eigene Texte und Entwurfsbeiträge unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Datenquellen und Bedingungen je Datei](LICENSES.md) bleiben gesondert ausgewiesen. LEGO® ist eine Marke der LEGO Gruppe. Dieses unabhängige Projekt wird von ihr weder gesponsert noch autorisiert oder unterstützt.
