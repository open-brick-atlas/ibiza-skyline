# Eivissa · Wie hält der Sockel zusammen?

[Modell](../README.md) · [Bauplan](modell/plan.json) · [LDraw](modell/ibiza.ldr) · [Teilebedarf](modell/pick-a-brick.csv) · [Werkzeugstand](https://github.com/open-brick-atlas/skyline-toolset/tree/6d8023e7720e15cb17177bdba93f0fef836c86c6)

Der Vergleich dokumentiert den [Sockelstand vor dem Ausbau der Architektur](https://github.com/open-brick-atlas/ibiza-skyline/tree/aca2e7f5b492ff192857c29f800ecced90a70f2d). Die ersten drei Lagen einschließlich des Schriftzugs sind im [Entwurf mit 19 Orten](README.md#bauwerke-und-standorte) unverändert. Für den Gesamtbedarf dieses Entwurfs gilt die [aktuelle Teileliste](modell/pick-a-brick.csv).

Im [Ausgangsplan](https://github.com/open-brick-atlas/ibiza-skyline/blob/6de01982a56f5d5543b4a4ea0aad0a41b122e90f/insel/modell/plan.json) verläuft eine Fuge über 24 Noppen durch beide Sockellagen. Die neue Anordnung überbrückt jede Innenfuge des Sockels. Bei unverändertem Umriss und dunkelblauer Farbe braucht sie sechs Platten weniger. Alle 3.351 Teile ab Lage 3 behalten Form, Farbe und Position. Der Sockel endet jetzt mit Schritt 30. Die späteren Schrittnummern verringern sich um eins.

![Vergleich der unteren Platten, überbrückten und deckungsgleichen Fugen sowie kritischen Kontakte](sockelvergleich.svg)

| Messgröße | Ausgangsplan | Neue Anordnung |
|---|---:|---:|
| Noppen je Lage | 5.086 | 5.086 |
| Platten unten + oben | 230 + 250 | 235 + 239 |
| Überbrückte Fugenabschnitte unten | 1.411 / 1.643 | 1.788 / 1.788 |
| Überbrückte Fugenabschnitte oben | 1.458 / 1.690 | 1.768 / 1.768 |
| Deckungsgleiche Abschnitte im Sockel | 232 | 0 |
| Längste gemeinsame Fuge im Sockel | 24 | 0 |
| Kritische Noppen im Sockel | 122 | 29 |
| Größte bei Ausfall eines Kontakts abtrennbare Gruppe | 4 Teile | 1 Teil |
| 1 × 1-Platten im Sockel | 85 | 29 |
| Deckungsgleiche Abschnitte zwischen Sockel und Lage 3 | 105 | 96 |
| Längste gemeinsame Fuge zwischen Lage 2 und 3 | 8 | 7 |
| Deckungsgleiche Abschnitte über alle 19 Lagen | 2.470 | 2.229 |

## Was die Prüfung misst

Ein Abschnitt entspricht einer Noppenbreite zwischen zwei verschiedenen Platten. Eine Gegenplatte muss auf beiden Seiten der Fuge greifen. Rechtwinklige Kreuzungen sind zulässig. Da sich beim Umlegen auch die gesamte Fugenlänge ändert, sind Zähler und Nenner getrennt angegeben. Eine vollständige Überbrückung gilt hier für die beiden Sockellagen. Das Relief bedeckt nur einen Teil des Sockels.

Die [Kontaktanalyse](https://github.com/open-brick-atlas/skyline-toolset/blob/6d8023e7720e15cb17177bdba93f0fef836c86c6/skyline/stabilitaet.py) verbindet Platten über tatsächlich belegte Noppen benachbarter Lagen. Die [Grafik](vergleich.py) prüft den Verbund unabhängig durch einzelnes Entfernen der Kontakte ohne parallele Verbindung. Beide Verfahren finden genau 29 kritische Noppen. Jede davon hält eine einzelne 1 × 1-Platte am Rand. Die 29 Stellen lassen sich in der zugehörigen 3D-Ansicht unter **Sockel prüfen** mit Spalte, Reihe und beiden Bauschritten aufrufen.

**Warum ein Rest bleibt.** An 17 Küstenspitzen hat eine Zelle nur eine direkte Nachbarzelle. Würden in beiden Lagen längere Rechtecke diese Spitze bedecken, müssten beide einreihig in Richtung der Nachbarzelle laufen. Zu den seitlichen Zellen neben dieser Nachbarzelle entstünden zwangsläufig deckungsgleiche Fugen. Für vollständigen Fugenversatz braucht jede dieser Spitzen also eine 1 × 1-Platte. Das sind mindestens 17 kritische Kontakte im isolierten Sockel. Für die weiteren zwölf ist keine solche Notwendigkeit nachgewiesen.

## Biegung unter zwei Modelllasten

Das [lineare Federmodell](https://github.com/open-brick-atlas/skyline-toolset/blob/6d8023e7720e15cb17177bdba93f0fef836c86c6/skyline/biegung.py) lässt jede starre Platte senkrecht ausweichen und um zwei Achsen kippen. Kontakte wirken als vertikale Federn und Drehfedern. Zwei gleich große entgegengesetzte Momente sind über die beiden äußeren Fünftel der Breite bzw. Tiefe verteilt. Die Referenzplatte entfernt starre Bewegungen. Die Rechenkontrolle erfasst auch das Gleichgewicht an der Referenzplatte und die Reziprozität der beiden Kreuzantworten.

Die Tabelle gibt die dimensionslose Nachgiebigkeit der beiden Sockellagen an. Kleinere Werte bedeuten bei derselben Modelllast weniger Verformung. Mit Noppenabstand a, vertikaler Steifigkeit k und Drehsteifigkeit kᵣ ist β = kᵣ/(k a²). Die drei Werte sind Annahmen für einen Empfindlichkeitstest.

| β | x vorher | x neu | Änderung x | y vorher | y neu | Änderung y |
|---:|---:|---:|---:|---:|---:|---:|
| 0,01 | 0,82819 | 0,31444 | −62,0 % | 0,33951 | 0,15599 | −54,1 % |
| 0,1 | 0,30304 | 0,21731 | −28,3 % | 0,23685 | 0,10418 | −56,0 % |
| 1 | 0,11012 | 0,08624 | −21,7 % | 0,08961 | 0,04882 | −45,5 % |

Die CI prüft außerdem, ob die Differenz der beiden Nachgiebigkeitsmatrizen für alle drei β positiv definit ist. Damit verbessert sich die Antwort auch für Linearkombinationen der beiden betrachteten Lastfälle. Aussagen zu anderen Lastfällen erfordern eigene Rechnungen. Die Wahl der Fugen allein genügt für den Vergleich nicht. Unter den untersuchten Entwürfen waren auch vollständig überbrückte Varianten, die in einer Richtung nachgiebiger ausfielen.

**Grenzen und Probebau.** Die Klemmkräfte sind ungemessen. Spiel, Plattenbiegung, Ablösung und das Gewicht von Gelände und Gebäuden fehlen im Modell. Für einen Versuch die zwei Sockel auf gleicher Unterlage vergleichen und besonders die markierten Spitzen sowie die schmalen Übergänge zu den Nebeninseln prüfen. Für den Transport flächig unterstützen. Eine Traglast folgt aus dieser Rechnung nicht.

## Wiederholen

Vom Projektstamm aus mit dem [festgelegten Toolset](../README.md#selbst-erzeugen). Die normale Erzeugung verwendet die gespeicherte Anordnung. Nur die erneute Suche braucht g++ mit C++17. Der Vergleich der Biegung benötigt die optionalen Python-Pakete.

```sh
export PYTHONPATH=../skyline-toolset
python3 -m pip install "../skyline-toolset[mechanik]"
python3 insel/bauen.py --referenz ausgabe/alt
python3 insel/bauen.py ausgabe/neu
python3 -m skyline stabilitaet --plan ausgabe/alt/plan.json --biegung --json ausgabe/alt.json
python3 -m skyline stabilitaet --plan ausgabe/neu/plan.json --biegung --json ausgabe/neu.json --zusammenhaengend --max-fugen 0 --max-engstellen 29
python3 insel/vergleich.py ausgabe/alt/plan.json ausgabe/neu/plan.json ausgabe/vergleich.svg
python3 -m unittest discover -s insel -v
python3 -m skyline sockel --plan ausgabe/alt/plan.json --katalog insel/daten/katalog.json --laeufe insel/daten/suchlaeufe.json --json ausgabe/variante.json
cmp ausgabe/variante.json insel/daten/sockel.json
```

Der [Suchpfad](daten/suchlaeufe.json) der ausgewählten Variante umfasst sechs aufeinanderfolgende Läufe mit zusammen 905.000 Umbauversuchen. Der Generator prüft die [gespeicherten Platten](daten/sockel.json) gegen die tatsächliche Wasserfläche. Bei der Auswahl galten vollständige Überbrückung, ein zusammenhängender Sockel, höchstens 480 Platten und keine Verschlechterung der gemeinsamen Fugen zur dritten Lage. Anschließend wurden kritische Kontakte und Biegung verglichen. Die mechanischen Werte beurteilen fertige Varianten. Sie gehen nicht direkt in jeden Suchschritt ein. Der Suchpfad wurde mit g++ 14 reproduziert. Andere Laufzeitbibliotheken können bei der heuristischen Suche abweichen.

**Stückliste für den Sockelvergleich.** Der optimierte Stand mit neun Orten umfasst 3.825 Teile in 80 Sorten. Gegenüber dem alten rechnerischen Bedarf werden 116 zusätzliche Exemplare in elf Sorten benötigt, während 122 Exemplare in acht anderen Sorten entfallen. Ein bereits vorhandener Bestand muss daher separat mit der neuen Liste abgeglichen werden.

**Entwurf mit 19 Orten.** Der rechnerische Bedarf steigt auf 4.297 Teile in 82 Sorten. Bei einem exakten Bestand der 3.825 Teile aus dem Sockelstand fehlen 506 Exemplare in 42 Sorten und 34 Exemplare in zehn Sorten bleiben übrig. Der Bedarf an grünen Platten 1 × 8 (346028) steigt von 36 auf 38. Die Sockelplatten selbst bleiben unverändert.
