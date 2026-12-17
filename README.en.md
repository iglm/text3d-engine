<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Text3D Engine

**A universal 3D engine with no graphical interface: parametric models from one line of text, under the MIT license.**

Author: **Lucas Mateo Tabares Franco** · Agronomist · Author · Builder of verifiable agents

Text3D Engine creates parametric 3D models from one line of text,
with no graphical interface, no GPU, and no dependencies. It is a
universal engine: it serves games, 3D printing, prototypes, AI agents,
and any product that needs text-generated geometry. The
primitives it ships today (house, coffee processing shed, tank, fence, nursery)
are only starting examples, not the scope of the engine. It exports **STL** for
3D printing and **GLB** (glTF 2.0) for games and viewers, and generates a
**verification SVG** to review the part before using it.

It was born for games and in-house products of all kinds: since the code is our own
and the license is MIT, it can be used in commercial products with no
obligation to open one's own code.

## Why Python

Python 3, standard library only: it is available on Ubuntu, installs
nothing, and is more than enough for parametric geometry, binary STL/GLB
with `struct`, and SVG. Zero dependencies = zero friction for
agents and for packaging.

## Quick start

```bash
# Una casa con el techo azul, a GLB, con render de verificación
python3 -m text3d_engine "casa() | seleccionar(techo) | pintar(color=azul)" \
    -o casa.glb --render casa.svg --inspect

# Una escena completa desde un archivo de ejemplo
python3 -m text3d_engine --archivo examples/escena-ejemplo.text3d \
    -o escena.stl --render escena.svg
```

## The pipeline DSL

The first stage creates parts joined with `+`; `x`, `y`, `z` place each
part in meters. Then each stage separated by `|` transforms the
active selection:

```text
casa(ancho=6, fondo=5) + tanque(x=-6, y=4) + vivero(y=8)
cerca(largo=12) | seleccionar(postes) | pintar(color=cafe)
vivero() | seleccionar(colinos) | escalar(z=1.4)
cerca(largo=4) | repetir(n=3, y=3) | rotar(grados=90)
```

Operations: `seleccionar`, `pintar`, `mover`, `escalar`, `rotar`,
`repetir`. Selectors are semantic: a part (`techo`,
`paredes`, `postes`, `colinos`, `tolva`, `camas_secado`...), a
label (`vertical`, `horizontal`, `inclinado`), or `todos`. No
fragile indices.

The parser is our own and never evaluates code: an invalid DSL or a mesh
with problems **writes no file at all** (strict by default).

## Example primitives

The engine is universal; these farm primitives are the first set
of examples and show the pattern for adding parts from any
domain (architecture, industry, furniture, vehicles...).

| Primitive | Parameters | Selectable parts |
|---|---|---|
| `casa` | `ancho`, `fondo`, `alto`, `techo` | walls, roof, door, windows, floor |
| `beneficiadero` | `ancho`, `fondo`, `alto`, `techo` | posts, roof, hopper, fermentation tank, drying beds, floor |
| `tanque` | `radio`, `alto` | base, body, lid, outlet |
| `cerca` | `largo`, `alto`, `postes` | posts, rails |
| `vivero` | `ancho`, `fondo`, `alto`, `filas` | posts, shade cloth, beds, seedlings |

Measurements in meters. Axes: `x` east/width, `y` north/depth, `z` up.

## As a library

```python
from text3d_engine import build, to_glb, to_stl, to_svg

mesh = build("beneficiadero() + tanque(x=7)")
print(mesh.inspect())          # triángulos, partes, tamaño, problemas
open("escena.glb", "wb").write(to_glb(mesh))
open("escena.stl", "wb").write(to_stl(mesh))
open("escena.svg", "w").write(to_svg(mesh, view="iso"))
```

## Verification rendering without a GPU

`to_svg` draws the mesh with the painter's algorithm and shading by
normal, in `iso`, `frente`, `lado`, and `planta` views. It lets a
person or an agent review the part without a browser or graphics
card, and each polygon carries the name of its part.

## Structure

```text
text3d_engine/
  core.py    malla, triángulos semánticos, primitivas geométricas, lint
  primitives.py   primitivas de ejemplo: casa, beneficiadero, tanque, cerca, vivero
  dsl.py     DSL por tubería con selectores semánticos
  export.py  STL binario y GLB propios
  render.py  SVG de verificación sin GPU (4 vistas)
  cli.py     línea de comandos, escritura atómica
tests/       pruebas con unittest (biblioteca estándar)
examples/    archivos .text3d de ejemplo
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Status and roadmap

Version 0.1.0: a minimal working, tested core. Next, according to
real need: generic primitives (box, cylinder, sphere, cone,
text), more example domains, simple booleans, and a compact MCP
for agents.

## Origin and credits

The general ideas —pipeline language with semantic selectors,
strict by default, verification rendering without a GPU— were harvested
by studying the [Sculta](https://github.com/wrong-nebula/sculta) project
(GPL-3.0). **No code was copied**: Text3D Engine is written from scratch and
published under the MIT license so it can be used in our own products.

<!-- donaciones-lucas-mateo -->
## Support this project

This project is free and open source under its license, and it will stay that way. If you find it useful and want to support the work of Lucas Mateo Tabares Franco, you may make a voluntary donation. Donating is not required to use it, does not buy features or support, and does not change the license.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Cryptocurrency donation</summary>

- **USDT (BEP20 / BNB Smart Chain network):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin network):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 network; minimum deposit >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use only the network shown for each asset; sending on another network may cause loss of funds.
</details>

<!-- donaciones-lucas-mateo -->
## Support this project

This project is free and open source under its license, and it will stay that way. If you find it useful and want to support the work of Lucas Mateo Tabares Franco, you may make a voluntary donation. Donating is not required to use it, does not buy features or support, and does not change the license.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>Cryptocurrency donation</summary>

- **USDT (BEP20 / BNB Smart Chain network):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin network):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 network; minimum deposit >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use only the network shown for each asset; sending on another network may cause loss of funds.
</details>

## License

MIT © 2026 Lucas Mateo Tabares Franco. See [LICENSE](LICENSE).
