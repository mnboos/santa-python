# Weihnachts-Challenge: Der Rentierschlitten

Der Nikolaus wohnt am Nordpol. Er muss **100 000 Geschenke** an verschiedene Orte auf der Erde liefern. Für jedes Geschenk sind Koordinaten und Gewicht bekannt.

## Ihre Aufgabe

Planen Sie die Touren so, dass der Nikolaus alle Geschenke ausliefert und die **Rentierbelastung möglichst klein** ist.

**Wer nach zwei Lektionen die gültige Lösung mit der kleinsten Rentierbelastung abgibt, gewinnt einen Preis.**

Sie dürfen **jede Technologie, jede Programmiersprache und jedes Werkzeug** verwenden, auch KI. Experimentieren Sie und geben Sie Ihr bestes Ergebnis ab. Im Projekt ist keine fertige Routenlösung enthalten.

## Die Regeln

- Der Schlitten startet und endet bei jeder Tour am Nordpol. Dort lädt der Nikolaus die Geschenke für die nächste Tour ein.
- Pro Tour darf der Schlitten höchstens **1000 kg Geschenke** transportieren.
- Der Schlitten selbst wiegt **10 kg**. Dieses Eigengewicht zählt nicht zur Ladungsgrenze.
- Jedes Geschenk muss **genau einmal** ausgeliefert werden.

## Was ist die Rentierbelastung?

Für jeden Flugabschnitt gilt:

**Belastung = Entfernung in km × transportiertes Gewicht in kg**

Das transportierte Gewicht besteht aus dem Schlitten und allen Geschenken, die noch an Bord sind. Nach jeder Lieferung ist die Ladung leichter. Auf dem Rückflug ist nur noch der leere Schlitten an Bord. Die Rentierbelastung ist die Summe aller Abschnitte aller Touren in kg·km.

Beispiel: Der Nikolaus startet mit zwei Geschenken: 30 kg für Ort A und 20 kg für Ort B. Der leere Schlitten wiegt 10 kg. Er liefert zuerst in A, dann in B und fliegt zurück zum Nordpol.

| Flugabschnitt | Entfernung | Gewicht auf diesem Abschnitt | Belastung |
|---|---:|---:|---:|
| Nordpol → A | 1000 km | 10 + 30 + 20 = 60 kg | 1000 × 60 = 60 000 kg·km |
| A → B | 500 km | 10 + 20 = 30 kg | 500 × 30 = 15 000 kg·km |
| B → Nordpol | 1200 km | 10 kg | 1200 × 10 = 12 000 kg·km |
| **Gesamte Tour** | | | **87 000 kg·km** |

Die Rentierbelastung dieser Tour beträgt **60 000 + 15 000 + 12 000 = 87 000 kg·km**. Für weitere Touren werden deren Belastungen ebenfalls addiert.

## Daten und Abgabe

Die Datei `santa_geschenke.csv` enthält `GeschenkId`, `Breitengrad`, `Laengengrad` und `Gewicht`. Die Werte sind durch Semikolons getrennt. Die Winkel stehen in Grad, die Gewichte in kg.

Erstellen Sie eine CSV-Datei mit den Spalten `tour`, `reihenfolge` und `GeschenkId`. Die Spalte `GeschenkId` enthält dieselbe Geschenk-ID wie in `santa_geschenke.csv`. Jede Zeile steht für ein Geschenk. Die Reihenfolge beginnt in jeder Tour bei 1 und ist lückenlos. Nordpol, Hin- und Rückflug werden beim Prüfen ergänzt.

```csv
tour,reihenfolge,GeschenkId
1,1,1
1,2,2517
1,3,4934
```

Dies sind nur Beispielzeilen, keine vollständige Abgabe. Jede Geschenk-ID aus der Datendatei muss genau einmal vorkommen.

## Entfernungen auf der Erde

Die Erde wird als Kugel mit Radius **6371 km** angenommen. Der Nordpol liegt bei Breitengrad 90° und Längengrad 0°. Die kürzeste Entfernung auf der Kugeloberfläche zwischen zwei Orten berechnen Sie mit der Haversine-Formel:

```text
a = sin²((φ₂ − φ₁) / 2) + cos(φ₁) × cos(φ₂) × sin²((λ₂ − λ₁) / 2)
d = 2 × R × atan2(√a, √(1 − a))
```

Dabei sind φ die Breiten- und λ die Längengrade. Vor den trigonometrischen Berechnungen müssen die Winkel von Grad ins Bogenmass umgerechnet werden: `Radiant = Grad × π / 180`. `atan2(y, x)` nimmt zwei Argumente entgegen. Wegen möglicher Rundungsfehler wird `a` auf den Bereich von 0 bis 1 begrenzt.

Das ausführbare Beispiel [`santa_distanz_beispiel.py`](santa_distanz_beispiel.py) zeigt die vollständige Funktion mit Type Hints und berechnet die Strecke vom Nordpol zum Äquator:

```sh
uv run python santa_distanz_beispiel.py
```

Die Ausgabe ist `Entfernung: 10007.543 km`.

## Abgabe

Der mitgelieferte Prüfer verwendet Python. Für Ihre eigene Lösung müssen Sie kein Python verwenden.

Voraussetzung: [`uv`](https://docs.astral.sh/uv/getting-started/installation/) ist installiert. Öffnen Sie ein Terminal im Projektordner und prüfen Sie die Installation:

```sh
uv --version
```

Richten Sie die Projektumgebung ein:

```sh
uv sync
```

`uv` erstellt die virtuelle Umgebung `.venv` und installiert bei Bedarf die im Projekt angegebene Python-Version. Es sind keine zusätzlichen Pakete nötig.

Prüfen Sie Ihre CSV-Datei:

```sh
uv run python santa.py meine_loesung.csv
```

Der Prüfer kontrolliert Geschenk-IDs, Reihenfolge und Ladungsgrenze. Er berechnet die Belastung inklusive Rückflug. Geben Sie bis zum Ende der zweiten Lektion Ihre beste gültige CSV-Datei ab. Die Lehrperson wertet alle Abgaben mit einer unveränderten Kopie des Prüfers und der Daten aus. Der kleinste auf sechs Nachkommastellen ausgegebene Wert gewinnt. Bei gleichem Wert wird der erste Platz geteilt.
