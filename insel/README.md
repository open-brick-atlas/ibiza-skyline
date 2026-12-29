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
| Höchstes Bauwerk im Aufbau | Lage 24 | Oberkante der Kirche von Sant Josep, einschließlich Gelände und Sockel |

**Küste.** [geo.py](geo.py) schließt die OSM-Wege mit `natural=coastline` zu Polygonen. In die Auswahl gelangen die vier Inseln ab 0,5 km² im Ausschnitt. Bei mindestens 50 % Landanteil erhält die Noppe eine Landplatte. Die Entscheidung verwendet die volle Geometrie mit 11.162 Koordinaten im geschlossenen Hauptring. Für die interaktive Linie wird die Geometrie erst anschließend mit 20 m Toleranz vereinfacht. Der gewählte Versatz aus einem 50-m-Suchraster erhält die neun ursprünglichen Standorte und die zusammenhängende Hauptinsel. Eine Noppe an der Nordspitze von sa Conillera schließt nur diagonal an. Kleine Nachbarinseln wie Es Vedranell sind unter der Flächenschwelle. Die Überdeckung beschreibt die Fläche. Sie erlaubt keine Aussage, dass 97 % der einzelnen Küstenabschnitte richtig wiedergegeben wären.

**Relief.** Die Kacheln N38/E001 und N39/E001 enthalten einen Punkt pro Bogensekunde in beiden Achsen. Aus jedem GeoTIFF werden die Pixelzentren gemäß PixelIsPoint übernommen. Der Ozean laut WBM und Punkte außerhalb der OSM-Landpolygone entfallen. Für jede gewählte Landzelle speichern wir Anzahl, Mittel und Maximum in [dsm.json](daten/dsm.json), Höhen auf Dezimeter gerundet. Eine Zelle erhält eine Platte für Land und eine weitere je volle 32 m über null. Negative Mittelwerte bleiben auf der ersten Lage. Für die jeweils höchste Zelle von Ibiza und Es Vedrà ersetzt das Maximum den Mittelwert, um den Gipfel zu erhalten. Die DSM-Spitze bei sa Talaia beträgt 482,3 m, das höchste Zellmittel 446,4 m. Das [Oberflächenmodell](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) erfasst auch Baumkronen und Gebäude. Der Gipfelwert ist daher keine vermessene Geländehöhe. TanDEM-X erfasste den überwiegenden Datenbestand 2011–2015. Die beiden verwendeten Cloud-Optimized GeoTIFFs tragen das Änderungsdatum 9. Mai 2022.

**Farben.** Die [OSM-Raster](daten/osm.json) enthalten Landanteile in Promille und überdeckte Flächenanteile nach Thema in ganzen Prozent der Zelle. Die Farbreihenfolge priorisiert Salzbecken ab 15 % in Blaugrau und Siedlung, Handel oder Industrie ab 35 % in Weiß. Wald ab 75 % erscheint dunkelgrün, ab 35 % grün. Felder, Obst- und Weinanbau ab 25 % erscheinen sandfarben. Restflächen bleiben sandfarben, oberhalb 170 m dunkel sandfarben. Die OSM-Erfassung kann Lücken haben. Ein Sandton steht nicht zwangsläufig für einen Strand.

## Bauwerke und Standorte

Die [Ortsdatei](daten/orte.json) nennt die geografischen Bezugspunkte, Beschreibungen und Quellen. [positionen.json](daten/positionen.json) enthält ihre Projektionen ins Noppenraster. Die Tabelle gibt den Anker als **nullbasierte Zelle** und die Entfernung vom jeweiligen Bezugspunkt zur Zellenmitte an. Im Browser beginnen die Noppenkoordinaten bei 1. Die Abstände beschreiben die Rasterung, keine Vermessungsgenauigkeit oder Größe der dargestellten Bauwerke.

Die ersten 240 Schritte ergeben die Insel mitsamt den ebenen Fundamenten. Die nächsten 196 Schritte verteilen 620 Platten auf die 19 benannten Bauabschnitte. Jede Zeile lässt sich in der 3D-Ansicht einzeln betrachten. Die Teilezahlen enthalten nur den Aufbau über dem Fundament. Zum Bauen auf der Insel den passenden Abschnitt öffnen und die Platten direkt auf das Relief setzen. Eine losgelöste Darstellung bedeutet nicht, dass die Miniatur ohne Unterlage zusammenhält.

