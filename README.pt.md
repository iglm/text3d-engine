<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Text3D Engine

**Motor 3D universal, sem interface gráfica: modelos paramétricos a partir de uma linha de texto, com licença MIT.**

Autor: **Lucas Mateo Tabares Franco** · Engenheiro Agrônomo · Autor · Construtor de agentes verificáveis

O Text3D Engine cria modelos 3D paramétricos a partir de uma linha de texto,
sem interface gráfica, sem GPU e sem dependências. É um motor
universal: serve para jogos, impressão 3D, protótipos, agentes de IA
e qualquer produto que precise de geometria gerada por texto. As
primitivas que traz hoje (casa, beneficiadero, tanque, cerca, viveiro)
são só exemplos de partida, não o alcance do motor. Exporta **STL** para
impressão 3D e **GLB** (glTF 2.0) para jogos e visualizadores, e gera um
**SVG de verificação** para revisar a peça antes de usá-la.

Nasceu para jogos e produtos próprios de todo tipo: como o código é próprio
e a licença é MIT, pode ser usado em produtos comerciais sem
obrigação de abrir o código próprio.

## Por que Python

Python 3, só biblioteca padrão: está disponível no Ubuntu, não
instala nada, e sobra para geometria paramétrica, STL/GLB
binário com `struct` e SVG. Zero dependências = zero fricção para
agentes e para empacotar.

## Uso rápido

```bash
# Una casa con el techo azul, a GLB, con render de verificación
python3 -m text3d_engine "casa() | seleccionar(techo) | pintar(color=azul)" \
    -o casa.glb --render casa.svg --inspect

# Una escena completa desde un archivo de ejemplo
python3 -m text3d_engine --archivo examples/escena-ejemplo.text3d \
    -o escena.stl --render escena.svg
```

## O DSL por tubulação

A primeira etapa cria peças unidas com `+`; `x`, `y`, `z` posicionam cada
peça em metros. Depois, cada etapa separada por `|` transforma a
seleção ativa:

```text
casa(ancho=6, fondo=5) + tanque(x=-6, y=4) + vivero(y=8)
cerca(largo=12) | seleccionar(postes) | pintar(color=cafe)
vivero() | seleccionar(colinos) | escalar(z=1.4)
cerca(largo=4) | repetir(n=3, y=3) | rotar(grados=90)
```

Operações: `seleccionar`, `pintar`, `mover`, `escalar`, `rotar`,
`repetir`. Os seletores são semânticos: uma parte (`techo`,
`paredes`, `postes`, `colinos`, `tolva`, `camas_secado`...), uma
etiqueta (`vertical`, `horizontal`, `inclinado`) ou `todos`. Nada de
índices frágeis.

O parser é próprio e nunca avalia código: um DSL inválido ou uma malha
com problemas **não escreve nenhum arquivo** (estrito por padrão).

## Primitivas de exemplo

O motor é universal; estas primitivas de fazenda são o primeiro jogo
de exemplos e mostram o padrão para adicionar peças de qualquer
domínio (arquitetura, indústria, mobiliário, veículos...).

| Primitiva | Parâmetros | Partes selecionáveis |
|---|---|---|
| `casa` | `ancho`, `fondo`, `alto`, `techo` | paredes, telhado, porta, janelas, piso |
| `beneficiadero` | `ancho`, `fondo`, `alto`, `techo` | postes, telhado, tolva, tanque de fermentação, camas de secagem, piso |
| `tanque` | `radio`, `alto` | base, corpo, tampa, saída |
| `cerca` | `largo`, `alto`, `postes` | postes, travessas |
| `vivero` | `ancho`, `fondo`, `alto`, `filas` | postes, sombrite, canteiros, mudas |

Medidas em metros. Eixos: `x` leste/largura, `y` norte/profundidade, `z` para cima.

## Como biblioteca

```python
from text3d_engine import build, to_glb, to_stl, to_svg

mesh = build("beneficiadero() + tanque(x=7)")
print(mesh.inspect())          # triángulos, partes, tamaño, problemas
open("escena.glb", "wb").write(to_glb(mesh))
open("escena.stl", "wb").write(to_stl(mesh))
open("escena.svg", "w").write(to_svg(mesh, view="iso"))
```

## Renderização de verificação sem GPU

`to_svg` desenha a malha com o algoritmo do pintor e sombreamento por
normal, nas vistas `iso`, `frente`, `lado` e `planta`. Serve para que
uma pessoa ou um agente revise a peça sem navegador nem placa
gráfica, e cada polígono traz o nome da sua parte.

## Estrutura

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

## Testes

```bash
python3 -m unittest discover -s tests -v
```

## Estado e rota

Versão 0.1.0: núcleo mínimo funcional e testado. A seguir, conforme a
necessidade real: primitivas genéricas (caixa, cilindro, esfera, cone,
texto), mais domínios de exemplo, booleanas simples e um MCP compacto
para agentes.

## Origem e créditos

As ideias gerais —linguagem por tubulação com seletores semânticos,
estrito por padrão, renderização de verificação sem GPU— foram colhidas
estudando o projeto [Sculta](https://github.com/wrong-nebula/sculta)
(GPL-3.0). **Não se copiou código**: o Text3D Engine foi escrito do zero e
publica-se sob licença MIT para poder ser usado em produtos próprios.

<!-- donaciones-lucas-mateo -->
## Apoie este projeto

Este projeto é gratuito e de código aberto sob a sua licença, e continuará sendo. Se ele for útil para você e quiser apoiar o trabalho de Lucas Mateo Tabares Franco, pode fazer uma doação voluntária. Doar não é requisito para usá-lo, não compra recursos nem suporte, e não muda a licença.

- **Binance Pay ID (UID da Binance):** `73300140`

<details>
<summary>Doação com criptomoedas</summary>

- **USDT (rede BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (rede Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (rede Tron / TRC20; depósito mínimo >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Use apenas a rede indicada para cada ativo; enviar por outra rede pode causar a perda dos fundos.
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

## Licença

MIT © 2026 Lucas Mateo Tabares Franco. Ver [LICENSE](LICENSE).
