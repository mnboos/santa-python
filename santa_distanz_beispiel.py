import math


def distanz_auf_kugel_zwischen(
    breite_start_grad: float,
    laenge_start_grad: float,
    breite_ziel_grad: float,
    laenge_ziel_grad: float,
) -> float:
    """
    Berechne die Distanz in km zwischen zwei Koordinaten in Grad.
    """
    erdradius_km = 6371.0
    breite_start_rad = math.radians(breite_start_grad)
    breite_ziel_rad = math.radians(breite_ziel_grad)
    delta_breite = breite_ziel_rad - breite_start_rad
    delta_laenge = math.radians(laenge_ziel_grad - laenge_start_grad)

    a = math.sin(delta_breite / 2) ** 2 + (
        math.cos(breite_start_rad) * math.cos(breite_ziel_rad)
        * math.sin(delta_laenge / 2) ** 2
    )
    a = max(0, min(1, a))  # Rundungsfehler begrenzen
    return 2 * erdradius_km * math.atan2(math.sqrt(a), math.sqrt(1 - a))


# Vom Nordpol (90°, 0°) zum Äquator (0°, 0°)
strecke_km = distanz_auf_kugel_zwischen(
    breite_start_grad=90,
    laenge_start_grad=0,
    breite_ziel_grad=0,
    laenge_ziel_grad=0,
)
print(f"Entfernung: {strecke_km:.3f} km")
