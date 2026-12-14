"""Núcleo geométrico de Text3D Engine.

Código propio, licencia MIT. Solo biblioteca estándar de Python.

Convención de ejes (metros):
    x = este / ancho, y = norte / fondo, z = arriba.
Cada triángulo lleva parte semántica (``techo``, ``paredes``...) y
etiquetas (``vertical``, ``horizontal``...), para seleccionar por
significado y no por índices frágiles.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field, replace

Vec = tuple[float, float, float]

PALETTE: dict[str, str] = {
    "blanco": "#f2ede4", "negro": "#222222", "gris": "#8a8d90",
    "rojo": "#b23a2e", "teja": "#a8512f", "cafe": "#6b4a2f",
    "madera": "#9a6b43", "verde": "#3f7d3a", "hoja": "#57a047",
    "azul": "#2e6da4", "amarillo": "#d9a441", "zinc": "#b9c0c4",
    "concreto": "#c9c4b8", "tierra": "#7a5a3a",
}


def color_hex(value: str) -> str:
    """Normaliza un color de la paleta o un ``#rrggbb`` a ``#rrggbb``."""
    v = value.strip().lower()
    if v in PALETTE:
        return PALETTE[v]
    if len(v) == 7 and v[0] == "#" and all(c in "0123456789abcdef" for c in v[1:]):
        return v
    raise ValueError(f"color desconocido: {value!r} (paleta: {', '.join(sorted(PALETTE))})")


def _sub(a: Vec, b: Vec) -> Vec:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _cross(a: Vec, b: Vec) -> Vec:
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


@dataclass(frozen=True)
class Triangle:
    a: Vec
    b: Vec
    c: Vec
    color: str = "#c9c4b8"
    part: str = "pieza"
    tags: frozenset[str] = field(default_factory=frozenset)

    def normal(self) -> Vec:
        n = _cross(_sub(self.b, self.a), _sub(self.c, self.a))
        length = math.sqrt(sum(v * v for v in n))
        if length == 0:
            return (0.0, 0.0, 0.0)
        return (n[0] / length, n[1] / length, n[2] / length)

    def area(self) -> float:
        n = _cross(_sub(self.b, self.a), _sub(self.c, self.a))
        return 0.5 * math.sqrt(sum(v * v for v in n))

    def moved(self, dx: float, dy: float, dz: float) -> "Triangle":
        def m(p: Vec) -> Vec:
            return (p[0] + dx, p[1] + dy, p[2] + dz)
        return replace(self, a=m(self.a), b=m(self.b), c=m(self.c))

    def scaled(self, sx: float, sy: float, sz: float) -> "Triangle":
        def s(p: Vec) -> Vec:
            return (p[0] * sx, p[1] * sy, p[2] * sz)
        return replace(self, a=s(self.a), b=s(self.b), c=s(self.c))

    def rotated_z(self, degrees: float) -> "Triangle":
        r = math.radians(degrees)
        cos_r, sin_r = math.cos(r), math.sin(r)

        def rot(p: Vec) -> Vec:
            return (p[0] * cos_r - p[1] * sin_r,
                    p[0] * sin_r + p[1] * cos_r, p[2])
        return replace(self, a=rot(self.a), b=rot(self.b), c=rot(self.c))


