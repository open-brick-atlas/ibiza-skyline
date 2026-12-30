# Eivissa vom Küstenpolygon bis zur Platte

[Projektübersicht](../README.md) · [3D-Ansicht](https://open-brick-atlas.github.io/ibiza-skyline/modell/1x/) · [Bauplan](modell/plan.json) · [LDraw](modell/ibiza.ldr) · [Teilebedarf](modell/pick-a-brick.csv) · [Stabilität und Optimierung](VERBUND.md)

**Küstenlinie und Gelände haben auf allen drei Achsen denselben Maßstab von 1 ∶ 50.000.** Wähle im [3D-Modell](https://open-brick-atlas.github.io/ibiza-skyline/modell/1x/) **Gelände** und blende **Küstenlinie** ein, um die Proportionen zu prüfen. Beim Drehen der Insel bleibt die Linie auf Meereshöhe. Ein Klick auf eine Landzelle zeigt ihre Höhe und die entsprechende Zahl ganzer Platten im Bauplan. Die 19 Bauwerke sind zur besseren Erkennbarkeit vergrößert und in dieser Ansicht ausgeblendet.

Die [Übersicht](https://open-brick-atlas.github.io/ibiza-skyline/), der [Prüfbericht](VERBUND.md) und die maschinenlesbaren [Kennzahlen](https://open-brick-atlas.github.io/ibiza-skyline/varianten.json) beziehen sich auf den Bauplan mit Höhenfaktor 1×. Die frühere [Studie zu drei Bauhöhen](https://github.com/open-brick-atlas/ibiza-skyline/tree/2e28aeb967c5eed8ea95ee5ba8654bae76360a0b) bleibt im Git-Verlauf verfügbar.

## Geografische Grundlage

Das geografische Raster misst 112 × 88 Noppen und deckt 44,8 × 35,2 km ab. Seine Nordwestecke liegt bei Rechtswert 340.450 m und Hochwert 4.332.500 m in WGS 84 / UTM 31N (EPSG:32631). Die x-Achse verläuft nach Osten, die y-Achse nach Süden. Norden in der Draufsicht entspricht Gitternord. Im Plan beginnen x und y bei 0, im Browser beginnen Spalte und Reihe bei 1. Der gebaute Umriss reicht von Spalte 4 bis 111 und von Reihe 1 bis 87.

| Größe | Wert | Bedeutung |
|---|---:|---|
| Noppenabstand | 8 mm | 400 m in beiden horizontalen Richtungen |
| Plattenhöhe | 3,2 mm | 160 m über der Wasseroberfläche je zusätzlicher Platte |
| OSM-Hauptinsel | 568,771 km² | Fläche innerhalb des Außenrings in UTM, einschließlich Salzbecken |
| Hauptinsel im Modell | 568,160 km² | 3.551 zusammenhängende Landzellen × 0,16 km² |
| Flächenüberdeckung | 97,3463 % | Schnittfläche geteilt durch Vereinigungsfläche der Hauptinsel vor und nach dem Rastern |
| Drei Nebeninseln | 13 Noppen | sa Conillera 7, Es Vedrà 3, Tagomago 3 |
| Messpunkte in den modellierten Landzellen | 756.862 | Oberflächenhöhen nach Filterung |
| Höchstes Baurelief | Lage 6 | Drei Platten über dem Wasser, entsprechend 480 m |
| Höchste Stelle mit Bauwerken | Lage 21 | Glockenturm der Kathedrale von Dalt Vila einschließlich Sockel und Untergrund |

### Küste

[geo.py](geo.py) schließt die OSM-Wege mit `natural=coastline` zu Polygonen. Die vier Inseln ab 0,5 km² im Ausschnitt erhalten jeweils eine feste Kennung über einen [Referenzpunkt im Inselinneren](projektion.py). Bei mindestens 50 % Landanteil zählt eine Rasterzelle zum Land. Grundlage ist die volle Geometrie mit 11.162 Koordinaten im geschlossenen Hauptring. Erst für die interaktive [Küstenlinie](daten/kueste.json) werden die Umrisse mit 20 m Toleranz vereinfacht.

Die Hauptinsel bleibt über gemeinsame Zellkanten zusammenhängend. Eine Noppe an der Nordspitze von sa Conillera schließt nur diagonal an. Kleine Nachbarinseln wie Es Vedranell liegen unter der Flächenschwelle. Die Überdeckung beschreibt die Fläche. Auch bei über 97 % Übereinstimmung können schmale Landzungen und Buchten im Noppenraster fehlen.

### Relief und Rundung

Die Copernicus-Kacheln N38/E001 und N39/E001 enthalten einen Punkt pro Bogensekunde in beiden Achsen. Aus jedem GeoTIFF übernimmt [geo.py](geo.py) die Messorte gemäß `PixelIsPoint`. Der offene Ozean laut Wasserklassifikation (WBM) und Messorte außerhalb der OSM-Landpolygone entfallen. Die [Höhendaten](daten/dsm.json) enthalten je Landzelle die Anzahl der Messpunkte, den Mittelwert und das Maximum auf Dezimeter gerundet. Das [digitale Oberflächenmodell](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM) erfasst auch Baumkronen und Gebäude.

Für das Gelände verwendet [bauen.py](bauen.py) das Zellmittel, bei negativen Werten 0 m. An zwei [Gipfelzellen](daten/gipfel.json) ersetzt eine veröffentlichte Höhe den Mittelwert. Das vermeidet sowohl die Glättung schmaler Spitzen als auch die Übernahme eines einzelnen hohen Messwerts als Geländehöhe.

| Gipfel und Zelle (x, y) | Zellmittel | Zellmaximum | Geländeansicht | Baurelief |
|---|---:|---:|---:|---:|
| [sa Talaia](https://www.santjosep.net/de/sehen/besuche/sa-talaia/) (24, 60) | 446,4 m | 482,3 m | 475 m | 480 m |
| [Es Vedrà](https://caib.es/sites/espaisnaturalsprotegits/ca/reserves_naturals_des_vedra_es_vedranell_i_els_illots_de_ponent/) (8, 72) | 146,3 m | 274,0 m | 382 m | 320 m |

Für Es Vedrà nennt die [Natura-2000-Beschreibung](https://caib.es/sites/xarxanatura/es/es0000078_es_vedra_-_es_vedranell_lic_zepa/) abweichend 388 m. Beide Angaben führen zu zwei Platten über dem Wasser.

Die Oberkante von Lage 3 entspricht 0 m. Wasser, Schriftzug und tiefstes Land liegen bündig. Eine zusätzliche Grundplatte unter dem Land würde die Küste um 160 m anheben. Das Baurelief rundet stattdessen die Höhe über dem Meer auf die nächste ganze Plattenzahl, halbe Stufen aufwärts. Die 3.564 Landzellen verteilen sich vor dem Höhenausgleich für Bauwerke wie folgt.

| Höhe im Geländeraster | Platten über Wasser | Oberkante im Plan | Höhe im Baurelief | Landzellen |
|---|---:|---:|---:|---:|
| 0 bis unter 80 m | 0 | Lage 3 | 0 m | 1.364 |
| 80 bis unter 240 m | 1 | Lage 4 | 160 m | 1.940 |
| 240 bis unter 400 m | 2 | Lage 5 | 320 m | 257 |
| 400 bis 475 m | 3 | Lage 6 | 480 m | 3 |

Die absolute Differenz zwischen Geländeraster und Baurelief beträgt im Mittel 40,3 m und höchstens 80 m. Diese Werte beschreiben ausschließlich die Rundung auf Plattenhöhen. Innerhalb einer 400 × 400 m großen Zelle haben beide Darstellungen eine einheitliche Höhe. Für jedes Bauwerk wird der Untergrund bis zur höchsten Zelle seines Grundrisses aufgefüllt. Die Geländeansicht lässt diese Fundamente weg.

### Farben

Die [OSM-Raster](daten/osm.json) enthalten Landanteile in Promille und Flächenanteile nach Thema in ganzen Prozent der Zelle. Die erste passende Regel bestimmt die sichtbare Farbe im Modell.

| Flächennutzung oder Höhe | Farbe |
|---|---|
| Salzbecken ab 15 % | Blaugrau |
| Siedlung, Handel oder Industrie ab 35 % | Weiß |
| Wald ab 75 % bzw. ab 35 % | Dunkelgrün bzw. Grün |
| Buschland ab 35 % | Sandgrün |
| Felder, Obst- oder Weinanbau ab 25 % | Sandfarben |
| Übrige Zellen mit DSM-Mittel über 170 m | Dunkel sandfarben |
| Übrige Zellen | Sandfarben |

Die OSM-Erfassung kann Lücken haben. Ein Sandton steht daher auch für Flächen mit unbekannter Nutzung. In der Geländeansicht zeigen die Farben ausschließlich die Höhe.

## Bauwerke und Standorte

Die [Ortsdatei](daten/orte.json) nennt die geografischen Bezugspunkte, Beschreibungen und Quellen. [positionen.json](daten/positionen.json) enthält ihre Projektionen ins Noppenraster. Die Tabelle gibt den Anker als **nullbasierte Zelle** und die Entfernung vom jeweiligen Bezugspunkt zur Zellenmitte an. Im Browser beginnen die Noppenkoordinaten bei 1. Die Abstände beschreiben die Rasterung. Größe und Proportionen der Bauwerke sind gestalterische Entscheidungen.

Die ersten 368 Schritte ergeben die Insel mitsamt den ebenen Fundamenten. In den nächsten 189 Schritten folgen 597 Platten und sieben Steine in 19 Bauabschnitten. Die Teilezahlen der Tabelle enthalten nur den Aufbau über dem Fundament. In der 3D-Ansicht öffnet **Einzeln ansehen** die freigestellte Miniatur. **Bauabschnitt starten** zeigt, wie sie sich auf der Insel aufbauen lässt. Die Miniatur kann für ihren Zusammenhalt die Unterlage brauchen.

| Bauwerk oder Ensemble | Anker x, y | Versatz | Schritte | Teile |
|---|---:|---:|---:|---:|
| Dalt Vila · Mauern und Kathedrale | 59, 62 | 215 m | 369–386 | 114 |
| Necròpolis del Puig des Molins | 58, 62 | 39 m | 387–391 | 25 |
| Poblat fenici de sa Caleta | 37, 72 | 68 m | 392–394 | 23 |
| Església de Sant Josep | 28, 57 | 181 m | 395–408 | 81 |
| Església de Sant Miquel | 61, 20 | 178 m | 409–415 | 22 |
| Església de Santa Eulària am Puig de Missa | 80, 41 | 134 m | 416–424 | 34 |
| Poblat de Balàfia | 70, 27 | 144 m | 425–433 | 59 |
| Torre de ses Portes | 52, 82 | 225 m | 434–442 | 20 |
| Torre des Savinar | 14, 70 | 65 m | 443–453 | 21 |
| Torre d’en Rovira | 15, 43 | 154 m | 454–464 | 27 |
| Torre de Balansat | 60, 12 | 90 m | 465–475 | 23 |
| Torre de Portinatx | 76, 5 | 44 m | 476–485 | 22 |
| Torre d’en Valls | 99, 27 | 231 m | 486–495 | 19 |
| Torre des Carregador | 52, 71 | 105 m | 496–505 | 23 |
| Far des Moscarter | 81, 4 | 182 m | 506–519 | 34 |
| Far de Tagomago | 106, 27 | 230 m | 520–528 | 10 |
| Far de Botafoc | 63, 62 | 245 m | 529–540 | 17 |
| Far de ses Coves Blanques | 30, 41 | 59 m | 541–548 | 17 |
| Ou de Colom | 32, 41 | 180 m | 549–557 | 13 |

### Kulturstätten und Kirche

Die [UNESCO-Koordinaten](https://whc.unesco.org/en/list/417/maps/) der drei Kulturstätten fallen in die drei oben angegebenen Zellen. Die zugehörigen Flächen von 3,73 bis 10,38 ha sind jeweils kleiner als eine Noppe mit 16 ha. Die Lage der Anker bleibt erhalten, die Grundrisse sind stark vergrößert. Die [vierte Teilfläche](https://whc.unesco.org/document/167681) umfasst vor allem Meer zwischen Ibiza und Formentera. Ihr Referenzpunkt liegt bei x = 61,30 und y = 94,00 außerhalb des 88 Zeilen hohen Rasters. Die blaugrauen Salzbecken kennzeichnen keine UNESCO-Grenze.

- **Dalt Vila** verwendet die [Kathedrale](https://turismo.eivissa.es/catedral-e-iglesias/-/asset_publisher/Vr5mp5ZlvClD/content/catedral) als Anker. Sie fällt in dieselbe Zelle wie der UNESCO-Punkt der ummauerten Stadt. Zwei dunkle Fensterbänder und der gestufte Helm sitzen über dem dunkelroten Dach. Die sieben Bastionen sind zu einer vorspringenden Mauersilhouette zusammengefasst.
- **Puig des Molins** erhält direkt westlich davon einen eigenen, niedrigen Felshang. Zwei dunkle, von oben sichtbare Vertiefungen deuten die [Zugangsschächte](https://maef.eu/museo-puig-des-molins/historia-de-la-necropolis/) an. Die unterirdischen Grabkammern sind ausgespart.
- **Sa Caleta** ist besonders gut in der Draufsicht zu lesen. Die [Siedlung](https://www.santjosep.net/ver/patrimonio/poblado-fenicio-de-sa-caleta/) zeigt niedrige Raumgruppen, eine Gasse und einen roten Akzent für den Gemeinschaftsofen.
- **Sant Josep** steht separat im Südwesten. Die drei Bögen der [Vorhalle](https://www.santjosep.net/de/la-iglesia-sant-josep/) schauen nach Süden. Farbige Platten deuten die Öffnungen und die [Sonnenuhr](https://illesbalears.travel/index.php/ca/ibiza/esglesia-sant-josep) an. Bei [Balàfia](https://mapes.eivissacultural.es/conjunt/poblat-de-balafia/) trennen gestaffelte weiße Häuser die beiden steinfarbenen Wehrtürme.

### Türme und Küstenraster

Die sieben freistehenden [Küstenwachtürme](https://mapes.eivissacultural.es/category/torres-costaneres/) erhalten unterschiedliche, an die Landzungen angepasste Grundrisse. Die kleinen Plattformen, Eingänge und Brüstungen sind stilisiert. Die Formen sind aus rechteckigen Platten und Steinen aufgebaut. Die drei aktiven Leuchttürme tragen gelbe Laternen, der frühere Far de ses Coves Blanques eine blaugraue. Beim Far des Moscarter läuft ein schwarzes Band um den Turm.

Die [Formen](bauwerke.py) wachsen auf der nächstgelegenen Landnoppe. Nur bei d’en Valls, Tagomago und Botafoc hat die ursprüngliche Zelle weniger als 50 % Landanteil. Der Anker rückt auf die angrenzende Landzelle. Die CI prüft die drei Ausnahmen, maximal eine halbe Zelldiagonale Versatz (283 m), Auflage, Kollisionen und die Zuordnung aller Teile zum richtigen Bauabschnitt. Die Landmaske bleibt unverändert.

Bei der Torre de Balansat liegen die im [Registerblatt](https://mapes.eivissacultural.es/wp-content/uploads/2024/03/Torre_Balansat.pdf) genannten Koordinaten etwa 3,3 km landeinwärts bei Sant Miquel. Das Modell verwendet den [OSM-Grundriss](https://www.openstreetmap.org/way/732223171) auf der Klippe, der mit der [Lagebeschreibung der Inselverwaltung](https://en.ibiza.travel/listing/molar-or-balansat-tower/26715101/) und dem [zweiten Koordinatenbeleg](https://commons.wikimedia.org/wiki/Category:Torre_des_Molar) übereinstimmt.

## Wasserband und Name

[kueste.py](kueste.py) nimmt alle Zellen auf, deren Mitte höchstens vier Noppen von der nächsten Landzellenmitte entfernt liegt. Die Abstände werden euklidisch gemessen. In engen Buchten und zwischen den Inseln vereinigen sich die Wasserflächen. Der Umriss aus Land und Wasser umfasst 4.952 Zellen. Die Tafel im Südwesten ergänzt 130 Zellen, zwei kleine eingeschlossene Lücken weitere vier. So entstehen drei deckungsgleiche Lagen zu je 5.086 Noppen.

Die beiden unteren Lagen bilden den Sockel. Auf Lage 3 liegen 3.564 Landzellen und 1.522 Wasserzellen. Davon nimmt die Tafel 29 × 7 Noppen ein. Die Schritte 239 bis 243 setzen den katalanischen Schriftzug **EIVISSA** aus 32 weißen und 46 dunkelblauen Fliesen. Die glatten Fliesen haben keine Noppen, daher darf auf ihnen kein weiteres Teil stehen.

## Konstruktion und Kontrollen

Der [Bauplan](modell/plan.json) umfasst **3.113 Teile in 91 Sorten und 557 Schritten**. Er führt je Teil Elementnummer, x, y, Breite, Tiefe und Oberkante in Plattenhöhen auf. Ein Stein belegt drei Lagen. Die [Teileauswahl](daten/katalog.json) und [Fliesen](daten/fliesen.json) bauen auf dem [Juister Bauplan](https://github.com/uwarring82/juist-skyline/blob/9a4cb840a389f5b3b75b27d027a20f4d448fc126/quelle/plan.json) auf. Verbaut sind 3.028 Platten in 82 Sorten, sieben Steine in zwei Sorten und 78 Fliesen in sieben Sorten.

| Schritte | Bauabschnitt | Teile |
|---|---|---:|
| 1–238 | Grundplatten und verbindende Deckplatten im Wechsel | 474 |
| 239–243 | Fliesenschriftzug | 78 |
| 244–298 | Wasser und erste Landplatten auf Meereshöhe | 872 |
| 299–368 | Höhenstufen und Ausgleich für die Bauwerke | 1.085 |
| 369–557 | Bauwerke und Ensembles | 604 |

Pro Schritt kommen höchstens 16 Teile hinzu. Lege die ersten Grundplatten auf einer ebenen, festen Unterlage aus. Nach jeweils höchstens sechs neuen losen Grundplatten folgt ein Schritt zum Verbinden. Bei den Bauwerken können drei gleichfarbige, deckungsgleiche Platten durch einen passenden Stein ersetzt werden. Die Schichten anderer Teile bleiben dabei erhalten.

Der 1×-Aufbau verwendet den gespeicherten [Sockelplan](daten/sockel.json) und [Reliefplan](daten/reliefplan.json). Er prüft ihre Belegung gegen das Raster. Die [Dokumentation zum Verbund](VERBUND.md) beschreibt die Optimierung, den Vergleich von Fugen, Teilebedarf und Kosten sowie die Grenzen des Biegemodells. Die [Preis- und Massendaten](daten/kosten.json) sind eine Momentaufnahme. Vor einer Bestellung sind Verfügbarkeit, Stückzahlen und die Übereinstimmung mit dem tatsächlichen Warenkorb zu prüfen.

Die [Tests](test_insel.py) lesen die gespeicherten Dateien erneut ein. Sie kontrollieren Lage, Drehung, Farbe, volle Auflage, Noppenkontakt, Stückzahlen und bytegleiche Reproduktion. Ein Fehlertest entfernt beide **grünen Platten 1 × 8** (346028) aus einem simulierten Bestand. Sie fehlen in den Schritten 341 und 344. Ein weiterer Test verschiebt eine Platte in LDraw bei unveränderter Gesamtmenge. Das [Skyline Toolset](https://github.com/open-brick-atlas/skyline-toolset/tree/10bf923bfba0f1caafb5c3788b31eb5302546de5) prüft zusätzlich den Höhenmaßstab, den Teilebedarf und die Verbindungen. Ein Probebau zur Kontrolle von Klemmkraft, Steifigkeit und Transportfähigkeit steht aus.

## 3D-Ansicht

Die [3D-Ansicht](https://open-brick-atlas.github.io/ibiza-skyline/modell/1x/) enthält Modell, LDraw und Bestellliste in einer HTML-Datei und läuft auch offline. Ziehen dreht die Insel. Mit zwei Fingern oder mit Strg bzw. ⌘ und dem Mausrad lässt sich zoomen. Mit gedrückter Umschalttaste verschiebt Ziehen die Ansicht. Der Kompass stellt die Draufsicht mit Norden oben her.

- **Gelände** blendet Bauwerke und Fundamente aus und zeigt die Höhe jeder Landzelle vor der Rundung auf ganze Platten. Küstenlinie und Relief bleiben beim Umschalten im Maßstab 1 ∶ 50.000. Die beiden Gipfel sind direkt anwählbar.
- **Küstenlinie** zeigt im Modell die vereinfachten OSM-Umrisse in der Draufsicht. Im Geländemodus läuft dieselbe Linie beim Drehen und Zoomen mit.
- **Bauschritte und Teile** zeigt die neuen Teile in Farbe und die früheren grau. Die Materialliste führt zur Einbauposition, auch bei Steinen über drei Lagen.
- **Verbindungen prüfen** zeigt für den Sockel die Fugen und 29 kritische Kontakte. Im Gesamtmodell gibt es 573 kritische Kontakte. An 556 davon hängt ein einzelnes Teil, an elf eine Gruppe aus zwei Teilen und an sechs eine Gruppe aus drei Teilen. Ein Filter grenzt die Auswahl ein. Die Detailansicht legt den Kontakt frei und nennt beide Bauschritte. Die Zahlen beziehen sich auf zwei getrennte Prüfungen des Sockels und des vollständigen Modells.
- **Quellen** zeigt die geschätzte Katalogmasse und den Referenzpreis ohne Versand und Service. Hier stehen auch die Downloads, Bildlinks, Quellen und Lizenzen.

[ansicht_test.py](ansicht_test.py) prüft in Chromium mit und ohne WebGL unter anderem Maßstab, Küstenprojektion, Gipfel, Einzelansichten, Bauschritte, Materiallisten, Kontakte und Downloads. Nach erfolgreichen Tests auf `main` veröffentlicht GitHub Actions die geprüfte Ausgabe. Die [Versionsdatei](https://open-brick-atlas.github.io/ibiza-skyline/version.txt) nennt den zugehörigen Commit. Für diesen Stand sind die Berichte zu [Sockel](https://open-brick-atlas.github.io/ibiza-skyline/stabilitaet.json), [Gesamtmodell](https://open-brick-atlas.github.io/ibiza-skyline/gesamt.json) und [Kosten](https://open-brick-atlas.github.io/ibiza-skyline/kosten.json) als JSON verfügbar.

## Reproduktion

Vom Repository-Stamm aus zuerst das [Toolset bereitstellen](../README.md#selbst-erzeugen). Der Modellaufbau nutzt die eingecheckten Raster und braucht keine GIS-Pakete. Der Ausgabeordner muss neu sein. Die archivierte [16-Teile-Skizze](../skizze/SKIZZE.md) hat eigene Dateien unter `skizze/`.

```sh
python3 insel/bauen.py ausgabe/insel
python3 insel/varianten.py ausgabe/website
bash insel/pruefen.sh ausgabe/website
```

[varianten.py](varianten.py) erzeugt die Übersichtsseite mit den Kennzahlen des einzigen Plans, die 3D-Ansicht unter `modell/1x/` und die Bauhilfe unter `bauhilfe/1x/`. Die Datei `varianten.json` enthält genau einen Eintrag. Ältere Adressen für die überhöhten Bauweisen zeigen einen Archivhinweis. Die Schrittzahlen jener Pläne sind mit der aktuellen Anleitung nicht austauschbar.

Das [Maßstabsmodul](https://github.com/open-brick-atlas/skyline-toolset/blob/10bf923bfba0f1caafb5c3788b31eb5302546de5/skyline/massstab.py) leitet die Höhenstufe aus dem horizontalen Raster ab. Für 400 m je Noppe ergibt sich `400 × 3,2 / 8 = 160` m je Platte. Eine Landzelle mit der Höhe `h` in Dezimetern erhält `(h + 800) // 1600` Platten über Wasser. Der [Geometrietest](test_varianten.py) prüft diese Zahl unabhängig an den gebauten Zellen und berücksichtigt die ebenen Fundamente der vergrößerten Bauwerke.

[pruefen.sh](pruefen.sh) kontrolliert den deklarierten Maßstab mit `python3 -m skyline massstab` und erzeugt die Berichte `stabilitaet.json`, `bis3.json`, `gesamt.json` und `kosten.json` unter `modell/1x/`. Die Biegeprüfung benötigt das Toolset mit der Option `[mechanik]`. Die bisherigen Direktlinks auf Bauplan, LDraw, CSV, Sockelprüfung, Gesamtprüfung und Kosten im Stamm der Website bleiben erhalten.

Die CI ergänzt beim Aufbau die Option `--revision "$GITHUB_SHA"`, damit die GitHub-Quellenlinks im HTML auf den geprüften Commit zeigen. Für einen lokalen Aufbau aus einem unveränderten Checkout erfüllt `--revision "$(git rev-parse HEAD)"` denselben Zweck.

Die Browserprüfung arbeitet mit der erzeugten HTML-Datei und den Modelldateien im selben Verzeichnis.

```sh
python3 -m pip install playwright==1.62.0
python3 -m playwright install --only-shell chromium
python3 insel/auswahl_test.py ausgabe/website
python3 insel/ansicht_test.py ausgabe/website/modell/1x/index.html
```

### Standorte und GIS-Raster

[projektion.py](projektion.py) rechnet die 19 Ortskoordinaten unabhängig von den GIS-Rohdaten ins Modellraster um. Mit `--check` vergleicht es die Projektion mit der gespeicherten Datei. Ohne diese Option aktualisiert es [positionen.json](daten/positionen.json).

```sh
python3 -m pip install pyproj==3.8.0
python3 insel/projektion.py --check
```

Um alle Raster neu zu erzeugen, die vier Copernicus-Dateien aus [quellen.json](daten/quellen.json) unter ihren angegebenen Namen in `privat/geo/` legen. Der Standardlauf liest die Küsten- und Landnutzungspolygone aus dem versionierten [OSM-Auszug](daten/eivissa-261228.wkb.xz). Das XZ-Archiv enthält die ausgewählten Geometrien als WKB in UTM 31N. So lässt sich das Raster auch nach Ablauf der Bereitstellung des datierten Geofabrik-Auszugs neu berechnen.

[geo.py](geo.py) prüft die SHA-256-Werte der Eingaben und überschreibt `kueste.json`, `osm.json`, `dsm.json` und `positionen.json`. Für die Reproduktionsprüfung mit einem sauberen Arbeitsverzeichnis beginnen.

```sh
python3 -m pip install -r insel/geo-requirements.txt
python3 insel/geo.py privat/geo
git diff --exit-code -- insel/daten
```

Für den optionalen Vergleich mit dem ursprünglichen Geofabrik-Auszug zusätzlich `islas-baleares-261228.osm.pbf` in `privat/geo/` legen. Die beiden Optionen sind alternativ.

- `python3 insel/geo.py privat/geo --pbf` berechnet die Raster direkt aus der PBF-Datei und den vier GeoTIFFs.
- `python3 insel/geo.py privat/geo --archivieren` erstellt ausschließlich das WKB-Archiv aus der PBF-Datei. Die GeoTIFFs werden dabei nicht benötigt.

### Renderbilder

[render.py](render.py) erzeugt die Ansichten in Blender aus den tatsächlichen Teilen mit nominalen Außenmaßen und sichtbaren Noppen. Innenrohre und Prägungen entfallen. Die kleineren JPEGs im Repository sind für die Vorschau komprimiert.

```sh
blender -b --factory-startup --python-exit-code 1 -P insel/render.py -- ausgabe/insel/ansicht.json Eivissa-Relief.png
blender -b --factory-startup --python-exit-code 1 -P insel/render.py -- ausgabe/insel/ansicht.json Eivissa-Dalt-Vila.png --breite 1800 --samples 48 --winkel 30 --azimut -28 --fokus 12 --ausschnitt 57 60 22
```

## Rechte und Herkunft

[LICENSES.md](../LICENSES.md) ordnet die Programme, Entwurfsbeiträge, Geodaten und Katalogangaben ihren Quellen und Lizenzen zu.

- OSM-Küste, Flächenthemen und OSM-Standorte © [OpenStreetMap-Mitwirkende](https://www.openstreetmap.org/copyright). Bearbeitete OSM-Daten unter [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), einschließlich der extrahierten Raster und Umrisse. [Geofabrik Balearen](https://download.geofabrik.de/europe/spain/islas-baleares.html), Replikationszeit 28.12.2026 um 21:21:02 UTC. Einzelne Ortsangaben über Mapcarta, weitere Standorte nach Ports de Balears, UNESCO und dem Denkmalregister des Consell d’Eivissa.
- [Copernicus GLO-30 Public](https://copernicus-dem-30m.s3.amazonaws.com/readme.html), DEM und Wasserklassifikation, bearbeitet. [Nutzungsbedingungen](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM).
- Programmcode [MIT](../LICENSE). Eigene Texte, Bilder und gestalterische Beiträge [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Die LDraw-Teilebibliothek wird separat benötigt, um die LDR-Datei in einem CAD-Programm zu öffnen.

produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.
