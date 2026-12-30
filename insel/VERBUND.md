# Eivissa · Wie hält das Modell zusammen?

[Modell](../README.md) · [Bauplan](modell/plan.json) · [LDraw](modell/ibiza.ldr) · [Teilebedarf](modell/pick-a-brick.csv) · [Werkzeugstand](https://github.com/open-brick-atlas/skyline-toolset/tree/10bf923bfba0f1caafb5c3788b31eb5302546de5)

## Aktueller Bauplan mit Höhenfaktor 1×

Die [Prüfung](pruefen.sh) verlangt für 400 m je Noppe genau 160 m je Platte. Sie kontrolliert volle Auflage und Zusammenhalt über den Sockel, den Übergang zum Gelände und das gesamte Modell. Die folgenden Werte sind zugleich die Obergrenzen der CI.

| Geprüfter Bereich | Deckungsgleiche Fugenabschnitte | Kritische Einzelkontakte | Größte abtrennbare Gruppe |
|---|---:|---:|---:|
| [Sockel, Lagen 1 und 2](https://open-brick-atlas.github.io/ibiza-skyline/modell/1x/stabilitaet.json) | 0 | 29 | 1 Teil |
| [Sockel und Meeresspiegel, Lagen 1 bis 3](https://open-brick-atlas.github.io/ibiza-skyline/modell/1x/bis3.json) | 340 | 205 | 1 Teil |
| [Vollständiges Modell, Lagen 1 bis 21](https://open-brick-atlas.github.io/ibiza-skyline/modell/1x/gesamt.json) | 1.127 | 573 | 3 Teile |

Die [Bauhilfe](https://open-brick-atlas.github.io/ibiza-skyline/bauhilfe/1x/#risiko) markiert eine der Stellen, an denen drei Teile an einer Noppe hängen. Für eine Aussage über die reale Belastbarkeit ist ein Probebau erforderlich.

### Frühere Höhenstudie

Im [Vergleich beim Stand 2e28aeb](https://github.com/open-brick-atlas/ibiza-skyline/blob/2e28aeb967c5eed8ea95ee5ba8654bae76360a0b/insel/VERBUND.md) trug der gleiche Sockel auch zwei höher gebaute Reliefs. Bei 2,5× konnten am Felsen Es Vedrà vier Teile an einer einzelnen Noppe hängen, bei 5× bis zu neun. Die damalige Bauhilfe markierte die Stelle in Schritt 398. Die älteren Schrittangaben gelten nur für jene Baupläne. Der noch frühere 5×-Entwurf bei `18a7e87` hatte einen anderen Aufbau.

## Was sich am gesamten Modell ändert

Der [Review zum Stand 18a7e87](https://github.com/open-brick-atlas/ibiza-skyline/issues/1) fand bis zu acht Teile, die nur an einer Noppe hingen. Die Prüfung umfasst jetzt jede Lage bis zur höchsten Oberkante. Alle 3.113 Teile sind verbunden. Jede Unterseite oberhalb der ersten Lage hat auf jeder Zelle eine Auflage. Eine durchgehende Platte oder ein Stein zählt jeweils als ein Teil. Im Inneren eines Steins gibt es keine Noppenverbindung.

| Größe | [Stand 18a7e87, 5× Höhe](https://github.com/open-brick-atlas/ibiza-skyline/tree/18a7e87) | 1× Höhe mit Streifensuche | 1× Höhe mit Suche je ganzer Lage |
|---|---:|---:|---:|
| Teile | 4.297 | 3.371 | 3.113 |
| Sorten | 82 | 83 | 91 |
| Platten 1 × 1 | 1.240 | 1.075 | 768 |
| Geschätzte Masse | 4,132 kg | 2,932 kg | 2,888 kg |
| Warenwert | 582,95 € | 427,06 € | 410,92 € |
| Kritische Einzelkontakte | 957 | 865 | 573 |
| Größte abtrennbare Gruppe | 8 | 3 | 3 |
| Deckungsgleiche Fugenabschnitte über alle Lagen | 2.582 | 1.556 | 1.127 |
| Lagen | 24 | 21 | 21 |
| Bauschritte | 436 | 572 | 557 |

Der erste Vergleich enthält den Wechsel zum [maßstäblichen Relief](README.md#relief-und-rundung), den neuen Wasserspiegel, andere Türme und eine feinere Baufolge. Nur die beiden rechten Spalten isolieren den Einfluss der Plattenwahl bei gleicher Geometrie. Sie spart 258 Teile und 16,14 €, benötigt aber acht zusätzliche Sorten. Die längere Schrittfolge entsteht vor allem dadurch, dass die Anleitung kleine Gruppen von Sockelplatten sofort miteinander verbindet.

Das [Kostenprofil](daten/kosten.json) enthält Katalogmassen je Form in mg und Referenzpreise je Element in Eurocent vom 29.12.2026. Für alle drei Spalten gelten dieselben Annahmen. Die Preise enthalten weder Versand noch Service und garantieren keine Lieferbarkeit. Die Massen vernachlässigen Farb- und Produktionsunterschiede. Bei einem exakten Bestand des Modells von `18a7e87` fehlen rechnerisch 433 Teile in 43 Sorten, 1.617 Teile in 34 Sorten bleiben übrig. Die zwei grünen Platten 1 × 8 (346028) gehören in die Schritte 341 und 344.

### Welche Teile hängen noch an einer Noppe?

Von 14.158 Noppenkontakten im fertigen Modell sind 573 kritisch. 556 halten jeweils ein Teil, elf halten zwei Teile und sechs halten drei. Die **sechs Dreiergruppen** lassen sich in der Ansicht unter **Verbindungen prüfen → Gesamtmodell** nach Größe filtern. Sie betreffen Dalt Vila, die Kirche von Santa Eulària und vier Leuchttürme. Die beiden Gipfel haben jeweils noch eine einzeln gehaltene Platte. Beim Far de ses Coves Blanques verringert sich die größte Gruppe von acht auf drei, bei Tagomago und Botafoc jeweils von sieben auf drei Teile.

Die drei zuvor besonders schmalen Schäfte erhalten je einen weißen Stein 1 × 2 über drei Plattenhöhen. Hinzu kommen vier weiße Steine 1 × 1 an weiteren Orten. Sie ersetzen zusammen 21 Platten. Durch den Wechsel auf reale Höhen entfällt der hohe Kern des früheren Reliefs. Es gibt im unveränderten Geländeraster oberhalb des Meeresspiegels nur drei Zellen mit drei Zusatzlagen. Diese enden bereits an der Oberfläche. Der Plan bleibt voll unterstützt und enthält keine Hohlräume.

### Übergang zwischen Sockel und Gelände

Der frühere Sockel war in Lage 3 nur teilweise überdeckt. Von 1.768 Fugenabschnitten in Lage 2 waren 929 überbrückt, 743 offen und 96 deckungsgleich mit einer Fuge darüber. Die neue Lage 3 schließt den Wassersaum bis zur Höhe des tiefsten Landes. Jetzt sind **1.428 überbrückt, 0 offen und 340 deckungsgleich**. Die längste gemeinsame Fuge wächst von sieben auf neun Noppen, die Zahl kritischer Kontakte in den ersten drei Lagen von 137 auf 205. Jede dieser Verbindungen hält in diesem Zwischenstand höchstens ein Teil. Die CI prüft diesen Übergang separat.

## Vergleich der beiden Sockelanordnungen

Beide Varianten tragen im folgenden Vergleich denselben neuen Aufbau ab Lage 3. Im [ursprünglichen Sockel](https://github.com/open-brick-atlas/ibiza-skyline/blob/6de01982a56f5d5543b4a4ea0aad0a41b122e90f/insel/modell/plan.json) verläuft eine Fuge über 24 Noppen durch beide Sockellagen. Die optimierte Anordnung aus dem bisherigen Modell bleibt geometrisch erhalten. Die Reihenfolge ändert sich. Nach zwei Grundplatten klemmt eine 6 × 6-Platte beide zusammen. Jede weitere Deckplatte schließt an den bestehenden Verbund an. Es liegen zu keinem Zeitpunkt mehr als sechs Grundplatten lose. Die 474 Sockelplatten sind in Schritt 238 fertig.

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
| Deckungsgleiche Abschnitte zwischen Sockel und Lage 3 | 531 | 340 |
| Längste gemeinsame Fuge zwischen Lage 2 und 3 | 21 | 9 |
| Deckungsgleiche Abschnitte über alle 21 Lagen | 1.550 | 1.127 |

## Was die Prüfung misst

Ein Abschnitt entspricht einer Noppenbreite zwischen zwei verschiedenen Platten. Eine Gegenplatte muss auf beiden Seiten der Fuge greifen. Rechtwinklige Kreuzungen sind zulässig. Da sich beim Umlegen auch die gesamte Fugenlänge ändert, sind Zähler und Nenner getrennt angegeben. Eine vollständige Überbrückung gilt hier für die beiden Sockellagen. Oberhalb von Lage 3 nimmt die bedeckte Fläche mit der Höhe ab.

Die [Kontaktanalyse](https://github.com/open-brick-atlas/skyline-toolset/blob/10bf923bfba0f1caafb5c3788b31eb5302546de5/skyline/stabilitaet.py) verbindet Platten über tatsächlich belegte Noppen benachbarter Lagen. Die [Grafik](vergleich.py) prüft den Verbund unabhängig durch einzelnes Entfernen der Kontakte ohne parallele Verbindung. Beide Verfahren finden genau 29 kritische Noppen. Jede davon hält eine einzelne 1 × 1-Platte am Rand. Die 29 Stellen lassen sich in der zugehörigen 3D-Ansicht unter **Verbindungen prüfen → Sockel** mit Spalte, Reihe und beiden Bauschritten aufrufen.

**Warum ein Rest bleibt.** An 17 Küstenspitzen hat eine Zelle nur eine direkte Nachbarzelle. Würden in beiden Lagen längere Rechtecke diese Spitze bedecken, müssten beide einreihig in Richtung der Nachbarzelle laufen. Zu den seitlichen Zellen neben dieser Nachbarzelle entstünden zwangsläufig deckungsgleiche Fugen. Für vollständigen Fugenversatz braucht jede dieser Spitzen also eine 1 × 1-Platte. Das sind mindestens 17 kritische Kontakte im isolierten Sockel. Für die weiteren zwölf ist keine solche Notwendigkeit nachgewiesen.

## Biegung unter zwei Modelllasten

Das [lineare Federmodell](https://github.com/open-brick-atlas/skyline-toolset/blob/10bf923bfba0f1caafb5c3788b31eb5302546de5/skyline/biegung.py) lässt jede starre Platte senkrecht ausweichen und um zwei Achsen kippen. Kontakte wirken als vertikale Federn und Drehfedern. Zwei gleich große entgegengesetzte Momente sind über die beiden äußeren Fünftel der Breite bzw. Tiefe verteilt. Die Referenzplatte entfernt starre Bewegungen. Die Rechenkontrolle erfasst auch das Gleichgewicht an der Referenzplatte und die Reziprozität der beiden Kreuzantworten.

Die Tabelle gibt die dimensionslose Nachgiebigkeit der beiden Sockellagen an. Kleinere Werte bedeuten bei derselben Modelllast weniger Verformung. Mit Noppenabstand a, vertikaler Steifigkeit k und Drehsteifigkeit kᵣ ist β = kᵣ/(k a²). Die drei Werte sind Annahmen für einen Empfindlichkeitstest.

| β | x vorher | x neu | Änderung x | y vorher | y neu | Änderung y |
|---:|---:|---:|---:|---:|---:|---:|
| 0,01 | 0,82819 | 0,31444 | −62,0 % | 0,33951 | 0,15599 | −54,1 % |
| 0,1 | 0,30304 | 0,21731 | −28,3 % | 0,23685 | 0,10418 | −56,0 % |
| 1 | 0,11012 | 0,08624 | −21,7 % | 0,08961 | 0,04882 | −45,5 % |

Die CI prüft außerdem, ob die Differenz der beiden Nachgiebigkeitsmatrizen für alle drei β positiv definit ist. Damit verbessert sich die Antwort auch für Linearkombinationen der beiden betrachteten Lastfälle. Aussagen zu anderen Lastfällen erfordern eigene Rechnungen. Die Wahl der Fugen allein genügt für den Vergleich nicht. Unter den untersuchten Entwürfen waren auch vollständig überbrückte Varianten, die in einer Richtung nachgiebiger ausfielen.

**Grenzen und Probebau.** Die Klemmkräfte sind ungemessen. Spiel, Plattenbiegung, Ablösung und das Gewicht von Gelände und Gebäuden fehlen im Modell. Für einen Versuch die zwei Sockel auf gleicher Unterlage vergleichen und besonders die markierten Spitzen sowie die schmalen Übergänge zu den Nebeninseln prüfen. Für den Transport flächig unterstützen. Eine Traglast folgt aus dieser Rechnung nicht.

## Optimierung und Reproduktion

Die [Suche](optimieren.py) betrachtet in jeder Lage alle im Katalog verfügbaren rechteckigen Platten und beide Orientierungen. Jede Zelle muss genau einmal belegt sein. Farben der Geländeoberseite, des Wassers und der Ausgleichsplatten für Bauwerke sind fest. Unter einer weiteren Geländeschicht ist die Farbe frei. Einzelne Seitenflächen können dort sichtbar sein. Die Fliesen des Schriftzugs, die Sockelplatten und die architektonischen Formen bleiben fest.

Zur Preisangabe in Cent kommen für die Auswahl 12 Punkte je Teil und weitere 20 für eine 1 × 1-Platte. Eine überbrückte Fuge der Schicht darunter zählt in Lage 3 zehn Punkte, sonst fünf. Eine überbrückte Fuge der Schicht darüber zählt vier. Die Suche zieht diese Punkte ab. Die Gewichte sind Entwurfsentscheidungen. Die physikalische Steifigkeit geht nicht in diese Zielfunktion ein. Nach einem Durchgang von unten nach oben werden die Lagen 3 und 4 erneut berechnet. Das Verfahren optimiert je Lage bei festen Nachbarn. Für das ganze Modell gibt es keinen Nachweis eines globalen Minimums.

Vom Projektstamm mit dem [festgelegten Toolset](../README.md#selbst-erzeugen) ausführen. Die Zielordner und die Ausgabedatei der Suche müssen neu sein. Die gespeicherten [Sockelplatten](daten/sockel.json) und [Reliefplatten](daten/reliefplan.json) genügen für den normalen Aufbau. Die optionale Suche wurde mit Python 3.12, NumPy 2.3.5 und SciPy 1.17.0 durchgeführt. Andere Solver-Versionen können bei gleichwertigen Anordnungen anders entscheiden.

```sh
export PYTHONPATH=../skyline-toolset
python3 -m pip install "../skyline-toolset[mechanik]" numpy==2.3.5 scipy==1.17.0
python3 insel/bauen.py --referenz ausgabe/alt
python3 insel/bauen.py ausgabe/neu
python3 -m skyline massstab --plan ausgabe/neu/plan.json
python3 -m skyline stabilitaet --plan ausgabe/alt/plan.json --biegung --json ausgabe/alt.json
python3 -m skyline stabilitaet --plan ausgabe/neu/plan.json --biegung --json ausgabe/neu.json --zusammenhaengend --max-fugen 0 --max-engstellen 29
python3 -m skyline stabilitaet --plan ausgabe/neu/plan.json --gesamt --volle-auflage --zusammenhaengend --max-engstellen 573 --max-abtrennbar 3 --json ausgabe/gesamt.json
python3 -m skyline kosten --plan ausgabe/neu/plan.json --katalog insel/daten/kosten.json --streng
python3 insel/vergleich.py ausgabe/alt/plan.json ausgabe/neu/plan.json ausgabe/vergleich.svg
python3 -m unittest discover -s insel -v
python3 insel/optimieren.py ausgabe/suche.json
cmp ausgabe/suche.json insel/daten/reliefplan.json
```

Der [frühere Suchpfad für den Sockel](daten/suchlaeufe.json) mit 905.000 Umbauversuchen hängt von der damaligen dritten Lage ab. Für diese C++-Suche gelten der [alte Daten- und Werkzeugstand samt Befehlen](https://github.com/open-brick-atlas/ibiza-skyline/blob/18a7e87/insel/VERBUND.md#wiederholen). Die heutige Option `--referenz` tauscht nur den Sockel, damit der Einfluss seiner Anordnung unabhängig vom Relief messbar bleibt.
