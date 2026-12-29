# Eivissa vom Küstenpolygon bis zur Platte

[Projektübersicht](../README.md) · [Bauplan](modell/plan.json) · [LDraw](modell/ibiza.ldr) · [Teilebedarf](modell/pick-a-brick.csv)

## Geografische Grundlage

Die Insel liegt vollständig im Ausschnitt von 44,8 × 35,2 km. Das Raster beginnt in der Nordwestecke bei Rechtswert 340.450 m und Hochwert 4.332.500 m in WGS 84 / UTM 31N (EPSG:32631). Eine Zelle ist 400 × 400 m groß. x wächst nach Osten, y nach Süden. Norden in der Draufsicht entspricht Gitternord. Im Plan beginnen die Indizes bei 0, in der Bauansicht bei 1.

| Größe | Wert | Bedeutung |
|---|---:|---|
| Horizontal | 1 : 50.000 | 8 mm pro 400 m |
| Vertikal | 1 : 10.000 | 3,2 mm pro 32 m, fünffache Überhöhung |
| OSM-Hauptinsel | 568,771 km² | Fläche innerhalb des Außenrings in UTM, einschließlich Salzbecken |
| Hauptinsel im Modell | 568,160 km² | 3.551 zusammenhängende Landzellen × 0,16 km² |
| Flächenüberdeckung | 97,3463 % | Schnittfläche geteilt durch Vereinigungsfläche der Hauptinsel vor und nach dem Rastern |
| Drei Nebeninseln | 13 Noppen | sa Conillera 7, Es Vedrà 3, Tagomago 3 |
| Messpunkte in den modellierten Landzellen | 756.862 | Oberflächenhöhen nach Filterung |
| Höchste Relieflage | 16 | Einschließlich der ersten Landplatte, über dem zweilagigen Sockel |
| Höchstes Bauwerk im Aufbau | Lage 19 | Oberkante der Kirche von Sant Josep, einschließlich Gelände und Sockel |

**Küste.** [geo.py](geo.py) schließt die OSM-Wege mit `natural=coastline` zu Polygonen. In die Auswahl gelangen die vier Inseln ab 0,5 km² im Ausschnitt. Bei mindestens 50 % Landanteil erhält die Noppe eine Landplatte. Die Entscheidung verwendet die volle Geometrie mit 11.162 Koordinaten im geschlossenen Hauptring. Für die interaktive Linie wird die Geometrie erst anschließend mit 20 m Toleranz vereinfacht. Der gewählte Versatz aus einem 50-m-Suchraster erhält alle neun Standorte und die zusammenhängende Hauptinsel. Eine Noppe an der Nordspitze von sa Conillera schließt nur diagonal an. Kleine Nachbarinseln wie Es Vedranell sind unter der Flächenschwelle. Die Überdeckung beschreibt die Fläche. Sie erlaubt keine Aussage, dass 97 % der einzelnen Küstenabschnitte richtig wiedergegeben wären.

**Relief.** Die Kacheln N38/E001 und N39/E001 enthalten einen Punkt pro Bogensekunde in beiden Achsen. Aus jedem GeoTIFF werden die Pixelzentren gemäß PixelIsPoint übernommen. Der Ozean laut WBM und Punkte außerhalb der OSM-Landpolygone entfallen. Für jede gewählte Landzelle speichern wir Anzahl, Mittel und Maximum in [dsm.json](daten/dsm.json), Höhen auf Dezimeter gerundet. Eine Zelle erhält eine Platte für Land und eine weitere je volle 32 m über null. Negative Mittelwerte bleiben auf der ersten Lage. Für die jeweils höchste Zelle von Ibiza und Es Vedrà ersetzt das Maximum den Mittelwert, um den Gipfel zu erhalten. Die DSM-Spitze bei sa Talaia beträgt 482,3 m, das höchste Zellmittel 446,4 m. Das [Oberflächenmodell](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) erfasst auch Baumkronen und Gebäude. Der Gipfelwert ist daher keine vermessene Geländehöhe. TanDEM-X erfasste den überwiegenden Datenbestand 2011–2015. Die beiden verwendeten Cloud-Optimized GeoTIFFs tragen das Änderungsdatum 9. Mai 2022.