| Bauwerk oder Ensemble | Anker x, y | Versatz | Schritte | Teile |
|---|---:|---:|---:|---:|
| Dalt Vila · Mauern und Kathedrale | 59, 62 | 215 m | 241–258 | 114 |
| Necròpolis del Puig des Molins | 58, 62 | 39 m | 259–263 | 27 |
| Poblat fenici de sa Caleta | 37, 72 | 68 m | 264–266 | 22 |
| Església de Sant Josep | 28, 57 | 181 m | 267–280 | 80 |
| Església de Sant Miquel | 61, 20 | 178 m | 281–288 | 24 |
| Església de Santa Eulària am Puig de Missa | 80, 41 | 134 m | 289–297 | 33 |
| Poblat de Balàfia | 70, 27 | 144 m | 298–306 | 61 |
| Torre de ses Portes | 52, 82 | 225 m | 307–315 | 20 |
| Torre des Savinar | 14, 70 | 65 m | 316–326 | 21 |
| Torre d’en Rovira | 15, 43 | 154 m | 327–337 | 27 |
| Torre de Balansat | 60, 12 | 90 m | 338–348 | 23 |
| Torre de Portinatx | 76, 5 | 44 m | 349–358 | 22 |
| Torre d’en Valls | 99, 27 | 231 m | 359–368 | 19 |
| Torre des Carregador | 52, 71 | 105 m | 369–378 | 23 |
| Far des Moscarter | 81, 4 | 182 m | 379–392 | 34 |
| Far de Tagomago | 106, 27 | 230 m | 393–403 | 13 |
| Far de Botafoc | 63, 62 | 245 m | 404–417 | 19 |
| Far de ses Coves Blanques | 30, 41 | 59 m | 418–427 | 21 |
| Ou de Colom | 32, 41 | 180 m | 428–436 | 17 |

### Kulturstätten und Kirche

