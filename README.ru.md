<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Text3D Engine

**Универсальный 3D-движок без графического интерфейса: параметрические модели из одной строки текста, под лицензией MIT.**

Автор: **Lucas Mateo Tabares Franco** · Инженер-агроном · Автор · Создатель проверяемых агентов

Text3D Engine создаёт параметрические 3D-модели из одной строки текста,
без графического интерфейса, без GPU и без зависимостей. Это
универсальный движок: он служит играм, 3D-печати, прототипам, ИИ-агентам
и любому продукту, которому нужна геометрия, генерируемая из текста.
Примитивы, которые он приносит сегодня (дом, навес обработки кофе, бак, забор, питомник),
— лишь стартовые примеры, а не объём движка. Он экспортирует **STL** для
3D-печати и **GLB** (glTF 2.0) для игр и просмотрщиков и генерирует
**проверочный SVG**, чтобы осмотреть деталь перед использованием.

Он родился для игр и собственных продуктов всякого рода: поскольку код собственный,
а лицензия MIT, его можно использовать в коммерческих продуктах без
обязанности открывать собственный код.

## Почему Python

Python 3, только стандартная библиотека: он доступен в Ubuntu, ничего не
устанавливает и с избытком хватает для параметрической геометрии, бинарных STL/GLB
с `struct` и SVG. Ноль зависимостей = ноль трения для
агентов и для упаковки.

## Быстрый старт

```bash
# Una casa con el techo azul, a GLB, con render de verificación
python3 -m text3d_engine "casa() | seleccionar(techo) | pintar(color=azul)" \
    -o casa.glb --render casa.svg --inspect

# Una escena completa desde un archivo de ejemplo
python3 -m text3d_engine --archivo examples/escena-ejemplo.text3d \
    -o escena.stl --render escena.svg
```

## Конвейерный DSL

Первый этап создаёт детали, соединённые `+`; `x`, `y`, `z` размещают каждую
деталь в метрах. Затем каждый этап, разделённый `|`, преобразует
активное выделение:

```text
casa(ancho=6, fondo=5) + tanque(x=-6, y=4) + vivero(y=8)
cerca(largo=12) | seleccionar(postes) | pintar(color=cafe)
vivero() | seleccionar(colinos) | escalar(z=1.4)
cerca(largo=4) | repetir(n=3, y=3) | rotar(grados=90)
```

Операции: `seleccionar`, `pintar`, `mover`, `escalar`, `rotar`,
`repetir`. Селекторы семантические: часть (`techo`,
`paredes`, `postes`, `colinos`, `tolva`, `camas_secado`...),
метка (`vertical`, `horizontal`, `inclinado`) или `todos`. Никаких
хрупких индексов.

Парсер собственный и никогда не выполняет код: недействительный DSL или сетка
с проблемами **не записывает ни одного файла** (строго по умолчанию).

## Примерные примитивы

Движок универсален; эти фермерские примитивы — первый набор
примеров и показывают шаблон добавления деталей из любой
области (архитектура, промышленность, мебель, транспорт...).

| Примитив | Параметры | Выбираемые части |
|---|---|---|
| `casa` | `ancho`, `fondo`, `alto`, `techo` | стены, крыша, дверь, окна, пол |
| `beneficiadero` | `ancho`, `fondo`, `alto`, `techo` | столбы, крыша, бункер, бак ферментации, сушильные грядки, пол |
| `tanque` | `radio`, `alto` | основание, корпус, крышка, выход |
| `cerca` | `largo`, `alto`, `postes` | столбы, перекладины |
| `vivero` | `ancho`, `fondo`, `alto`, `filas` | столбы, затеняющая ткань, грядки, саженцы |

Размеры в метрах. Оси: `x` восток/ширина, `y` север/глубина, `z` вверх.

## Как библиотека

```python
from text3d_engine import build, to_glb, to_stl, to_svg

mesh = build("beneficiadero() + tanque(x=7)")
print(mesh.inspect())          # triángulos, partes, tamaño, problemas
open("escena.glb", "wb").write(to_glb(mesh))
open("escena.stl", "wb").write(to_stl(mesh))
open("escena.svg", "w").write(to_svg(mesh, view="iso"))
```

## Проверочный рендер без GPU

`to_svg` рисует сетку алгоритмом художника и затенением по
нормали, в видах `iso`, `frente`, `lado` и `planta`. Он служит тому, чтобы
человек или агент осмотрел деталь без браузера и видеокарты,
и каждый полигон несёт имя своей части.

## Структура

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

## Тесты

```bash
python3 -m unittest discover -s tests -v
```

## Состояние и путь

Версия 0.1.0: минимальное рабочее и проверенное ядро. Дальше, по
реальной нужде: общие примитивы (коробка, цилиндр, сфера, конус,
текст), больше примерных областей, простые булевы операции и компактный MCP
для агентов.

## Происхождение и кредиты

Общие идеи —конвейерный язык с семантическими селекторами,
строго по умолчанию, проверочный рендер без GPU— были собраны при изучении
проекта [Sculta](https://github.com/wrong-nebula/sculta)
(GPL-3.0). **Код не копировался**: Text3D Engine написан с нуля и
публикуется под лицензией MIT, чтобы его можно было использовать в собственных продуктах.

<!-- donaciones-lucas-mateo -->
## Поддержать этот проект

Этот проект бесплатен и имеет открытый исходный код по своей лицензии и останется таким. Если он полезен вам и вы хотите поддержать работу Lucas Mateo Tabares Franco, вы можете сделать добровольное пожертвование. Пожертвование не требуется для использования, не покупает функции или поддержку и не меняет лицензию.

- **Binance Pay ID (UID Binance):** `73300140`

<details>
<summary>Пожертвование криптовалютой</summary>

- **USDT (сеть BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (сеть Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (сеть Tron / TRC20; минимальный депозит >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Используйте только сеть, указанную для каждого актива; отправка по другой сети может привести к потере средств.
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

## Лицензия

MIT © 2026 Lucas Mateo Tabares Franco. См. [LICENSE](LICENSE).