class Mesh:
    """Malla de triángulos con partes semánticas."""

    def __init__(self, triangles: list[Triangle] | None = None):
        self.triangles: list[Triangle] = list(triangles or [])

    def __len__(self) -> int:
        return len(self.triangles)

    def extend(self, other: "Mesh") -> "Mesh":
        self.triangles.extend(other.triangles)
        return self

    def copy(self) -> "Mesh":
        return Mesh(list(self.triangles))

    # -- primitivas -----------------------------------------------------
    def quad(self, a: Vec, b: Vec, c: Vec, d: Vec, color: str,
             part: str, tags: frozenset[str] = frozenset()) -> None:
        col = color_hex(color)
        self.triangles.append(Triangle(a, b, c, col, part, tags))
        self.triangles.append(Triangle(a, c, d, col, part, tags))

    def box(self, center: Vec, size: Vec, color: str, part: str,
            tags: frozenset[str] = frozenset()) -> "Mesh":
        if any(s <= 0 for s in size):
            raise ValueError(f"tamaño de caja debe ser positivo: {size}")
        x0, y0, z0 = (center[i] - size[i] / 2 for i in range(3))
        x1, y1, z1 = (center[i] + size[i] / 2 for i in range(3))
        v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0),
             (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
        vert = frozenset(tags | {"vertical"})
        horiz = frozenset(tags | {"horizontal"})
        self.quad(v[0], v[3], v[2], v[1], color, part, horiz)   # piso
        self.quad(v[4], v[5], v[6], v[7], color, part, horiz)   # tapa
        self.quad(v[0], v[1], v[5], v[4], color, part, vert)    # sur
        self.quad(v[1], v[2], v[6], v[5], color, part, vert)    # este
        self.quad(v[2], v[3], v[7], v[6], color, part, vert)    # norte
        self.quad(v[3], v[0], v[4], v[7], color, part, vert)    # oeste
        return self

    def cylinder(self, center: Vec, radius: float, height: float,
                 color: str, part: str, sides: int = 20,
                 tags: frozenset[str] = frozenset()) -> "Mesh":
        if radius <= 0 or height <= 0 or sides < 6:
            raise ValueError("cilindro: radio/alto positivos y lados >= 6")
        cx, cy, cz = center
        z0, z1 = cz - height / 2, cz + height / 2
        col = color_hex(color)
        vert = frozenset(tags | {"vertical"})
        horiz = frozenset(tags | {"horizontal"})
        for i in range(sides):
            a0 = 2 * math.pi * i / sides
            a1 = 2 * math.pi * (i + 1) / sides
            p = [(cx + radius * math.cos(a), cy + radius * math.sin(a))
                 for a in (a0, a1)]
            self.quad((p[0][0], p[0][1], z0), (p[1][0], p[1][1], z0),
                      (p[1][0], p[1][1], z1), (p[0][0], p[0][1], z1),
                      color, part, vert)
            self.triangles.append(Triangle(
                (cx, cy, z1), (p[0][0], p[0][1], z1), (p[1][0], p[1][1], z1),
                col, part, horiz))
            self.triangles.append(Triangle(
                (cx, cy, z0), (p[1][0], p[1][1], z0), (p[0][0], p[0][1], z0),
                col, part, horiz))
        return self

    def cone(self, center: Vec, radius: float, height: float,
             color: str, part: str, sides: int = 14,
             tags: frozenset[str] = frozenset()) -> "Mesh":
        if radius <= 0 or height <= 0 or sides < 6:
            raise ValueError("cono: radio/alto positivos y lados >= 6")
        cx, cy, cz = center
        col = color_hex(color)
        apex = (cx, cy, cz + height / 2)
        z0 = cz - height / 2
        for i in range(sides):
            a0 = 2 * math.pi * i / sides
            a1 = 2 * math.pi * (i + 1) / sides
            p0 = (cx + radius * math.cos(a0), cy + radius * math.sin(a0), z0)
            p1 = (cx + radius * math.cos(a1), cy + radius * math.sin(a1), z0)
            self.triangles.append(Triangle(p0, p1, apex, col, part, tags))
            self.triangles.append(Triangle((cx, cy, z0), p1, p0, col, part,
                                           frozenset(tags | {"horizontal"})))
        return self

    def gable_roof(self, center: Vec, width: float, depth: float,
                   height: float, color: str, part: str = "techo",
                   tags: frozenset[str] = frozenset()) -> "Mesh":
        """Techo a dos aguas: cumbrera sobre el eje x, base en center.z."""
        if width <= 0 or depth <= 0 or height <= 0:
            raise ValueError("techo: medidas positivas")
        cx, cy, cz = center
        x0, x1 = cx - width / 2, cx + width / 2
        y0, y1 = cy - depth / 2, cy + depth / 2
        z1 = cz + height
        slope = frozenset(tags | {"inclinado"})
        self.quad((x0, y0, cz), (x1, y0, cz), (x1, cy, z1), (x0, cy, z1),
                  color, part, slope)
        self.quad((x1, y1, cz), (x0, y1, cz), (x0, cy, z1), (x1, cy, z1),
                  color, part, slope)
        col = color_hex(color)
        self.triangles.append(Triangle((x0, y1, cz), (x0, y0, cz),
                                       (x0, cy, z1), col, part,
                                       frozenset(tags | {"vertical"})))
        self.triangles.append(Triangle((x1, y0, cz), (x1, y1, cz),
                                       (x1, cy, z1), col, part,
                                       frozenset(tags | {"vertical"})))
        self.quad((x0, y1, cz), (x1, y1, cz), (x1, y0, cz), (x0, y0, cz),
                  color, part, frozenset(tags | {"horizontal"}))
        return self

    # -- consulta / validación ------------------------------------------
    def bounds(self) -> tuple[Vec, Vec]:
        if not self.triangles:
            raise ValueError("malla vacía")
        pts = [p for t in self.triangles for p in (t.a, t.b, t.c)]
        lo = tuple(min(p[i] for p in pts) for i in range(3))
        hi = tuple(max(p[i] for p in pts) for i in range(3))
        return lo, hi  # type: ignore[return-value]

    def validate(self) -> list[str]:
        """Lint determinista: lista de problemas (vacía = limpio)."""
        problems: list[str] = []
        if not self.triangles:
            return ["malla vacía"]
        for i, t in enumerate(self.triangles):
            for p in (t.a, t.b, t.c):
                if not all(math.isfinite(v) for v in p):
                    problems.append(f"triángulo {i}: coordenada no finita")
            if t.area() <= 1e-12:
                problems.append(f"triángulo {i} ({t.part}): degenerado")
        return problems

    def inspect(self) -> dict:
        lo, hi = self.bounds()
        parts: dict[str, int] = {}
        colors: dict[str, int] = {}
        for t in self.triangles:
            parts[t.part] = parts.get(t.part, 0) + 1
            colors[t.color] = colors.get(t.color, 0) + 1
        return {
            "triangulos": len(self.triangles),
            "partes": dict(sorted(parts.items())),
            "colores": dict(sorted(colors.items())),
            "limites_min_m": [round(v, 4) for v in lo],
            "limites_max_m": [round(v, 4) for v in hi],
            "tamano_m": [round(hi[i] - lo[i], 4) for i in range(3)],
            "problemas": self.validate(),
        }