Die [UNESCO-Koordinaten](https://whc.unesco.org/en/list/417/maps/) der drei Kulturstätten fallen in die drei oben angegebenen Zellen. Die zugehörigen Flächen von 3,73 bis 10,38 ha sind jeweils kleiner als eine Noppe mit 16 ha. Die Lage der Anker bleibt erhalten, die Grundrisse sind stark vergrößert. Die [vierte Teilfläche](https://whc.unesco.org/document/167681) umfasst vor allem Meer zwischen Ibiza und Formentera. Ihr Referenzpunkt liegt bei x = 61,30 und y = 94,00 außerhalb des 88 Zeilen hohen Rasters. Die blaugrauen Salzbecken kennzeichnen keine UNESCO-Grenze.

- **Dalt Vila** verwendet die [Kathedrale](https://turismo.eivissa.es/catedral-e-iglesias/-/asset_publisher/Vr5mp5ZlvClD/content/catedral) als Anker. Sie fällt in dieselbe Zelle wie der UNESCO-Punkt der ummauerten Stadt. Zwei dunkle Fensterbänder und der gestufte Helm sitzen über dem dunkelroten Dach. Die sieben Bastionen sind zu einer vorspringenden Mauersilhouette zusammengefasst.
- **Puig des Molins** erhält direkt westlich davon einen eigenen, niedrigen Felshang. Zwei dunkle, von oben sichtbare Vertiefungen deuten die [Zugangsschächte](https://maef.eu/museo-puig-des-molins/historia-de-la-necropolis/) an. Die unterirdischen Grabkammern sind ausgespart.
- **Sa Caleta** ist besonders gut in der Draufsicht zu lesen. Die [Siedlung](https://www.santjosep.net/ver/patrimonio/poblado-fenicio-de-sa-caleta/) zeigt niedrige Raumgruppen, eine Gasse und einen roten Akzent für den Gemeinschaftsofen.
- **Sant Josep** steht separat im Südwesten. Die drei Bögen der [Vorhalle](https://www.santjosep.net/de/la-iglesia-sant-josep/) schauen nach Süden. Farbige Platten deuten die Öffnungen und die [Sonnenuhr](https://illesbalears.travel/index.php/ca/ibiza/esglesia-sant-josep) an. Bei [Balàfia](https://mapes.eivissacultural.es/conjunt/poblat-de-balafia/) trennen gestaffelte weiße Häuser die beiden steinfarbenen Wehrtürme.

### Türme und Küstenraster

Die sieben freistehenden [Küstenwachtürme](https://mapes.eivissacultural.es/category/torres-costaneres/) erhalten unterschiedliche, an die Landzungen angepasste Grundrisse. Die kleinen Plattformen, Eingänge und Brüstungen sind stilisiert. Der Katalog enthält nur rechteckige Platten und Fliesen. Die drei aktiven Leuchttürme tragen gelbe Laternen, der frühere Far de ses Coves Blanques eine blaugraue. Beim Far des Moscarter läuft ein schwarzes Band um den Turm.

Die [Formen](bauwerke.py) wachsen auf der nächstgelegenen Landnoppe. Nur bei d’en Valls, Tagomago und Botafoc hat die ursprüngliche Zelle weniger als 50 % Landanteil. Der Anker rückt auf die angrenzende Landzelle. Die CI prüft die drei Ausnahmen, maximal eine halbe Zelldiagonale Versatz (283 m), Auflage, Kollisionen und die Zuordnung aller Platten zum richtigen Bauabschnitt. Die Landmaske bleibt unverändert.

Bei der Torre de Balansat liegen die im [Registerblatt](https://mapes.eivissacultural.es/wp-content/uploads/2024/03/Torre_Balansat.pdf) genannten Koordinaten etwa 3,3 km landeinwärts bei Sant Miquel. Das Modell verwendet den [OSM-Grundriss](https://www.openstreetmap.org/way/732223171) auf der Klippe, der mit der [Lagebeschreibung der Inselverwaltung](https://en.ibiza.travel/listing/molar-or-balansat-tower/26715101/) und dem [zweiten Koordinatenbeleg](https://commons.wikimedia.org/wiki/Category:Torre_des_Molar) übereinstimmt.

## Wasserband und Name

Das geografische Raster misst 112 × 88 Noppen. Der gebaute Sockel benötigt davon maximal 108 × 87 Noppen. [kueste.py](kueste.py) nimmt alle Zellen auf, deren Mitte höchstens vier Noppen von der nächsten Landzellenmitte entfernt liegt. Die Abstände werden euklidisch gemessen. In engen Buchten und zwischen den Inseln vereinigen sich die Wasserflächen. Die Landmaske bleibt unverändert.

Der Umriss umfasst mit Land 4.952 Zellen. Die Tafel im Südwesten ergänzt 130 Zellen, zwei kleine eingeschlossene Lücken weitere vier. So entstehen zwei deckungsgleiche Lagen zu je 5.086 Noppen. In Schicht 3 setzen die Schritte 31 bis 35 den Schriftzug **EIVISSA** aus 33 weißen und 45 dunkelblauen Fliesen. Die Tafel misst 29 × 7 Noppen und belegt ausschließlich Wasser. Die glatten Fliesen haben keine Noppen, daher darf auf ihnen kein weiteres Teil stehen.

## Konstruktion und Kontrollen

Aus dem [Juister Bauplan](https://github.com/uwarring82/juist-skyline/blob/9a4cb840a389f5b3b75b27d027a20f4d448fc126/quelle/plan.json) stammen die [Platten](daten/katalog.json) und [Fliesen](daten/fliesen.json). Im Modell sind 75 Plattensorten und sieben Fliesensorten verbaut. Der kompakte Plan listet je Teil Elementnummer, x, y, Breite, Tiefe und Oberkante in Plattenhöhen.

1. [sockel.py](sockel.py) verlegt zuerst große dunkelblaue Rechtecke. Bei getrennten Gruppen erzwingt die obere Lage überbrückende Platten. Dieser Referenzentwurf bestimmt die unveränderte Belegung des Reliefs. Der [optimierte Sockel](VERBUND.md) besteht aus 235 und 239 Platten. Die obere Lage überbrückt alle 1.788 Fugenabschnitte der unteren. Für das Relief vergleicht [belegung.py](belegung.py) acht Laufrichtungen und unterschiedliche Gewichtungen des Fugenversatzes.
2. [steg.py](steg.py) untersucht schmale Streifen in beiden Richtungen. Verdeckte sandfarbene Innenzellen können angrenzende Farben annehmen. Die dynamische Programmierung gewichtet eine zusätzliche Platte mit acht Punkten und eine durchlaufende Fuge mit drei. Sie akzeptiert nur Verbesserungen ohne Mehrteile. Alle sichtbaren Deckfarben und die Geländeform bleiben erhalten. Verdeckte Deckflächen können an seitlichen Stufenkanten farbig sichtbar sein.
3. Das [Skyline Toolset](https://github.com/open-brick-atlas/skyline-toolset/tree/6d8023e7720e15cb17177bdba93f0fef836c86c6) sucht unter den 4.219 Platten nach lückenlosen, zusammenlegbaren Rechtecken. Derzeit gibt es im Katalog innerhalb der einzelnen Bauabschnitte keinen weiteren direkten Ersatz. Die 78 Fliesen sind von dieser Suche ausgenommen. LDraw und Bestellliste enthalten alle 4.297 Teile. Pro Lage werden räumlich sortierte Gruppen mit höchstens 16 Teilen gesetzt. Die Schritte bleiben ein digitaler Entwurf. Die ersten Platten müssen lose auf einer festen, passenden Unterlage ausgerichtet werden.
4. Die [Tests](test_insel.py) lesen die gespeicherten Dateien erneut ein. Sie kontrollieren Lage, Drehung, Farbe, volle Auflage, Noppenkontakt, Stückzahlen und bytegleiche Reproduktion. Ein Fehlertest entfernt alle **38 grünen Platten 1 × 8** (346028) aus einem simulierten Bestand. Die erste fehlt in Schritt 44. Ein zweiter Test verschiebt eine Platte in LDraw bei unveränderter Gesamtmenge.

| Vergleich bei identischer Oberfläche | Vor Streifensuche | Mit Streifensuche |
|---|---:|---:|
| Teile einschließlich Fliesen | 4.850 | 4.297 |
| Überbrückte Fugenabschnitte | 8.652 | 8.927 |
| Übereinanderliegende Fugenabschnitte | 3.057 | 2.582 |

Gezählt werden Kanten der Länge einer Noppe zwischen zwei verschiedenen unteren Teilen, sofern beide angrenzenden Noppen auch in der nächsten Lage belegt sind. Die Anzahl ist ein geometrisches Indiz. Ein globales Optimum und die mechanische Festigkeit sind offen. 1.240 Einzelplatten 1 × 1 bleiben im Entwurf. Vor einer tatsächlichen Bestellung insbesondere schmale Türme, Steifigkeit der Grundfläche, Teilung für den Transport und die Verfügbarkeit des historischen Teilekatalogs prüfen.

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
blender -b --factory-startup --python-exit-code 1 -P insel/render.py -- ausgabe/insel/ansicht.json Eivissa-Dalt-Vila.png --breite 1800 --samples 48 --winkel 30 --azimut -28 --fokus 13 --ausschnitt 57 60 22
```

## Rechte und Herkunft

- OSM-Küste, Flächenthemen und OSM-Standorte © [OpenStreetMap-Mitwirkende](https://www.openstreetmap.org/copyright). Bearbeitete OSM-Daten unter [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), einschließlich der extrahierten Raster und Umrisse. [Geofabrik Balearen](https://download.geofabrik.de/europe/spain/islas-baleares/), Replikationszeit 28.12.2026 um 21:21:02 UTC. Einzelne Ortsangaben über Mapcarta, weitere Standorte nach Ports de Balears, UNESCO und dem Denkmalregister des Consell d’Eivissa.
- [Copernicus GLO-30 Public](https://copernicus-dem-30m.s3.amazonaws.com/readme.html), DEM und Wasserklassifikation, bearbeitet. [Nutzungsbedingungen](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM).
- Programmcode [MIT](../LICENSE). Eigene Texte, Bilder und gestalterische Beiträge [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Die LDraw-Teilebibliothek wird separat benötigt, um die LDR-Datei in einem CAD-Programm zu öffnen.

produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.
