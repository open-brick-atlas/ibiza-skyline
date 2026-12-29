# Ibiza · eine Skyline-Skizze

[Open Brick Atlas](https://github.com/open-brick-atlas) · [Werkzeuge](https://github.com/open-brick-atlas/skyline-toolset) · [Juist](https://github.com/uwarring82/juist-skyline)

Eine kleine Bucht, Pinien, ein weißes Haus und ein rotes Dach auf **10 × 6 Noppen**. Dieses frei entworfene Motiv zeigt, wie aus einem Farbraster ein prüfbarer Bauplan entsteht. Es enthält keine vermessene Küstenlinie und bildet keinen bestimmten Ort auf Ibiza ab.

[3D-Modell für LDraw](modell/modell.ldr) · [Bauplan](modell/plan.json) · [Bestellliste](modell/pick-a-brick.csv) · [Farbraster](ibiza.json)

| Schritt | Motiv | Art | Belegte Noppen | Teile |
|---|---|---|---:|---:|
| 1 | Mittelmeer | Platte | 60 | 1 |
| 2 | Sandbucht | Platte | 25 | 7 |
| 3 | Pinien und Altstadt | Stein | 15 | 5 |
| 4 | Dach | Platte | 6 | 3 |

Die 16 Teile verteilen sich auf zwölf Elementnummern. Der [Katalog](katalog.json) umfasst 56 rechteckige Teile in den verwendeten Kombinationen aus Farbe und Bauart. Jede Zeile des Rasters entspricht einer Noppenreihe. Ein Punkt lässt die darunterliegende Lage frei. Jede Lage muss vollständig aufliegen.

## Lokal nachbauen und prüfen

Die Werkzeuge liegen im separaten Projekt [skyline-toolset](https://github.com/open-brick-atlas/skyline-toolset). Die folgenden Befehle gelten im Stammverzeichnis dieses Projekts mit Python 3.12. Wer beide Projekte bereits nebeneinander liegen hat, kann direkt `python3 pruefen.py` ausführen. Für einen frischen Checkout holt diese Folge genau die in [GitHub Actions](.github/workflows/modell.yml) festgelegte Werkzeugversion.

```sh
git clone https://github.com/open-brick-atlas/skyline-toolset.git ../skyline-toolset
git -C ../skyline-toolset checkout --detach "$(awk '/^[[:space:]]*ref:/ {print $2}' .github/workflows/modell.yml)"
python3 pruefen.py
```

[Die Prüfung](pruefen.py) rekonstruiert aus jedem verbauten Teil die belegten Noppen und deren Farbe. Sie vergleicht alle vier Flächen mit dem Raster, kontrolliert Höhen, Überlappungen, Auflage, Noppenbilder und Stückzahlen. Danach gleicht das Werkzeug den Plan mit der LDraw-Datei ab, prüft den Teilebedarf und sucht nach möglichen Zusammenlegungen im selben Schritt. Der abschließende Neubau in einem temporären Verzeichnis muss alle drei Dateien in `modell/` bytegenau reproduzieren. Die CI besitzt nur Leserechte.

Für Änderungen an `ibiza.json` zuerst eine Variante in einem **neuen** Verzeichnis erzeugen und prüfen.

```sh
export PYTHONPATH="../skyline-toolset"
python3 -m skyline entwurf ibiza.json --katalog katalog.json --ziel ausgabe/variante
python3 -m skyline verbund --plan ausgabe/variante/plan.json --katalog katalog.json --streng
python3 -m skyline abgleich --plan ausgabe/variante/plan.json ausgabe/variante/pick-a-brick.csv
```

Die Referenzwerte für Maße, Lagen, Teile und Farben gehören zu dieser Skizze. Bei einer bewussten Modelländerung die Abweichungen prüfen, anschließend die Referenzdateien und die betroffenen Erwartungen anpassen.

## Vom Modell zum Bautisch

Die CSV enthält den Modellbedarf. Um eine gelieferte Menge zu prüfen, pro Elementnummer den tatsächlichen Bestand als `elementId,quantity` unter `privat/bestand.csv` erfassen. Fehlende Positionen weglassen. Bei mehreren getrennten Lieferungen können mehrere Dateien angegeben werden. Der Ordner `privat/` ist von Git ausgenommen.

```sh
PYTHONPATH=../skyline-toolset python3 -m skyline abgleich --plan modell/plan.json privat/bestand.csv --fehlteile privat/fehlteile.csv
```

Abweichungen liefern einen Fehlerstatus und zeigen den ersten betroffenen Schritt. Vor einer Bestellung Verfügbarkeit, Elementnummern und tatsächlich übernommenen Warenkorb abgleichen. Der Katalog enthält keine Lagerbestände.

Größere Rechtecke und versetzte Fugen sind Entwurfshilfen. Das Verfahren sucht lokal und kann eine bessere Gesamtlösung übersehen. Eine vollständige Auflage allein garantiert weder Zusammenhalt noch Transportfestigkeit. Ein physischer Probebau steht aus.

## Nächste Schritte für eine geografische Fassung

1. **Ausschnitt festlegen.** Gesamtinsel oder Hafen von Eivissa wählen, Modellbreite, Nordrichtung und zulässige Höhenüberhöhung festhalten.
2. **Quellen dokumentieren.** Küstenlinie, Geländehöhen und Gebäude mit Datenstand, räumlicher Auflösung, Lizenz und Prüfsumme getrennt erfassen. Für die Verarbeitung ein gemeinsames metrisches Koordinatensystem festlegen.
3. **Auf Noppen abbilden.** Küstenzellen nach einem dokumentierten Flächenanteil belegen, Höhen quantisieren und kleine Buchten sowie markante Gebäude kontrollieren. Künstlerische Anpassungen getrennt von den Ausgangsdaten führen.
4. **Probe bauen.** Bauabschnitte, wirksame Fugenüberdeckung und Verfügbarkeit am Modell prüfen. Rückmeldungen zu fehlenden Teilen und Schwachstellen als reproduzierbare Prüffälle ergänzen.

## Herkunft und Lizenz

Die Skizze entstand als [synthetisches Beispiel](https://github.com/uwarring82/juist-skyline/blob/d069e19c19f277ee49dd6ceb98892684ab22859b/beispiele/ibiza.json) im Projekt Juist Skyline von uwarring82. Die Katalogauswahl stammt aus dem Feld `parts` des [Juister Bauplans](https://github.com/uwarring82/juist-skyline/blob/9a4cb840a389f5b3b75b27d027a20f4d448fc126/quelle/plan.json). Übernommen wurden rechteckige Standardplatten und Standardsteine der benötigten Farbgruppen. Das 3D-Modell verweist auf LDraw-Teilenummern. Die Teilebibliothek ist separat erhältlich.

Programmcode unter [MIT](LICENSE), eigene Texte und Skizze unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). LEGO® ist eine Marke der LEGO Gruppe, die dieses unabhängige Projekt weder sponsert noch autorisiert oder unterstützt.
