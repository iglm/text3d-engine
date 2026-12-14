# Finca3D

**Motor 3D propio para generar piezas de finca por texto, con licencia MIT.**

Autor: **Lucas Mateo Tabares Franco** · Ingeniero Agrónomo · Autor · Constructor de agentes verificables

Finca3D crea modelos 3D paramétricos de una finca cafetera —casa,
beneficiadero, tanque, cerca y vivero— desde una línea de texto, sin
interfaz gráfica, sin GPU y sin dependencias. Exporta **STL** para
impresión 3D y **GLB** (glTF 2.0) para juegos y visores, y genera un
**SVG de verificación** para revisar la pieza antes de usarla.

Nació para los juegos y productos de la casa: como el código es propio
y la licencia es MIT, puede usarse en productos comerciales sin
obligación de abrir el código propio.

## Por qué Python

Python 3, solo biblioteca estándar: está disponible en Ubuntu, no
instala nada, y alcanza de sobra para geometría paramétrica, STL/GLB
binario con `struct` y SVG. Cero dependencias = cero fricción para
agentes y para empaquetar.

## Uso rápido

```bash
# Una casa con el techo azul, a GLB, con render de verificación
python3 -m finca3d "casa() | seleccionar(techo) | pintar(color=azul)" \
    -o casa.glb --render casa.svg --inspect

# La finca completa desde un archivo de ejemplo
python3 -m finca3d --archivo examples/finca-completa.finca \
    -o finca.stl --render finca.svg
```

## El DSL por tubería

La primera etapa crea piezas unidas con `+`; `x`, `y`, `z` ubican cada
pieza en metros. Después, cada etapa separada por `|` transforma la
selección activa:

```text
casa(ancho=6, fondo=5) + tanque(x=-6, y=4) + vivero(y=8)
cerca(largo=12) | seleccionar(postes) | pintar(color=cafe)
vivero() | seleccionar(colinos) | escalar(z=1.4)
cerca(largo=4) | repetir(n=3, y=3) | rotar(grados=90)
```

Operaciones: `seleccionar`, `pintar`, `mover`, `escalar`, `rotar`,
`repetir`. Los selectores son semánticos: una parte (`techo`,
`paredes`, `postes`, `colinos`, `tolva`, `camas_secado`...), una
etiqueta (`vertical`, `horizontal`, `inclinado`) o `todos`. Nada de
índices frágiles.

El parser es propio y nunca evalúa código: un DSL inválido o una malla
con problemas **no escribe ningún archivo** (estricto por defecto).

## Primitivas de finca

| Primitiva | Parámetros | Partes seleccionables |
|---|---|---|
| `casa` | `ancho`, `fondo`, `alto`, `techo` | paredes, techo, puerta, ventanas, piso |
| `beneficiadero` | `ancho`, `fondo`, `alto`, `techo` | postes, techo, tolva, tanque_fermentacion, camas_secado, piso |
| `tanque` | `radio`, `alto` | base, cuerpo, tapa, salida |
| `cerca` | `largo`, `alto`, `postes` | postes, largueros |
| `vivero` | `ancho`, `fondo`, `alto`, `filas` | postes, polisombra, eras, colinos |

Medidas en metros. Ejes: `x` este/ancho, `y` norte/fondo, `z` arriba.

## Como biblioteca

```python
from finca3d import build, to_glb, to_stl, to_svg

mesh = build("beneficiadero() + tanque(x=7)")
print(mesh.inspect())          # triángulos, partes, tamaño, problemas
open("finca.glb", "wb").write(to_glb(mesh))
open("finca.stl", "wb").write(to_stl(mesh))
open("finca.svg", "w").write(to_svg(mesh, view="iso"))
```

## Render de verificación sin GPU

`to_svg` dibuja la malla con el algoritmo del pintor y sombreado por
normal, en vistas `iso`, `frente`, `lado` y `planta`. Sirve para que
una persona o un agente revise la pieza sin navegador ni tarjeta
gráfica, y cada polígono lleva el nombre de su parte.

## Estructura

```text
finca3d/
  core.py    malla, triángulos semánticos, primitivas geométricas, lint
  finca.py   casa, beneficiadero, tanque, cerca, vivero
  dsl.py     DSL por tubería con selectores semánticos
  export.py  STL binario y GLB propios
  render.py  SVG de verificación sin GPU (4 vistas)
  cli.py     línea de comandos, escritura atómica
tests/       pruebas con unittest (biblioteca estándar)
examples/    archivos .finca de ejemplo
```

## Pruebas

```bash
python3 -m unittest discover -s tests -v
```

## Estado y ruta

Versión 0.1.0: núcleo mínimo funcional y probado. Siguiente, según
necesidad real: más primitivas (sombrío, marquesina, despulpadora),
booleanas simples, exportación a los juegos de la casa y un MCP
compacto para agentes.

## Origen y créditos

Las ideas generales —lenguaje por tubería con selectores semánticos,
estricto por defecto, render de verificación sin GPU— se cosecharon
estudiando el proyecto [Sculta](https://github.com/wrong-nebula/sculta)
(GPL-3.0). **No se copió código**: Finca3D está escrito desde cero y
se publica bajo licencia MIT para poder usarse en productos propios.

## Licencia

MIT © 2026 Lucas Mateo Tabares Franco. Ver [LICENSE](LICENSE).
