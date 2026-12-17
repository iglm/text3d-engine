<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Text3D Engine

**Universelle 3D-Engine ohne grafische Oberfläche: parametrische Modelle aus einer Textzeile, unter MIT-Lizenz.**

Autor: **Lucas Mateo Tabares Franco** · Agraringenieur · Autor · Erbauer verifizierbarer Agenten

Text3D Engine erstellt parametrische 3D-Modelle aus einer Textzeile,
ohne grafische Oberfläche, ohne GPU und ohne Abhängigkeiten. Es ist eine
universelle Engine: Sie dient Spielen, 3D-Druck, Prototypen, KI-Agenten
und jedem Produkt, das textgenerierte Geometrie braucht. Die
Primitive, die sie heute mitbringt (Haus, Kaffeeverarbeitungsschuppen, Tank, Zaun, Baumschule),
sind nur Ausgangsbeispiele, nicht der Umfang der Engine. Sie exportiert **STL** für
3D-Druck und **GLB** (glTF 2.0) für Spiele und Viewer und erzeugt ein
**Verifikations-SVG**, um das Teil vor der Nutzung zu prüfen.

Sie entstand für Spiele und eigene Produkte aller Art: Da der Code eigen ist
und die Lizenz MIT, kann sie in kommerziellen Produkten genutzt werden, ohne
den eigenen Code öffnen zu müssen.

## Warum Python

Python 3, nur Standardbibliothek: Es ist auf Ubuntu verfügbar, installiert
nichts und reicht mehr als genug für parametrische Geometrie, binäres STL/GLB
mit `struct` und SVG. Null Abhängigkeiten = null Reibung für
Agenten und für das Verpacken.

## Schnellstart

```bash
# Una casa con el techo azul, a GLB, con render de verificación
python3 -m text3d_engine "casa() | seleccionar(techo) | pintar(color=azul)" \
    -o casa.glb --render casa.svg --inspect

# Una escena completa desde un archivo de ejemplo
python3 -m text3d_engine --archivo examples/escena-ejemplo.text3d \
    -o escena.stl --render escena.svg
```

## Die Pipeline-DSL

Die erste Stufe erstellt mit `+` verbundene Teile; `x`, `y`, `z` platzieren jedes
Teil in Metern. Danach verwandelt jede durch `|` getrennte Stufe die
aktive Auswahl:

```text
casa(ancho=6, fondo=5) + tanque(x=-6, y=4) + vivero(y=8)
cerca(largo=12) | seleccionar(postes) | pintar(color=cafe)
vivero() | seleccionar(colinos) | escalar(z=1.4)
cerca(largo=4) | repetir(n=3, y=3) | rotar(grados=90)
```

Operationen: `seleccionar`, `pintar`, `mover`, `escalar`, `rotar`,
`repetir`. Selektoren sind semantisch: ein Teil (`techo`,
`paredes`, `postes`, `colinos`, `tolva`, `camas_secado`...), eine
Markierung (`vertical`, `horizontal`, `inclinado`) oder `todos`. Keine
zerbrechlichen Indizes.

Der Parser ist eigen und wertet niemals Code aus: Eine ungültige DSL oder ein Netz
mit Problemen **schreibt gar keine Datei** (standardmäßig streng).

## Beispiel-Primitive

Die Engine ist universell; diese Hof-Primitive sind der erste Satz
von Beispielen und zeigen das Muster, um Teile aus jedem
Bereich hinzuzufügen (Architektur, Industrie, Möbel, Fahrzeuge...).

| Primitiv | Parameter | Auswählbare Teile |
|---|---|---|
| `casa` | `ancho`, `fondo`, `alto`, `techo` | Wände, Dach, Tür, Fenster, Boden |
| `beneficiadero` | `ancho`, `fondo`, `alto`, `techo` | Pfosten, Dach, Trichter, Gärtank, Trockenbetten, Boden |
| `tanque` | `radio`, `alto` | Basis, Körper, Deckel, Auslass |
| `cerca` | `largo`, `alto`, `postes` | Pfosten, Riegel |
| `vivero` | `ancho`, `fondo`, `alto`, `filas` | Pfosten, Schattentuch, Beete, Setzlinge |

Maße in Metern. Achsen: `x` Ost/Breite, `y` Nord/Tiefe, `z` nach oben.

## Als Bibliothek

```python
from text3d_engine import build, to_glb, to_stl, to_svg

mesh = build("beneficiadero() + tanque(x=7)")
print(mesh.inspect())          # triángulos, partes, tamaño, problemas
open("escena.glb", "wb").write(to_glb(mesh))
open("escena.stl", "wb").write(to_stl(mesh))
open("escena.svg", "w").write(to_svg(mesh, view="iso"))
```

## Verifikations-Rendering ohne GPU

`to_svg` zeichnet das Netz mit dem Maleralgorithmus und Schattierung nach
Normale, in den Ansichten `iso`, `frente`, `lado` und `planta`. Es dient dazu, dass
eine Person oder ein Agent das Teil ohne Browser oder Grafikkarte
prüft, und jedes Polygon trägt den Namen seines Teils.

## Struktur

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

## Stand und Weg

Version 0.1.0: minimaler funktionsfähiger und getesteter Kern. Als Nächstes, je nach
echtem Bedarf: generische Primitive (Box, Zylinder, Kugel, Kegel,
Text), mehr Beispielbereiche, einfache Booleans und ein kompaktes MCP
für Agenten.

## Herkunft und Credits

Die allgemeinen Ideen —Pipeline-Sprache mit semantischen Selektoren,
standardmäßig streng, Verifikations-Rendering ohne GPU— wurden durch das Studium des
Projekts [Sculta](https://github.com/wrong-nebula/sculta)
(GPL-3.0) geerntet. **Es wurde kein Code kopiert**: Text3D Engine ist von Grund auf geschrieben und
wird unter MIT-Lizenz veröffentlicht, um in eigenen Produkten genutzt werden zu können.

<!-- donaciones-lucas-mateo -->
## Dieses Projekt unterstützen

Dieses Projekt ist unter seiner Lizenz kostenlos und Open Source und wird es bleiben. Wenn es dir nützlich ist und du die Arbeit von Lucas Mateo Tabares Franco unterstützen möchtest, kannst du freiwillig spenden. Eine Spende ist keine Voraussetzung für die Nutzung, kauft keine Funktionen oder keinen Support und ändert die Lizenz nicht.

- **Binance Pay ID (Binance-UID):** `73300140`

<details>
<summary>Kryptowährungs-Spende</summary>

- **USDT (BEP20- / BNB-Smart-Chain-Netzwerk):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin-Netzwerk):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron- / TRC20-Netzwerk; Mindesteinzahlung >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Verwende nur das für jeden Vermögenswert angegebene Netzwerk; das Senden über ein anderes Netzwerk kann zum Verlust der Mittel führen.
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

## Lizenz

MIT © 2026 Lucas Mateo Tabares Franco. Siehe [LICENSE](LICENSE).
