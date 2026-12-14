"""DSL por tubería de Text3D Engine.

Ejemplo::

    casa(ancho=6, fondo=5) + tanque() | mover(x=8)
    cerca(largo=12) | seleccionar(postes) | pintar(color=cafe)
    vivero() | seleccionar(colinos) | escalar(z=1.4)

La primera etapa crea una o varias primitivas unidas con ``+``.
Después, cada etapa separada por ``|`` transforma la selección activa
(por defecto, todo). ``seleccionar`` acepta una parte semántica
(``techo``, ``postes``, ``colinos``...), una etiqueta (``vertical``,
``horizontal``, ``inclinado``) o ``todos``.

Parser propio con expresiones regulares: nunca se evalúa código.
"""
from __future__ import annotations

import re
from dataclasses import replace

from .core import Mesh, color_hex
from .primitives import PRIMITIVES

_CALL = re.compile(r"^([a-z_][a-z0-9_]*)\s*\((.*)\)$", re.DOTALL)
_ARG = re.compile(r"^([a-z_][a-z0-9_]*)\s*=\s*(.+)$")
_BARE = re.compile(r"^([a-z_][a-z0-9_]*)$")


def _split_top(text: str, sep: str) -> list[str]:
    parts, depth, current = [], 0, []
    for ch in text:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == sep and depth == 0:
            parts.append("".join(current).strip())
            current = []
        else:
            current.append(ch)
    parts.append("".join(current).strip())
    return [p for p in parts if p]


def _value(raw: str):
    raw = raw.strip()
    if re.fullmatch(r"-?\d+", raw):
        return int(raw)
    if re.fullmatch(r"-?\d*\.\d+", raw):
        return float(raw)
    if re.fullmatch(r"#[0-9a-fA-F]{6}", raw):
        return raw.lower()
    if re.fullmatch(r"[a-z_][a-z0-9_]*", raw):
        return raw
    raise ValueError(f"valor no válido en DSL: {raw!r}")


def _parse_call(text: str) -> tuple[str, dict, list]:
    text = text.strip()
    bare = _BARE.match(text)
    if bare:
        return bare.group(1), {}, []
    match = _CALL.match(text)
    if not match:
        raise ValueError(f"etapa DSL no válida: {text!r}")
    name, inner = match.group(1), match.group(2).strip()
    kwargs: dict = {}
    positional: list = []
    if inner:
        for item in _split_top(inner, ","):
            arg = _ARG.match(item)
            if arg:
                kwargs[arg.group(1)] = _value(arg.group(2))
            else:
                positional.append(_value(item))
    return name, kwargs, positional


def _num(kwargs: dict, key: str, default: float = 0.0) -> float:
    value = kwargs.pop(key, default)
    if not isinstance(value, (int, float)):
        raise ValueError(f"{key} debe ser número, llegó {value!r}")
    return float(value)


def build(source: str) -> Mesh:
    """Construye una malla desde texto DSL. Estricto: error = no hay salida."""
    stages = _split_top(source, "|")
    if not stages:
        raise ValueError("DSL vacío")

    mesh = Mesh()
    for piece in _split_top(stages[0], "+"):
        name, kwargs, positional = _parse_call(piece)
        if positional:
            raise ValueError(f"{name}: usa parámetros con nombre, ej. {name}(ancho=6)")
        factory = PRIMITIVES.get(name)
        if factory is None:
            raise ValueError(
                f"primitiva desconocida: {name!r} "
                f"(disponibles: {', '.join(sorted(PRIMITIVES))})")
        # x/y/z ubican la pieza dentro de la escena, en metros.
        offset = tuple(_num(kwargs, axis) for axis in ("x", "y", "z"))
        try:
            piece_mesh = factory(**kwargs)
        except TypeError as exc:
            raise ValueError(f"{name}: {exc}") from exc
        if offset != (0.0, 0.0, 0.0):
            piece_mesh.triangles = [t.moved(*offset)
                                    for t in piece_mesh.triangles]
        mesh.extend(piece_mesh)

    selected: set[int] | None = None  # None = todos

    def indices() -> list[int]:
        return list(range(len(mesh))) if selected is None else sorted(selected)

    for stage in stages[1:]:
        name, kwargs, positional = _parse_call(stage)
        if name == "seleccionar":
            if len(positional) != 1 or kwargs:
                raise ValueError("uso: seleccionar(techo)")
            selector = str(positional[0])
            if selector in ("todos", "todo", "all"):
                selected = None
            else:
                selected = {i for i, t in enumerate(mesh.triangles)
                            if t.part == selector or selector in t.tags}
                if not selected:
                    parts = sorted({t.part for t in mesh.triangles})
                    raise ValueError(
                        f"selector sin resultados: {selector!r} "
                        f"(partes: {', '.join(parts)})")
        elif name == "pintar":
            if positional:
                kwargs.setdefault("color", positional[0])
            if "color" not in kwargs:
                raise ValueError("uso: pintar(color=teja)")
            col = color_hex(str(kwargs.pop("color")))
            if kwargs:
                raise ValueError(f"pintar: parámetros de más {sorted(kwargs)}")
            for i in indices():
                mesh.triangles[i] = replace(mesh.triangles[i], color=col)
        elif name == "mover":
            dx, dy, dz = _num(kwargs, "x"), _num(kwargs, "y"), _num(kwargs, "z")
            if kwargs:
                raise ValueError(f"mover: parámetros de más {sorted(kwargs)}")
            for i in indices():
                mesh.triangles[i] = mesh.triangles[i].moved(dx, dy, dz)
        elif name == "escalar":
            sx = _num(kwargs, "x", 1.0)
            sy = _num(kwargs, "y", 1.0)
            sz = _num(kwargs, "z", 1.0)
            if kwargs:
                raise ValueError(f"escalar: parámetros de más {sorted(kwargs)}")
            if sx <= 0 or sy <= 0 or sz <= 0:
                raise ValueError("escalar: factores positivos")
            for i in indices():
                mesh.triangles[i] = mesh.triangles[i].scaled(sx, sy, sz)
        elif name == "rotar":
            degrees = _num(kwargs, "grados", 0.0)
            if kwargs:
                raise ValueError(f"rotar: parámetros de más {sorted(kwargs)}")
            for i in indices():
                mesh.triangles[i] = mesh.triangles[i].rotated_z(degrees)
        elif name == "repetir":
            n = int(_num(kwargs, "n", 1))
            dx, dy, dz = _num(kwargs, "x"), _num(kwargs, "y"), _num(kwargs, "z")
            if kwargs:
                raise ValueError(f"repetir: parámetros de más {sorted(kwargs)}")
            if n < 1 or n > 500:
                raise ValueError("repetir: n entre 1 y 500")
            base = [mesh.triangles[i] for i in indices()]
            for k in range(1, n):
                mesh.triangles.extend(
                    t.moved(dx * k, dy * k, dz * k) for t in base)
            selected = None
        else:
            raise ValueError(
                f"operación desconocida: {name!r} (seleccionar, pintar, "
                "mover, escalar, rotar, repetir)")

    problems = mesh.validate()
    if problems:
        raise ValueError("malla no válida: " + "; ".join(problems[:5]))
    return mesh
