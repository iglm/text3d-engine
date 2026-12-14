"""Render de verificación sin GPU: SVG con algoritmo del pintor.

Vistas: ``iso`` (isométrica), ``frente``, ``lado`` y ``planta``.
Sirve para revisar una pieza sin navegador ni tarjeta gráfica.
"""
from __future__ import annotations

import math
from xml.sax.saxutils import escape

from .core import Mesh, Triangle

VIEWS = ("iso", "frente", "lado", "planta")


def _project(point, view: str) -> tuple[float, float, float]:
    # Tercer valor = cercanía al observador (mayor = más cerca).
    x, y, z = point
    if view == "frente":      # observador al sur, mirando al norte
        return x, -z, -y
    if view == "lado":        # observador al este, mirando al oeste
        return y, -z, x
    if view == "planta":      # observador arriba
        return x, y, z
    # Isométrica clásica, observador al sureste y arriba.
    return ((x - y) * math.cos(math.radians(30)),
            (x + y) * math.sin(math.radians(30)) - z,
            x + y + 0.5 * z)


def _shade(hex_color: str, factor: float) -> str:
    rgb = [max(0, min(255, round(int(hex_color[i:i + 2], 16) * factor)))
           for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(rgb)


def _light(triangle: Triangle) -> float:
    n = triangle.normal()
    light = (-0.45, -0.55, 0.75)
    dot = sum(n[i] * light[i] for i in range(3))
    return 0.55 + 0.45 * max(0.0, dot)


def to_svg(mesh: Mesh, view: str = "iso", width: int = 900,
           title: str = "Text3D Engine") -> str:
    if view not in VIEWS:
        raise ValueError(f"vista desconocida: {view!r} ({', '.join(VIEWS)})")
    problems = mesh.validate()
    if problems:
        raise ValueError("no se renderiza malla no válida: " + "; ".join(problems[:5]))

    # Dirección hacia el observador, para descartar caras traseras.
    viewer = {"frente": (0.0, -1.0, 0.0), "lado": (1.0, 0.0, 0.0),
              "planta": (0.0, 0.0, 1.0), "iso": (1.0, 1.0, 1.2)}[view]
    projected = []
    for t in mesh.triangles:
        n = t.normal()
        if sum(n[i] * viewer[i] for i in range(3)) <= 0.01:
            continue
        pts = [_project(p, view) for p in (t.a, t.b, t.c)]
        depth = sum(p[2] for p in pts) / 3
        projected.append((depth, t, pts))
    # Algoritmo del pintor: lejos primero, cerca de último.
    projected.sort(key=lambda item: item[0])

    xs = [p[0] for _, _, pts in projected for p in pts]
    ys = [p[1] for _, _, pts in projected for p in pts]
    margin = 24
    span_x = max(xs) - min(xs) or 1.0
    span_y = max(ys) - min(ys) or 1.0
    scale = (width - 2 * margin) / span_x
    height = max(200, round(span_y * scale + 2 * margin))

    def place(p) -> tuple[float, float]:
        return (margin + (p[0] - min(xs)) * scale,
                margin + (p[1] - min(ys)) * scale)

    polygons = []
    for _, t, pts in projected:
        points = " ".join(f"{place(p)[0]:.1f},{place(p)[1]:.1f}" for p in pts)
        polygons.append(
            f'<polygon points="{points}" fill="{_shade(t.color, _light(t))}" '
            f'stroke="rgba(0,0,0,0.18)" stroke-width="0.6">'
            f"<title>{escape(t.part)}</title></polygon>")
    info = mesh.inspect()
    caption = (f"{info['triangulos']} triángulos · "
               f"{info['tamano_m'][0]} × {info['tamano_m'][1]} × "
               f"{info['tamano_m'][2]} m · vista {view}")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height + 34}" viewBox="0 0 {width} {height + 34}" '
        f'role="img" aria-label="{escape(title)}">\n'
        f"<title>{escape(title)}</title>\n"
        f'<rect width="100%" height="100%" fill="#eef3ea"/>\n'
        + "\n".join(polygons)
        + f'\n<text x="{margin}" y="{height + 22}" '
          f'font-family="sans-serif" font-size="15" fill="#33402e">'
          f"{escape(caption)}</text>\n</svg>\n")