**Farben.** Die [OSM-Raster](daten/osm.json) enthalten Landanteile in Promille und überdeckte Flächenanteile nach Thema in ganzen Prozent der Zelle. Die Farbreihenfolge priorisiert Salzbecken ab 15 % in Blaugrau und Siedlung, Handel oder Industrie ab 35 % in Weiß. Wald ab 75 % erscheint dunkelgrün, ab 35 % grün. Felder, Obst- und Weinanbau ab 25 % erscheinen sandfarben. Restflächen bleiben sandfarben, oberhalb 170 m dunkel sandfarben. Die OSM-Erfassung kann Lücken haben. Ein Sandton steht nicht zwangsläufig für einen Strand.

## Neun Mikroarchitekturen

Die [Ortsdatei](daten/orte.json) enthält für jedes Bauwerk Koordinaten, Links zu den einzelnen Quellen und eine Beschreibung des Originals. [positionen.json](daten/positionen.json) enthält die projizierten Koordinaten. Die Noppe des Bezugspunkts ist Teil des Fundaments. Die Rundung auf die Noppenmitte verschiebt die Markierung um höchstens 283 m. [bauwerke.py](bauwerke.py) definiert die Formen von unten nach oben. Ein Fundament gleicht die Höhe innerhalb der überzeichneten Grundfläche aus. Es nimmt keine Geländezelle weg.

