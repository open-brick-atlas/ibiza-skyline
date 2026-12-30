# Eivissa · Ibiza

**[Eivissa entdecken](https://open-brick-atlas.github.io/ibiza-skyline/)** · [3D-Modell](https://open-brick-atlas.github.io/ibiza-skyline/modell/1x/) · [Bauhilfe](https://open-brick-atlas.github.io/ibiza-skyline/bauhilfe/1x/) · [Teileliste](insel/modell/pick-a-brick.csv)

*Explore Ibiza at 1:50,000 on all three axes. The coastline and terrain share one scale. All 19 landmarks are enlarged for recognition.*

[Open Brick Atlas](https://github.com/open-brick-atlas) · [Skyline Toolset](https://github.com/open-brick-atlas/skyline-toolset) · [Juist](https://github.com/uwarring82/juist-skyline) · [Metro Vancouver](https://github.com/open-brick-atlas/vancouver-skyline)

[![Eivissa mit dunkelblauem Küstensaum und weißem Schriftzug im Südwesten](insel/bilder/1x-insel.jpg)](https://open-brick-atlas.github.io/ibiza-skyline/modell/1x/)

Die ganze Hauptinsel mit ihren Buchten, dem gerasterten Relief und den Salinen im Süden. 19 vergrößerte Bauwerke und Ensembles dienen der Orientierung. Vor der Küste liegen sa Conillera, Es Vedrà und Tagomago.

Der dunkelblaue Sockel folgt den vier Inseln mit einem vier Noppen breiten Saum. Im Südwesten trägt er den katalanischen Namen **EIVISSA** als Mosaik aus 78 glatten Fliesen.

## Der Bauplan im Maßstab 1 ∶ 50.000

Die Insel misst mit Wassersaum **108 × 87 Noppen** (86,4 × 69,6 cm). Küste und Gelände haben denselben Maßstab. Bei Höhenfaktor 1× entspricht eine 8 mm breite Noppe 400 m, eine 3,2 mm hohe Platte 160 m. So ragt sa Talaia drei Platten und Es Vedrà zwei Platten über das Wasser.

| Bauplan | Umfang |
|---|---:|
| [Teile und Sorten](insel/modell/pick-a-brick.csv) | 3.113 Teile in 91 Sorten |
| [Bauhilfe](https://open-brick-atlas.github.io/ibiza-skyline/bauhilfe/1x/) | 557 Schritte auf 394 Seiten |
| Geschätzte Masse | 2,89 kg |
| Geschätzter Warenwert | 410,92 € |
| [Kritische Einzelkontakte](insel/VERBUND.md) | 573, jeweils höchstens 3 Teile |

Die [Katalogdaten](insel/daten/kosten.json) vom 29.12.2026 enthalten Massen je Form von BrickLink und Preise von LEGO Pick a Brick Deutschland ohne Versand und Service. Verfügbarkeit und Liefermengen sind offen.

Eine einzelne Noppe ist kritisch, wenn ihr Ausfall Teile vom übrigen Modell trennt. Der Sockel überbrückt alle 1.788 unteren Fugenabschnitte. Im Gesamtmodell halten sechs einzelne Noppen jeweils eine Gruppe von drei Teilen. Die [Bauhilfe](https://open-brick-atlas.github.io/ibiza-skyline/bauhilfe/1x/#risiko) zeigt eine dieser Stellen.

[Bauplan als JSON](insel/modell/plan.json) · [LDraw](insel/modell/ibiza.ldr) · [Teile als CSV](insel/modell/pick-a-brick.csv) · [Geodaten und Prüfungen](insel/README.md)

**Frühere Baupläne.** Die Studie zu den Höhenfaktoren 1×, 2,5× und 5× ist im [Projektstand 2e28aeb](https://github.com/open-brick-atlas/ibiza-skyline/tree/2e28aeb967c5eed8ea95ee5ba8654bae76360a0b) erhalten. Wer bereits mit einem überhöhten Modell begonnen hat, benötigt die zugehörigen Teilelisten und Bauschritte dieses Stands. Die bisherigen Links der überhöhten Modelle führen zu einem Archivhinweis.

## Vom Gelände zum einzelnen Bauwerk

Nach Sockel, Schriftzug und Relief folgen ab Schritt 369 die [19 Bauabschnitte](insel/README.md#bauwerke-und-standorte). Öffne einen Ort und wähle **Einzeln ansehen**, um die Miniatur zu drehen. Mit **Bauabschnitt starten** springst du zu ihrer ersten Lage auf der Insel.

- **Dalt Vila** wächst in 18 Schritten von den Bastionen über die weißen Häuser bis zum Glockenturm der Kathedrale. Direkt westlich liegen die Grabschächte des **Puig des Molins**. In **sa Caleta** bleiben die Grundrisse der phönizischen Siedlung offen.
- **Sant Josep** zeigt drei dunkle Bögen, die gelbe Sonnenuhr und den weißen Glockengiebel. Im Inselinneren führt eine schmale Gasse zwischen den Bauernhäusern und Türmen von **Balàfia** hindurch.
- **Sieben Küstenwachtürme** und **vier Leuchttürme** markieren die Küste. In der Nähe von Portinatx läuft ein schwarzes Band um den weißen Far des Moscarter. Gegenüber der Torre d’en Valls steht der Far de Tagomago auf einer eigenen kleinen Insel.

## Die Insel erkunden

Von der [Übersicht](https://open-brick-atlas.github.io/ibiza-skyline/) erreichst du das 3D-Modell, die Bauhilfe und die Dateien ohne Anmeldung. Auf dem Smartphone kannst du die Insel mit einem Finger drehen und mit zwei Fingern zoomen oder verschieben.

Die öffentliche Seite folgt dem Stand auf `main`. Für eine Vorschau eines anderen Branches wähle den zugehörigen Workflow-Lauf. Das [CI-Artefakt Ibiza-Skyline](https://github.com/open-brick-atlas/ibiza-skyline/actions/workflows/modell.yml) enthält nach einem erfolgreichen Lauf die eigenständige 1×-Datei `Ibiza-Skyline.html` und die geprüfte Website unter `_site/`. Zum Herunterladen über GitHub Actions ist eine Anmeldung erforderlich. Die entpackte HTML-Datei läuft offline.

- **Gelände** blendet die Miniaturen aus. Tippe auf die Insel, um die Höhe der Rasterzelle mit der Bauhöhe zu vergleichen. Die Proportionen des Geländes bleiben beim Wechsel zwischen Modell und Geländeansicht erhalten, abgesehen von der Rundung und dem Höhenausgleich unter den Bauwerken.
- **Küstenlinie** legt den vereinfachten OSM-Umriss über die Draufsicht. Heranzoomen zeigt, welche Buchten auf dem Raster erhalten bleiben.
- **Orte entdecken** zeigt die Lage, Merkmale und Bauschritte der einzelnen Orte.
- **Bauschritte und Teile** zeigt bis zu 16 neue Teile pro Schritt in Farbe. Die Liste nennt Elementnummern und Einbaupositionen. Ein Klick springt zum gewählten Teil.
- **Verbindungen prüfen** zeigt Sockel und Gesamtmodell getrennt. Wähle die Mindestgröße der abtrennbaren Gruppe und springe zu den zugehörigen Schritten.
- **Modell & Quellen** bietet LDraw-Modell, CSV, die Ansichten der ganzen Insel und des Südwestens und die Quellen zu den Bauwerken.

![Die Kathedrale mit rotem Dach, Bastionen und weiße Häuser von Dalt Vila an der Küste](insel/dalt-vila.jpg)

## Was der Maßstab leistet

Das tiefste Land liegt auf derselben Höhe wie der Wassersaum. So entsteht am Strand keine künstliche Stufe.

Die [Geländeansicht](insel/README.md#relief-und-rundung) verwendet die Höhen der 400-m-Zellen vor der Rundung. Das Baurelief hat vier Stufen bei 0, 160, 320 und 480 m. Die Rundung verändert die Höhe einer Landzelle um höchstens 80 m. Die beiden [Gipfel](insel/daten/gipfel.json) sa Talaia (475 m) und Es Vedrà (382 m) liegen damit bei drei und zwei Platten über dem Wasser. Die Fundamente der vergrößerten Bauwerke gleichen das Gelände unter den Gebäuden zusätzlich aus.

Die Hauptinsel belegt 3.551 Noppen. Ihr Raster und das Küstenpolygon erreichen eine Schnittfläche von 97,35 % ihrer Vereinigungsfläche. Schmale Landzungen, kleine Buchten und winzige Inseln gehen teils verloren. Die Bauwerke zeigen ausgewählte Merkmale an den zugehörigen Standorten und haben eigene Proportionen.

**Stand des Entwurfs.** Die Geometrie, der Noppenverbund und der rechnerische Bedarf sind geprüft. Der Probebau und der Abgleich der Elementnummern mit einem tatsächlich verfügbaren Warenkorb stehen aus. Einige Randstücke hängen an einer einzigen Noppe. Auf einer ebenen, festen Unterlage bauen und beim Transport flächig unterstützen.

## Selbst erzeugen

Vom Projektstamm mit Python 3.12 oder 3.13 ausführen. Die zweite Zeile stellt dieselbe Version des externen Werkzeugs wie in der CI ein. Bei vorhandenem Checkout den ersten Befehl überspringen und vor dem Versionswechsel eigene Änderungen sichern.

```sh
git clone https://github.com/open-brick-atlas/skyline-toolset.git ../skyline-toolset
git -C ../skyline-toolset checkout --detach "$(awk '/^ +ref:/ {print $2; exit}' .github/workflows/modell.yml)"
python3 -m pip install "../skyline-toolset[mechanik]"
python3 -m unittest discover -s insel -v
python3 insel/varianten.py ausgabe/website
bash insel/pruefen.sh ausgabe/website
```

Der Zielordner muss neu sein. Die Geodaten sind auf das Noppenraster verdichtet und liegen im Repository. Nach Installation des Toolsets mitsamt den Abhängigkeiten für das Biegemodell lässt sich die Insel offline erzeugen. `python3 insel/bauen.py ausgabe/insel` erstellt die eigenständige 3D-Datei und die dazugehörigen Downloads. Die [16-Teile-Skizze](skizze/SKIZZE.md) bleibt als kleiner Testfall unter `skizze/` erhalten.

## Quellen und Nutzung

Küste und Landnutzung © [OpenStreetMap-Mitwirkende](https://www.openstreetmap.org/copyright), ODbL 1.0, via [Geofabrik](https://download.geofabrik.de/europe/spain/islas-baleares.html). Höhen und Wasserflächen aus [Copernicus GLO-30](https://copernicus-dem-30m.s3.amazonaws.com/readme.html).

produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.

Programmcode unter [MIT](LICENSE), eigene Texte und Entwurfsbeiträge unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Datenquellen und Bedingungen je Datei](LICENSES.md) bleiben gesondert ausgewiesen. LEGO® ist eine Marke der LEGO Gruppe. Dieses unabhängige Projekt wird von ihr weder gesponsert noch autorisiert oder unterstützt.
