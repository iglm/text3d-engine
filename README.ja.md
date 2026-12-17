<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Text3D Engine

**グラフィカルインターフェースのない汎用 3D エンジン：1 行のテキストからパラメトリックモデル、MIT ライセンス。**

著者：**Lucas Mateo Tabares Franco** · 農学技師 · 著者 · 検証可能なエージェントの構築者

Text3D Engine は 1 行のテキストからパラメトリックな 3D モデルを作成します。
グラフィカルインターフェースも GPU も依存関係もありません。これは
汎用エンジンです：ゲーム、3D プリント、プロトタイプ、AI エージェント、
そしてテキスト生成ジオメトリを必要とするあらゆる製品に使えます。今日
備えているプリミティブ（家、コーヒー加工小屋、タンク、フェンス、苗圃）は
出発点の例にすぎず、エンジンの範囲ではありません。3D プリント用に **STL**、
ゲームとビューア用に **GLB**（glTF 2.0）をエクスポートし、部品を使う前に
確認するための **検証用 SVG** を生成します。

あらゆる種類のゲームと自社製品のために生まれました：コードが自前で
ライセンスが MIT なので、自分のコードを開く義務なく
商用製品に使えます。

## なぜ Python か

Python 3、標準ライブラリのみ：Ubuntu で利用でき、何も
インストールせず、パラメトリックジオメトリ、`struct` による
バイナリ STL/GLB、SVG には十分すぎます。依存ゼロ = エージェントと
パッケージングにとって摩擦ゼロです。

## クイックスタート

```bash
# Una casa con el techo azul, a GLB, con render de verificación
python3 -m text3d_engine "casa() | seleccionar(techo) | pintar(color=azul)" \
    -o casa.glb --render casa.svg --inspect

# Una escena completa desde un archivo de ejemplo
python3 -m text3d_engine --archivo examples/escena-ejemplo.text3d \
    -o escena.stl --render escena.svg
```

## パイプライン DSL

最初の段階では `+` でつないだ部品を作成します。`x`、`y`、`z` が各
部品をメートル単位で配置します。その後、`|` で区切られた各段階が
アクティブな選択を変換します：

```text
casa(ancho=6, fondo=5) + tanque(x=-6, y=4) + vivero(y=8)
cerca(largo=12) | seleccionar(postes) | pintar(color=cafe)
vivero() | seleccionar(colinos) | escalar(z=1.4)
cerca(largo=4) | repetir(n=3, y=3) | rotar(grados=90)
```

操作：`seleccionar`、`pintar`、`mover`、`escalar`、`rotar`、
`repetir`。セレクタは意味的です：部位（`techo`、
`paredes`、`postes`、`colinos`、`tolva`、`camas_secado`…）、
ラベル（`vertical`、`horizontal`、`inclinado`）、または `todos`。壊れやすい
インデックスはありません。

パーサーは自前で、コードを決して評価しません：無効な DSL や問題のある
メッシュは **ファイルを一切書きません**（デフォルトで厳格）。

## 例のプリミティブ

エンジンは汎用です。これらの農場プリミティブは最初の
例のセットで、あらゆる領域（建築、産業、家具、車両…）の
部品を追加するパターンを示します。

| プリミティブ | パラメータ | 選択できる部位 |
|---|---|---|
| `casa` | `ancho`、`fondo`、`alto`、`techo` | 壁、屋根、ドア、窓、床 |
| `beneficiadero` | `ancho`、`fondo`、`alto`、`techo` | 柱、屋根、ホッパー、発酵タンク、乾燥ベッド、床 |
| `tanque` | `radio`、`alto` | 基部、本体、蓋、出口 |
| `cerca` | `largo`、`alto`、`postes` | 柱、横木 |
| `vivero` | `ancho`、`fondo`、`alto`、`filas` | 柱、遮光布、苗床、苗 |

寸法はメートル単位。軸：`x` 東／幅、`y` 北／奥行き、`z` 上。

## ライブラリとして

```python
from text3d_engine import build, to_glb, to_stl, to_svg

mesh = build("beneficiadero() + tanque(x=7)")
print(mesh.inspect())          # triángulos, partes, tamaño, problemas
open("escena.glb", "wb").write(to_glb(mesh))
open("escena.stl", "wb").write(to_stl(mesh))
open("escena.svg", "w").write(to_svg(mesh, view="iso"))
```

## GPU なしの検証レンダリング

`to_svg` は画家のアルゴリズムと法線によるシェーディングでメッシュを描き、
`iso`、`frente`、`lado`、`planta` のビューがあります。人や
エージェントがブラウザやグラフィックスカードなしで部品を確認するのに役立ち、
各ポリゴンはその部位の名前を持ちます。

## 構成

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

## テスト

```bash
python3 -m unittest discover -s tests -v
```

## 状態と道筋

バージョン 0.1.0：最小限で動作しテスト済みのコア。次は、実際の
必要に応じて：汎用プリミティブ（箱、円柱、球、円錐、
テキスト）、より多くの例の領域、単純なブール演算、そしてエージェント用の
コンパクトな MCP。

## 由来とクレジット

一般的なアイデア——意味的セレクタを持つパイプライン言語、
デフォルトで厳格、GPU なしの検証レンダリング——は
[Sculta](https://github.com/wrong-nebula/sculta) プロジェクト
（GPL-3.0）を研究して収穫しました。**コードはコピーしていません**：Text3D Engine はゼロから書かれ、
自社製品に使えるよう MIT ライセンスで公開されています。

<!-- donaciones-lucas-mateo -->
## このプロジェクトを支援する

このプロジェクトはそのライセンスの下で無料かつオープンソースであり、今後もそうあり続けます。役に立つと感じ、Lucas Mateo Tabares Franco の仕事を支援したい場合は、任意で寄付できます。寄付は使用の要件ではなく、機能やサポートを購入するものでもなく、ライセンスを変更するものでもありません。

- **Binance Pay ID（Binance UID）:** `73300140`

<details>
<summary>暗号資産による寄付</summary>

- **USDT（BEP20 / BNB Smart Chain ネットワーク）:** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC（Bitcoin ネットワーク）:** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX（Tron / TRC20 ネットワーク；最低入金 >0.99 TRX）:** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

各資産に示されたネットワークのみを使用してください。別のネットワークで送ると資金を失う可能性があります。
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

## ライセンス

MIT © 2026 Lucas Mateo Tabares Franco。[LICENSE](LICENSE) を参照。
