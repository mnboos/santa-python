"""
Prüfe Touren und berechne ihre Rentierbelastung.
"""

import argparse
import csv
import math
import sys
from dataclasses import dataclass
from pathlib import Path

ORDNER = Path(__file__).resolve().parent
DATEN = ORDNER / "santa_geschenke.csv"
KAPAZITAET = 1000.0
SCHLITTEN = 10.0
ERDRADIUS_KM = 6371.0
NORDPOL = (90.0, 0.0)


@dataclass(frozen=True)
class Geschenk:
    id: int
    breite: float
    laenge: float
    gewicht: float


def geschenke_laden() -> dict[int, Geschenk]:
    geschenke = {}
    with DATEN.open(encoding="utf-8-sig", newline="") as datei:
        for zeile in csv.DictReader(datei, delimiter=";"):
            g = Geschenk(int(zeile["GeschenkId"]), float(zeile["Breitengrad"]),
                         float(zeile["Laengengrad"]), float(zeile["Gewicht"]))
            if g.id in geschenke or not (0 < g.gewicht <= KAPAZITAET):
                raise ValueError(f"Ungültiges Geschenk: {g.id}")
            geschenke[g.id] = g
    if not geschenke:
        raise ValueError("Die Geschenkdatei ist leer.")
    return geschenke


def distanz(a: tuple[float, float], b: tuple[float, float]) -> float:
    lat1, lon1 = map(math.radians, a)
    lat2, lon2 = map(math.radians, b)
    h = math.sin((lat2 - lat1) / 2) ** 2 + (
        math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    )
    h = max(0.0, min(1.0, h))
    return 2 * ERDRADIUS_KM * math.atan2(math.sqrt(h), math.sqrt(1 - h))



def lesen(dateiname: Path) -> list[list[int]]:
    gruppen: dict[int, dict[int, int]] = {}
    with dateiname.open(encoding="utf-8-sig", newline="") as datei:
        leser = csv.DictReader(datei)
        if set(leser.fieldnames or []) != {"tour", "reihenfolge", "GeschenkId"}:
            raise ValueError("CSV-Spalten müssen tour,reihenfolge,GeschenkId sein.")
        for zeile in leser:
            tour, position, paket = (int(zeile[k]) for k in ("tour", "reihenfolge", "GeschenkId"))
            if tour < 1 or position < 1:
                raise ValueError("Tour und Reihenfolge müssen positive ganze Zahlen sein.")
            stopps = gruppen.setdefault(tour, {})
            if position in stopps:
                raise ValueError(f"Tour {tour}: Reihenfolge {position} ist doppelt.")
            stopps[position] = paket
    touren = []
    for nummer, stopps in sorted(gruppen.items()):
        if sorted(stopps) != list(range(1, len(stopps) + 1)):
            raise ValueError(f"Tour {nummer}: Die Reihenfolge muss lückenlos bei 1 beginnen.")
        touren.append([stopps[position] for position in range(1, len(stopps) + 1)])
    return touren


def bewerten(touren: list[list[int]], geschenke: dict[int, Geschenk]) -> float:
    gesehen: set[int] = set()
    belastung = 0.0
    for nummer, ids in enumerate(touren, 1):
        tour = []
        for geschenk_id in ids:
            if geschenk_id not in geschenke:
                raise ValueError(f"Unbekannte Geschenk-ID: {geschenk_id}")
            if geschenk_id in gesehen:
                raise ValueError(f"Geschenk mehrfach zugeteilt: {geschenk_id}")
            gesehen.add(geschenk_id)
            tour.append(geschenke[geschenk_id])
        ladung = math.fsum(g.gewicht for g in tour)
        if ladung > KAPAZITAET + 1e-9:
            raise ValueError(f"Tour {nummer} überschreitet die Kapazität: {ladung:.3f} kg")
        ort = NORDPOL
        restgewicht = ladung + SCHLITTEN
        for g in tour:
            ziel = (g.breite, g.laenge)
            belastung += distanz(ort, ziel) * restgewicht
            restgewicht -= g.gewicht
            ort = ziel
        belastung += distanz(ort, NORDPOL) * SCHLITTEN
    if len(gesehen) != len(geschenke):
        raise ValueError(f"{len(geschenke) - len(gesehen)} Geschenke fehlen.")
    return belastung


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("datei", type=Path, help="CSV-Datei mit den Touren")
    args = parser.parse_args()
    try:
        geschenke = geschenke_laden()
        touren = lesen(args.datei)
        wert = bewerten(touren, geschenke)
    except (OSError, ValueError, KeyError) as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 1
    print(f"Gültig: {len(geschenke)} Geschenke, {len(touren)} Touren")
    print(f"Rentierbelastung: {wert:.6f} kg·km")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
