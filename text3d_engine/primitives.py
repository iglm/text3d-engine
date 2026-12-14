"""Primitivas paramétricas de ejemplo (una finca cafetera).

El motor es universal; estas piezas son solo el primer dominio de
ejemplo y muestran el patrón para agregar primitivas de cualquier
tema.

Medidas en metros, valores por defecto de referencia para prototipos
y juegos; cada pieza declara partes semánticas seleccionables.
"""
from __future__ import annotations

from .core import Mesh


def _positive(name: str, **values: float) -> None:
    for key, value in values.items():
        if value <= 0:
            raise ValueError(f"{name}: {key} debe ser positivo, llegó {value}")


def casa(ancho: float = 6.0, fondo: float = 5.0, alto: float = 2.8,
         techo: float = 1.4) -> Mesh:
    """Casa campesina: paredes, techo a dos aguas, puerta y ventanas."""
    _positive("casa", ancho=ancho, fondo=fondo, alto=alto, techo=techo)
    m = Mesh()
    # Paredes perimetrales reales (sin tapa que asome sobre el techo).
    grosor = 0.15
    for y in (-fondo / 2 + grosor / 2, fondo / 2 - grosor / 2):
        m.box((0, y, alto / 2), (ancho, grosor, alto), "blanco", "paredes")
    for x in (-ancho / 2 + grosor / 2, ancho / 2 - grosor / 2):
        m.box((x, 0, alto / 2), (grosor, fondo, alto), "blanco", "paredes")
    m.gable_roof((0, 0, alto), ancho + 0.8, fondo + 0.8, techo, "teja")
    m.box((0, -fondo / 2 - 0.03, 1.05), (0.95, 0.06, 2.1), "madera", "puerta")
    for x in (-ancho / 4 - 0.6, ancho / 4 + 0.6):
        m.box((x, -fondo / 2 - 0.03, 1.7), (0.9, 0.06, 0.9), "azul", "ventanas")
    m.box((0, 0, 0.08), (ancho + 0.5, fondo + 0.5, 0.16), "concreto", "piso")
    return m


def beneficiadero(ancho: float = 7.0, fondo: float = 5.0,
                  alto: float = 3.2, techo: float = 1.2) -> Mesh:
    """Beneficiadero: postes, techo, tolva, tanque de fermentación y
    camas de secado."""
    _positive("beneficiadero", ancho=ancho, fondo=fondo, alto=alto, techo=techo)
    m = Mesh()
    m.box((0, 0, 0.08), (ancho, fondo, 0.16), "concreto", "piso")
    for x in (-ancho / 2 + 0.25, ancho / 2 - 0.25):
        for y in (-fondo / 2 + 0.25, fondo / 2 - 0.25):
            m.box((x, y, alto / 2), (0.18, 0.18, alto), "madera", "postes")
    m.gable_roof((0, 0, alto), ancho + 0.7, fondo + 0.7, techo, "zinc")
    # Tolva receptora (cono invertido aproximado con cono + caja).
    m.box((-ancho / 4, 0, alto - 0.55), (1.5, 1.5, 0.5), "madera", "tolva")
    m.cone((-ancho / 4, 0, alto - 1.15), 0.62, 0.7, "madera", "tolva")
    # Tanque de fermentación y lavado.
    m.cylinder((ancho / 4, -fondo / 5, 0.65), 0.85, 1.3, "concreto",
               "tanque_fermentacion")
    # Camas de secado tipo marquesina baja.
    for i, y in enumerate((-fondo / 4, fondo / 4)):
        m.box((ancho / 4, y + fondo / 6, 0.95), (2.4, 1.1, 0.1),
              "madera", "camas_secado")
        for dx in (-1.05, 1.05):
            m.box((ancho / 4 + dx, y + fondo / 6, 0.45), (0.12, 0.12, 0.9),
                  "madera", "postes")
    return m


def tanque(radio: float = 1.1, alto: float = 2.2) -> Mesh:
    """Tanque de agua sobre base, con tapa cónica y tubo de salida."""
    _positive("tanque", radio=radio, alto=alto)
    m = Mesh()
    m.cylinder((0, 0, 0.15), radio + 0.25, 0.3, "concreto", "base")
    m.cylinder((0, 0, 0.3 + alto / 2), radio, alto, "azul", "cuerpo")
    m.cone((0, 0, 0.3 + alto + 0.3), radio + 0.12, 0.6, "zinc", "tapa")
    m.cylinder((radio + 0.18, 0, 0.55), 0.07, 0.5, "gris", "salida", sides=10)
    return m


def cerca(largo: float = 10.0, alto: float = 1.3, postes: int = 6) -> Mesh:
    """Cerca de potrero/lote: postes y tres largueros, sobre el eje x."""
    _positive("cerca", largo=largo, alto=alto)
    if postes < 2:
        raise ValueError("cerca: postes >= 2")
    m = Mesh()
    for i in range(postes):
        x = -largo / 2 + largo * i / (postes - 1)
        m.box((x, 0, alto / 2), (0.14, 0.14, alto), "madera", "postes")
    # Largueros por tramo entre postes: mejor orden de dibujo y de obra.
    tramo = largo / (postes - 1)
    for i in range(postes - 1):
        x = -largo / 2 + tramo * (i + 0.5)
        for z in (alto * 0.35, alto * 0.65, alto * 0.92):
            m.box((x, 0.09, z), (tramo, 0.05, 0.12), "madera", "largueros")
    return m


def vivero(ancho: float = 6.0, fondo: float = 4.0, alto: float = 2.2,
           filas: int = 3) -> Mesh:
    """Vivero de café: estructura, polisombra, eras y colinos."""
    _positive("vivero", ancho=ancho, fondo=fondo, alto=alto)
    if filas < 1:
        raise ValueError("vivero: filas >= 1")
    m = Mesh()
    for x in (-ancho / 2 + 0.2, 0.0, ancho / 2 - 0.2):
        for y in (-fondo / 2 + 0.2, fondo / 2 - 0.2):
            m.box((x, y, alto / 2), (0.12, 0.12, alto), "madera", "postes")
    m.gable_roof((0, 0, alto), ancho + 0.4, fondo + 0.4, 0.55,
                 "negro", part="polisombra")
    for f in range(filas):
        y = -fondo / 2 + fondo * (f + 0.5) / filas
        m.box((0, y, 0.28), (ancho - 0.8, 0.7, 0.36), "tierra", "eras")
        n = max(3, int(ancho // 0.7))
        for i in range(n):
            x = -ancho / 2 + 0.7 + (ancho - 1.4) * i / max(1, n - 1)
            m.cone((x, y, 0.68), 0.17, 0.45, "hoja", "colinos", sides=8)
    return m


PRIMITIVES = {
    "casa": casa,
    "beneficiadero": beneficiadero,
    "tanque": tanque,
    "cerca": cerca,
    "vivero": vivero,
}