| Ort | Gestalterische Entscheidung |
|---|---|
| Eivissa | Die [Kathedrale](https://turismo.eivissa.es/catedral-e-iglesias/-/asset_publisher/Vr5mp5ZlvClD/content/catedral) mit abgestuftem rotem Dach, helle Häuser und vorspringende Bastionen bilden ein Ensemble. |
| Ses Salines | Der Torre de ses Portes verjüngt sich am Südende neben den Salzbecken. |
| Cap des Jueu | Der [Torre des Savinar](https://en.ibiza.travel/listing/tower-of-es-savinar-or-tower-of-cap-des-jueu/26709101/) steht über der Küste gegenüber Es Vedrà. |
| Sant Josep | Weiße Fassade, dunkle Öffnungen und hoher Glockengiebel kennzeichnen die Kirche. |
| Sant Antoni | Ein heller Umriss und ein dunkler Einsatz mit gelbem Akzent deuten die Öffnung und das Schiff des Ou de Colom an. |
| Sant Miquel | Die seitlichen Kapellen verbreitern den Grundriss der Wehrkirche zu einem T. |
| Portinatx | Die kleine Wachplattform unterscheidet den Turm vom benachbarten Leuchtturm. |
| Punta des Moscarter | Auf zwei mal zwei Noppen laufen die schwarzen Bänder des [Leuchtturms](https://www.farsdebalears.com/es/faro/faro-del-moscarter?language_content_entity=es) um den weißen Schaft. |
| Santa Eulària | Der steinfarbene Wehrturm steht neben dem weißen Kirchenbau am Puig de Missa. |

## Wasserband und Name

Das geografische Raster misst 112 × 88 Noppen. Der gebaute Sockel benötigt davon maximal 108 × 87 Noppen. [kueste.py](kueste.py) nimmt alle Zellen auf, deren Mitte höchstens vier Noppen von der nächsten Landzellenmitte entfernt liegt. Die Abstände werden euklidisch gemessen. In engen Buchten und zwischen den Inseln vereinigen sich die Wasserflächen. Die Landmaske bleibt unverändert.

Der Umriss umfasst mit Land 4.952 Zellen. Die Tafel im Südwesten ergänzt 130 Zellen, zwei kleine eingeschlossene Lücken weitere vier. So entstehen zwei deckungsgleiche Lagen zu je 5.086 Noppen. In Schicht 3 setzen die Schritte 31 bis 35 den Schriftzug **EIVISSA** aus 33 weißen und 45 dunkelblauen Fliesen. Die Tafel misst 29 × 7 Noppen und belegt ausschließlich Wasser. Die glatten Fliesen haben keine Noppen, daher darf auf ihnen kein weiteres Teil stehen.

## Konstruktion und Kontrollen

Aus dem [Juister Bauplan](https://github.com/uwarring82/juist-skyline/blob/9a4cb840a389f5b3b75b27d027a20f4d448fc126/quelle/plan.json) stammen die [Platten](daten/katalog.json) und [Fliesen](daten/fliesen.json). Im Modell sind 73 Plattensorten und sieben Fliesensorten verbaut. Der kompakte Plan listet je Teil Elementnummer, x, y, Breite, Tiefe und Oberkante in Plattenhöhen.

1. [sockel.py](sockel.py) verlegt zuerst große dunkelblaue Rechtecke. Bei getrennten Gruppen erzwingt die obere Lage überbrückende Platten. Dieser Referenzentwurf bestimmt die unveränderte Belegung des Reliefs. Der [optimierte Sockel](VERBUND.md) besteht aus 235 und 239 Platten. Die obere Lage überbrückt alle 1.788 Fugenabschnitte der unteren. Für das Relief vergleicht [belegung.py](belegung.py) acht Laufrichtungen und unterschiedliche Gewichtungen des Fugenversatzes.
2. [steg.py](steg.py) untersucht schmale Streifen in beiden Richtungen. Verdeckte sandfarbene Innenzellen können angrenzende Farben annehmen. Die dynamische Programmierung gewichtet eine zusätzliche Platte mit acht Punkten und eine durchlaufende Fuge mit drei. Sie akzeptiert nur Verbesserungen ohne Mehrteile. Alle sichtbaren Deckfarben und die Geländeform bleiben erhalten. Verdeckte Deckflächen können an seitlichen Stufenkanten farbig sichtbar sein.
3. Das [Skyline Toolset](https://github.com/open-brick-atlas/skyline-toolset/tree/6d8023e7720e15cb17177bdba93f0fef836c86c6) sucht unter den 3.747 Platten nach lückenlosen, zusammenlegbaren Rechtecken. Derzeit gibt es im Katalog keinen weiteren direkten Ersatz. Die 78 Fliesen sind von dieser Suche ausgenommen. LDraw und Bestellliste enthalten alle 3.825 Teile. Pro Lage werden räumlich sortierte Gruppen mit höchstens 16 Teilen gesetzt. Die Schritte bleiben ein digitaler Entwurf. Die ersten Platten müssen lose auf einer festen, passenden Unterlage ausgerichtet werden.
4. Die [Tests](test_insel.py) lesen die gespeicherten Dateien erneut ein. Sie kontrollieren Lage, Drehung, Farbe, volle Auflage, Noppenkontakt, Stückzahlen und bytegleiche Reproduktion. Ein Fehlertest entfernt alle **36 grünen Platten 1 × 8** (346028) aus einem simulierten Bestand. Die erste fehlt in Schritt 44. Ein zweiter Test verschiebt eine Platte in LDraw bei unveränderter Gesamtmenge.

| Vergleich bei identischer Oberfläche | Vor Streifensuche | Mit Streifensuche |
|---|---:|---:|
| Teile einschließlich Fliesen | 4.369 | 3.825 |
| Überbrückte Fugenabschnitte | 8.113 | 8.454 |
| Übereinanderliegende Fugenabschnitte | 2.717 | 2.229 |

Gezählt werden Kanten der Länge einer Noppe zwischen zwei verschiedenen unteren Teilen, sofern beide angrenzenden Noppen auch in der nächsten Lage belegt sind. Die Anzahl ist ein geometrisches Indiz. Ein globales Optimum und die mechanische Festigkeit sind offen. 1.035 Einzelplatten 1 × 1 bleiben im Entwurf. Vor einer tatsächlichen Bestellung insbesondere schmale Türme, Steifigkeit der Grundfläche, Teilung für den Transport und die Verfügbarkeit des historischen Teilekatalogs prüfen.

## 3D-Ansicht

Die auf `main` veröffentlichte [3D-Ansicht](https://open-brick-atlas.github.io/ibiza-skyline/) enthält Modell und Downloads direkt in der HTML-Datei. [ansicht_test.py](ansicht_test.py) prüft in Chromium die Darstellung mit und ohne WebGL, die Auswahl einer Fliese, die Materiallisten und die exportierten Dateien. Nach erfolgreichen Tests auf `main` veröffentlicht GitHub Actions die geprüfte Ausgabe. Die [Versionsdatei](https://open-brick-atlas.github.io/ibiza-skyline/version.txt) nennt den zugehörigen Commit.

## Reproduktion

Vom Repository-Stamm aus zuerst das [Toolset bereitstellen](../README.md#selbst-erzeugen). Die normale CI benötigt keine GIS-Pakete und verwendet die eingecheckten Raster. Für die Browserprüfung kann man optional Playwright installieren.

```sh
python3 insel/bauen.py ausgabe/insel
python3 -m pip install playwright==1.62.0
python3 -m playwright install --only-shell chromium
python3 insel/ansicht_test.py ausgabe/insel/Ibiza-Skyline.html
```

Für den Neuaufbau der Geodaten die fünf Originaldateien aus [quellen.json](daten/quellen.json) unter den angegebenen Dateinamen in `privat/geo/` legen. Der datierte Geofabrik-Auszug kann aus dem Downloadfenster fallen. Der Konverter prüft die SHA-256-Werte und überschreibt die abgeleiteten Raster. Für neue Datenstände zuerst einen eigenen Branch verwenden.

```sh
python3 -m pip install -r insel/geo-requirements.txt
python3 insel/geo.py privat/geo
git diff --exit-code -- insel/daten
```

Die beiden Bilder sind in Blender 4.3 aus den tatsächlichen Teilen mit nominalen Außenmaßen und sichtbaren Noppen gerendert. Innenrohre und Prägungen entfallen. Die kleineren JPEGs im Repository sind für die Vorschau komprimiert.

```sh
blender -b --factory-startup --python-exit-code 1 -P insel/render.py -- ausgabe/insel/ansicht.json Eivissa-Relief.png
blender -b --factory-startup --python-exit-code 1 -P insel/render.py -- ausgabe/insel/ansicht.json Eivissa-Dalt-Vila.png --breite 1800 --samples 48 --winkel 29 --azimut -28 --ausschnitt 57 62 20
```

## Rechte und Herkunft

- OSM-Küste, Flächenthemen und OSM-Standorte © [OpenStreetMap-Mitwirkende](https://www.openstreetmap.org/copyright). Bearbeitete OSM-Daten unter [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), einschließlich der extrahierten Raster und Umrisse. [Geofabrik Balearen](https://download.geofabrik.de/europe/spain/islas-baleares/), Replikationszeit 28.12.2026 um 21:21:02 UTC. Einzelne Ortsangaben über Mapcarta, Leuchtturmkoordinate von Ports de Balears.
- [Copernicus GLO-30 Public](https://copernicus-dem-30m.s3.amazonaws.com/readme.html), DEM und Wasserklassifikation, bearbeitet. [Nutzungsbedingungen](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM).
- Programmcode [MIT](../LICENSE). Eigene Texte, Bilder und gestalterische Beiträge [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Die LDraw-Teilebibliothek wird separat benötigt, um die LDR-Datei in einem CAD-Programm zu öffnen.

produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.
