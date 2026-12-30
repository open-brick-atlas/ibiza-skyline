# Lizenzen und Quellen für Eivissa

Die Pfade beziehen sich auf das [Repository von Open Brick Atlas](https://github.com/open-brick-atlas/ibiza-skyline). In einer Datei können Programmcode, Gestaltung und fremde Daten zusammenkommen. Für jeden Anteil gelten die nachstehenden Bedingungen auch in den Downloads und auf GitHub Pages.

## Programm und Gestaltung

| Pfad | Inhalt und Lizenz |
|---|---|
| `insel/*.py`, `insel/pruefen.sh`, `skizze/pruefen.py`, `.github/workflows/*.yml`, `insel/*.html` | Eigener Programmcode einschließlich Tests, Build und Webansicht unter [MIT](LICENSE), © 2026 uwarring82. Bei Weitergabe von Kopien oder wesentlichen Teilen den Urheberrechts- und Lizenzhinweis beilegen. |
| `insel/bauwerke.py` | Die selbst entworfenen Grundrisse, Farbraster und Schichtfolgen in `BAUTEN` stehen als Modellgestaltung unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Für Programmcode gilt MIT. |
| `*.md`, `insel/*.md`, `skizze/SKIZZE.md`, `insel/*.html`, `insel/daten/orte.json` | Eigene Texte und Ortsbeschreibungen unter CC BY 4.0. Für die Koordinaten siehe unten. |
| `insel/bilder/*.jpg`, `insel/ibiza.jpg`, `insel/dalt-vila.jpg`, `insel/sockelvergleich.svg` | Eigene Renderbilder und Grafik unter CC BY 4.0. Bei Abbildungen der Insel die Geodatenhinweise mitführen. |
| `insel/daten/sockel.json`, `insel/daten/reliefplan.json`, `insel/modell/plan.json`, `insel/modell/ibiza.ldr` | CC BY 4.0 für die eigene Modellgestaltung, darunter die Anordnung der Teile, Farbwahl, Bauwerke und der Schriftzug. Für die zugrunde liegenden Geodaten gelten die gesonderten Bedingungen unten. |
| `skizze/ibiza.json`, `skizze/modell/plan.json`, `skizze/modell/modell.ldr` | Die frei entworfene [Skizze](skizze/SKIZZE.md) steht unter CC BY 4.0. Sie enthält keine vermessenen Insel- oder Höhendaten. |
| `insel/modell/pick-a-brick.csv`, `skizze/modell/pick-a-brick.csv` | Aus dem jeweiligen Plan ermittelte Elementnummern und Stückzahlen. Die Listen enthalten weder Geometrien noch Preise. |

Für Beiträge unter CC BY 4.0 bei Weitergabe Urheber, Quelle und Lizenz angeben, vorhandene Hinweise beibehalten und Änderungen kenntlich machen. Eine mögliche Quellenangabe ist „Eivissa · [Open Brick Atlas](https://github.com/open-brick-atlas/ibiza-skyline) / uwarring82 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)“.

Die erzeugten Dateien `ansicht.json`, `Ibiza-Skyline.html` und `index.html` enthalten Modell- und Geodaten. Die Zuordnung gilt auch für darin eingebettete Dateien und Datenebenen.

## OpenStreetMap

© [OpenStreetMap-Mitwirkende](https://www.openstreetmap.org/copyright), [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/) (ODbL). Grundlage für Küste und Landnutzung ist der [Balearen-Auszug von Geofabrik](https://download.geofabrik.de/europe/spain/islas-baleares.html) vom 28.12.2026. Die [Quellenliste](insel/daten/quellen.json) enthält Dateinamen und Prüfsummen.

Die bearbeiteten OSM-Daten stehen unter ODbL 1.0. Das Projekt bietet sie im [Datenverzeichnis](https://github.com/open-brick-atlas/ibiza-skyline/tree/main/insel/daten) maschinenlesbar zum freien Download an.

| Pfad unter `insel/daten/` | Herkunft und Verarbeitung |
|---|---|
| `eivissa-261228.wkb.xz` | Für das Modell ausgewählte Küsten- und Landnutzungspolygone, projiziert nach WGS 84 / UTM 31N (EPSG:32631). Das XZ-Archiv enthält je Themengruppe eine Kopfzeile mit Name und Bytelänge sowie eine WKB-Geometriesammlung. [geo.py](insel/geo.py) liest und erzeugt diesen Auszug. |
| `osm.json`, `kueste.json` | Landmaske, Inselzuordnung, Flächenanteile und Landnutzung auf dem Noppenraster sowie vereinfachte Küstenumrisse. |
| `orte.json`, `positionen.json` | Ortskoordinaten und ihre [Projektion ins Noppenraster](insel/projektion.py). Die ODbL betrifft die aus OSM abgeleiteten Standortdaten. Weitere Quellen sind je Ort in `orte.json` angegeben. |

Wer die abgeleitete Datenbank öffentlich nutzt, muss die ODbL-Hinweise und die Weitergabe unter gleichen Bedingungen beachten. Bei öffentlicher Nutzung der Datenbank oder eines daraus erzeugten Werks ist auch ein maschinenlesbares Angebot der abgeleiteten Datenbank oder der vollständigen Änderungen gemäß Abschnitt 4.6 erforderlich, online kostenlos. Bei eigenen Bearbeitungen muss das Angebot den tatsächlich verwendeten Stand abdecken.

Bei veröffentlichten Darstellungen wie Renderbildern die Herkunft aus OpenStreetMap und die ODbL sichtbar angeben. Die Pflicht zur Weitergabe unter gleichen Bedingungen betrifft die abgeleitete Datenbank. Die eigenständige Bildgestaltung und die Programme behalten ihre jeweiligen Lizenzen. Maßgeblich sind [Abschnitte 4.2 bis 4.6 der ODbL](https://opendatacommons.org/licenses/odbl/1-0/).

## Relief und Höhen

`insel/daten/dsm.json` enthält je Landzelle Anzahl, Mittelwert und Maximum der berücksichtigten Höhenmessungen. Höhenmodell und Wasserklassifikation stammen aus [Copernicus DEM GLO-30 Public](https://copernicus-dem-30m.s3.amazonaws.com/readme.html). Die Auswahl verwendet zusätzlich die OSM-Landmaske. Bei Weitergabe der bearbeiteten Daten und des daraus erzeugten Reliefs den vollständigen WorldDEM-30-Quellenhinweis aus der [Projektbeschreibung](README.md#quellen-und-nutzung) beibehalten. Es gelten die [Nutzungs- und Zitierbedingungen von Copernicus](https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM).

`insel/daten/gipfel.json` dokumentiert ergänzende Höhenangaben samt Einzelquellen und abweichenden Werten. Diese Angaben stammen aus den dort verlinkten Veröffentlichungen.

## Teile, Preise und Gewichte

- `insel/daten/katalog.json`, `insel/daten/fliesen.json` und `skizze/katalog.json` enthalten technische Teile- und Farbangaben. Die Auswahl baut auf dem [Juister Bauplan](https://github.com/uwarring82/juist-skyline/blob/9a4cb840a389f5b3b75b27d027a20f4d448fc126/quelle/plan.json) auf. Die LDraw-Dateien verweisen auf Teile der separat erhältlichen [LDraw-Bibliothek](https://www.ldraw.org/).
- [`insel/daten/kosten.json`](insel/daten/kosten.json) verzeichnet unter `formen` Katalogmassen von BrickLink in Milligramm je Form und unter `angebote` Preise von LEGO Pick a Brick Deutschland in Eurocent je Element. `stand`, `hinweis` und die einzelnen `quelle`-Links dokumentieren die Momentaufnahme und Annahmen. Summen sind Schätzungen ohne Versand und Service.
- Die Projektlizenzen räumen keine zusätzlichen Rechte an fremden Katalogen, Datenbanken, Bibliotheken oder verlinkten Veröffentlichungen ein.

LEGO® ist eine Marke der LEGO Gruppe. Sie sponsert, autorisiert oder unterstützt dieses unabhängige Projekt nicht.
