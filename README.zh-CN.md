<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Text3D Engine

**通用 3D 引擎，没有图形界面：用一行文本生成参数化模型，采用 MIT 许可证。**

作者：**Lucas Mateo Tabares Franco** · 农艺工程师 · 作者 · 可验证智能体的构建者

Text3D Engine 用一行文本创建参数化 3D 模型，
没有图形界面、没有 GPU、没有依赖。它是一个
通用引擎：可用于游戏、3D 打印、原型、AI 智能体，
以及任何需要文本生成几何体的产品。它今天带来的
图元（房屋、咖啡加工棚、水箱、围栏、苗圃）
只是起始示例，不是引擎的范围。它导出用于 3D 打印的 **STL**
和用于游戏与查看器的 **GLB**（glTF 2.0），并生成
**验证用 SVG**，以便在使用零件前检查它。

它为各种游戏和自有产品而生：由于代码是自有的、
许可证是 MIT，它可以用在商业产品中，
无需开放自己的代码。

## 为什么用 Python

Python 3，仅用标准库：它在 Ubuntu 上可用，不安装
任何东西，而且足以处理参数化几何体、用 `struct` 生成的
二进制 STL/GLB 和 SVG。零依赖 = 对智能体和打包
零摩擦。

## 快速开始

```bash
# Una casa con el techo azul, a GLB, con render de verificación
python3 -m text3d_engine "casa() | seleccionar(techo) | pintar(color=azul)" \
    -o casa.glb --render casa.svg --inspect

# Una escena completa desde un archivo de ejemplo
python3 -m text3d_engine --archivo examples/escena-ejemplo.text3d \
    -o escena.stl --render escena.svg
```

## 管道 DSL

第一阶段用 `+` 连接创建零件；`x`、`y`、`z` 以米为单位
放置每个零件。之后，每个由 `|` 分隔的阶段都会变换
当前选择：

```text
casa(ancho=6, fondo=5) + tanque(x=-6, y=4) + vivero(y=8)
cerca(largo=12) | seleccionar(postes) | pintar(color=cafe)
vivero() | seleccionar(colinos) | escalar(z=1.4)
cerca(largo=4) | repetir(n=3, y=3) | rotar(grados=90)
```

操作：`seleccionar`、`pintar`、`mover`、`escalar`、`rotar`、
`repetir`。选择器是语义化的：一个部位（`techo`、
`paredes`、`postes`、`colinos`、`tolva`、`camas_secado`……）、一个
标签（`vertical`、`horizontal`、`inclinado`）或 `todos`。没有
脆弱的索引。

解析器是自有的，永不求值代码：无效的 DSL 或有问题的网格
**不会写入任何文件**（默认严格）。

## 示例图元

引擎是通用的；这些农场图元是第一组
示例，展示了添加任何领域零件的模式
（建筑、工业、家具、车辆……）。

| 图元 | 参数 | 可选择部位 |
|---|---|---|
| `casa` | `ancho`、`fondo`、`alto`、`techo` | 墙、屋顶、门、窗、地板 |
| `beneficiadero` | `ancho`、`fondo`、`alto`、`techo` | 柱、屋顶、料斗、发酵罐、晾晒床、地板 |
| `tanque` | `radio`、`alto` | 底座、主体、盖、出水口 |
| `cerca` | `largo`、`alto`、`postes` | 柱、横杆 |
| `vivero` | `ancho`、`fondo`、`alto`、`filas` | 柱、遮阳布、苗床、幼苗 |

尺寸以米为单位。坐标轴：`x` 东/宽，`y` 北/深，`z` 上。

## 作为库使用

```python
from text3d_engine import build, to_glb, to_stl, to_svg

mesh = build("beneficiadero() + tanque(x=7)")
print(mesh.inspect())          # triángulos, partes, tamaño, problemas
open("escena.glb", "wb").write(to_glb(mesh))
open("escena.stl", "wb").write(to_stl(mesh))
open("escena.svg", "w").write(to_svg(mesh, view="iso"))
```

## 无 GPU 的验证渲染

`to_svg` 用画家算法和按法线着色绘制网格，
有 `iso`、`frente`、`lado` 和 `planta` 视图。它让人
或智能体无需浏览器或显卡就能检查零件，
且每个多边形都带有其部位的名称。

## 结构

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

## 测试

```bash
python3 -m unittest discover -s tests -v
```

## 状态与路线

0.1.0 版：最小可用且已测试的核心。接下来，根据
真实需求：通用图元（盒子、圆柱、球体、圆锥、
文本）、更多示例领域、简单布尔运算，以及供智能体使用的
紧凑 MCP。

## 来源与致谢

总体想法——带语义选择器的管道语言、
默认严格、无 GPU 的验证渲染——是通过研究
[Sculta](https://github.com/wrong-nebula/sculta) 项目
（GPL-3.0）收获的。**没有复制代码**：Text3D Engine 是从零编写的，
并以 MIT 许可证发布，以便用在自有产品中。

<!-- donaciones-lucas-mateo -->
## 支持这个项目

本项目在其许可证下免费且开源，并将一直如此。如果你觉得它有用，并想支持 Lucas Mateo Tabares Franco 的工作，可以自愿捐赠。捐赠不是使用它的必要条件，不会购买功能或支持，也不会改变许可证。

- **Binance Pay ID（Binance UID）:** `73300140`

<details>
<summary>加密货币捐赠</summary>

- **USDT（BEP20 / BNB Smart Chain 网络）:** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin 网络）:** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 网络；最低存款 >0.99 TRX）:** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

请仅使用每个资产所示的网络；通过其他网络发送可能导致资金损失。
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

## 许可证

MIT © 2026 Lucas Mateo Tabares Franco。见 [LICENSE](LICENSE)。
