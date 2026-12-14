"""CLI de Text3D Engine.

    python3 -m text3d_engine "casa() + tanque() | mover(x=8)" -o escena.glb
    python3 -m text3d_engine --archivo examples/escena-ejemplo.text3d \
        -o escena.stl --render escena.svg --inspect

Estricto por defecto: si el DSL o la malla no son válidos, no se
escribe ni se toca ningún archivo de salida.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path

from .dsl import build
from .export import to_glb, to_stl
from .render import VIEWS, to_svg


def _write_atomic(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".text3d-engine-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="text3d-engine",
        description="Text3D Engine (MIT): motor 3D universal sin interfaz, "
                    "DSL por tubería, exportación STL/GLB y render SVG sin GPU.")
    parser.add_argument("dsl", nargs="?", help="texto DSL, ej. \"casa()\"")
    parser.add_argument("--archivo", help="archivo .text3d con el DSL")
    parser.add_argument("-o", "--salida",
                        help="archivo .stl o .glb de salida")
    parser.add_argument("--render", help="archivo .svg de verificación")
    parser.add_argument("--vista", default="iso", choices=VIEWS)
    parser.add_argument("--inspect", action="store_true",
                        help="imprime hechos geométricos en JSON")
    args = parser.parse_args(argv)

    if bool(args.dsl) == bool(args.archivo):
        parser.error("pasa el DSL como argumento o con --archivo, no ambos")
    source = args.dsl or Path(args.archivo).read_text(encoding="utf-8")

    try:
        mesh = build(source)
        outputs: list[tuple[Path, bytes]] = []
        if args.salida:
            suffix = Path(args.salida).suffix.lower()
            if suffix == ".stl":
                outputs.append((Path(args.salida), to_stl(mesh)))
            elif suffix == ".glb":
                outputs.append((Path(args.salida), to_glb(mesh)))
            else:
                raise ValueError("la salida debe terminar en .stl o .glb")
        if args.render:
            outputs.append((Path(args.render),
                            to_svg(mesh, view=args.vista).encode()))
        # Todo se construyó y validó antes de escribir el primer archivo.
        for path, data in outputs:
            _write_atomic(path, data)
            print(f"{path}  {len(data)} bytes")
        if args.inspect or not outputs:
            print(json.dumps(mesh.inspect(), indent=2, ensure_ascii=False))
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
