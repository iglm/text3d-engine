"""Exportadores propios STL binario y GLB (glTF 2.0 binario).

Sin dependencias: ``struct`` y ``json`` de la biblioteca estándar.
"""
from __future__ import annotations

import json
import struct

from .core import Mesh


def _check(mesh: Mesh) -> None:
    problems = mesh.validate()
    if problems:
        raise ValueError("no se exporta malla no válida: " + "; ".join(problems[:5]))


def to_stl(mesh: Mesh) -> bytes:
    """STL binario, unidades en metros."""
    _check(mesh)
    out = [b"Text3D Engine - motor 3D propio, licencia MIT".ljust(80, b"\0"),
           struct.pack("<I", len(mesh))]
    for t in mesh.triangles:
        n = t.normal()
        out.append(struct.pack("<12fH", *n, *t.a, *t.b, *t.c, 0))
    return b"".join(out)


def _rgb(hex_color: str) -> list[float]:
    return [int(hex_color[i:i + 2], 16) / 255.0 for i in (1, 3, 5)]


def _pad4(data: bytes, fill: bytes = b"\0") -> bytes:
    return data + fill * (-len(data) % 4)


def to_glb(mesh: Mesh) -> bytes:
    """GLB con una primitiva por color y material PBR mate."""
    _check(mesh)
    by_color: dict[str, list] = {}
    for t in mesh.triangles:
        by_color.setdefault(t.color, []).append(t)

    buffer = bytearray()
    buffer_views: list[dict] = []
    accessors: list[dict] = []
    materials: list[dict] = []
    primitives: list[dict] = []

    def add_view(data: bytes, target: int) -> int:
        offset = len(buffer)
        buffer.extend(_pad4(data))
        buffer_views.append({"buffer": 0, "byteOffset": offset,
                             "byteLength": len(data), "target": target})
        return len(buffer_views) - 1

    for color, triangles in sorted(by_color.items()):
        positions: list[float] = []
        normals: list[float] = []
        indices: list[int] = []
        for t in triangles:
            base = len(positions) // 3
            for p in (t.a, t.b, t.c):
                positions.extend(p)
                normals.extend(t.normal())
            indices.extend((base, base + 1, base + 2))

        pos_view = add_view(struct.pack(f"<{len(positions)}f", *positions), 34962)
        xs, ys, zs = positions[0::3], positions[1::3], positions[2::3]
        accessors.append({"bufferView": pos_view, "componentType": 5126,
                          "count": len(positions) // 3, "type": "VEC3",
                          "min": [min(xs), min(ys), min(zs)],
                          "max": [max(xs), max(ys), max(zs)]})
        pos_accessor = len(accessors) - 1

        nor_view = add_view(struct.pack(f"<{len(normals)}f", *normals), 34962)
        accessors.append({"bufferView": nor_view, "componentType": 5126,
                          "count": len(normals) // 3, "type": "VEC3"})
        nor_accessor = len(accessors) - 1

        idx_view = add_view(struct.pack(f"<{len(indices)}I", *indices), 34963)
        accessors.append({"bufferView": idx_view, "componentType": 5125,
                          "count": len(indices), "type": "SCALAR"})
        idx_accessor = len(accessors) - 1

        materials.append({
            "name": color,
            "pbrMetallicRoughness": {
                "baseColorFactor": [*_rgb(color), 1.0],
                "metallicFactor": 0.0, "roughnessFactor": 0.9,
            },
        })
        primitives.append({
            "attributes": {"POSITION": pos_accessor, "NORMAL": nor_accessor},
            "indices": idx_accessor,
            "material": len(materials) - 1,
        })

    gltf = {
        "asset": {"version": "2.0", "generator": "Text3D Engine (MIT)"},
        "scene": 0,
        "scenes": [{"nodes": [0]}],
        "nodes": [{"mesh": 0, "name": "text3d-engine"}],
        "meshes": [{"name": "text3d-engine", "primitives": primitives}],
        "materials": materials,
        "accessors": accessors,
        "bufferViews": buffer_views,
        "buffers": [{"byteLength": len(buffer)}],
    }
    json_chunk = _pad4(json.dumps(gltf, separators=(",", ":")).encode(), b" ")
    bin_chunk = _pad4(bytes(buffer))
    total = 12 + 8 + len(json_chunk) + 8 + len(bin_chunk)
    return b"".join([
        struct.pack("<4sII", b"glTF", 2, total),
        struct.pack("<I4s", len(json_chunk), b"JSON"), json_chunk,
        struct.pack("<I4s", len(bin_chunk), b"BIN\0"), bin_chunk,
    ])
