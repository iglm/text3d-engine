<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Text3D Engine

**Motor 3D universal, sin interfaz gráfica: modelos paramétricos desde una línea de texto, con licencia MIT.**

Autor: **Lucas Mateo Tabares Franco** · Ingeniero Agrónomo · Autor · Constructor de agentes verificables

Text3D Engine crea modelos 3D paramétricos desde una línea de texto,
sin interfaz gráfica, sin GPU y sin dependencias. Es un motor
universal: sirve para juegos, impresión 3D, prototipos, agentes de IA
y cualquier producto que necesite geometría generada por texto. Las
primitivas que trae hoy (casa, beneficiadero, tanque, cerca, vivero)
son solo ejemplos de partida, no el alcance del motor. Exporta **STL** para
impresión 3D y **GLB** (glTF 2.0) para juegos y visores, y genera un
**SVG de verificación** para revisar la pieza antes de usarla.

Nació para juegos y productos propios de todo tipo: como el código es propio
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
python3 -m text3d_engine "casa() | seleccionar(techo) | pintar(color=azul)" \
    -o casa.glb --render casa.svg --inspect

# Una escena completa desde un archivo de ejemplo
python3 -m text3d_engine --archivo examples/escena-ejemplo.text3d \
    -o escena.stl --render escena.svg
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

## Primitivas de ejemplo

El motor es universal; estas primitivas de finca son el primer juego
de ejemplos y muestran el patrón para agregar piezas de cualquier
dominio (arquitectura, industria, mobiliario, vehículos...).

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
from text3d_engine import build, to_glb, to_stl, to_svg

mesh = build("beneficiadero() + tanque(x=7)")
print(mesh.inspect())          # triángulos, partes, tamaño, problemas
open("escena.glb", "wb").write(to_glb(mesh))
open("escena.stl", "wb").write(to_stl(mesh))
open("escena.svg", "w").write(to_svg(mesh, view="iso"))
```

## Render de verificación sin GPU

`to_svg` dibuja la malla con el algoritmo del pintor y sombreado por
normal, en vistas `iso`, `frente`, `lado` y `planta`. Sirve para que
una persona o un agente revise la pieza sin navegador ni tarjeta
gráfica, y cada polígono lleva el nombre de su parte.

## Estructura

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

## Pruebas

```bash
python3 -m unittest discover -s tests -v
```

## Estado y ruta

Versión 0.1.0: núcleo mínimo funcional y probado. Siguiente, según
necesidad real: primitivas genéricas (caja, cilindro, esfera, cono,
texto), más dominios de ejemplo, booleanas simples y un MCP compacto
para agentes.

## Origen y créditos

Las ideas generales —lenguaje por tubería con selectores semánticos,
estricto por defecto, render de verificación sin GPU— se cosecharon
estudiando el proyecto [Sculta](https://github.com/wrong-nebula/sculta)
(GPL-3.0). **No se copió código**: Text3D Engine está escrito desde cero y
se publica bajo licencia MIT para poder usarse en productos propios.

<!-- donaciones-lucas-mateo -->
## Apoya este proyecto

Este proyecto es gratuito y de código abierto bajo su licencia, y seguirá siéndolo. Si te resulta útil y quieres apoyar el trabajo de Lucas Mateo Tabares Franco, puedes hacer una donación voluntaria. Donar no es requisito para usarlo, no compra funciones ni soporte, y no cambia la licencia.

- **Binance Pay ID (UID de Binance):** `73300140`

<details>
<summary>Donación con criptomonedas</summary>

- **USDT (red BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (red Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (red Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Usa únicamente la red indicada para cada activo; enviar por otra red puede causar la pérdida de los fondos.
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

## Licencia

MIT © 2026 Lucas Mateo Tabares Franco. Ver [LICENSE](LICENSE).
