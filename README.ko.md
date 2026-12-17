<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Text3D Engine

**그래픽 인터페이스 없는 범용 3D 엔진: 텍스트 한 줄에서 파라메트릭 모델, MIT 라이선스.**

저자: **Lucas Mateo Tabares Franco** · 농업 엔지니어 · 저자 · 검증 가능한 에이전트 제작자

Text3D Engine은 텍스트 한 줄에서 파라메트릭 3D 모델을 만듭니다.
그래픽 인터페이스도, GPU도, 의존성도 없습니다. 범용
엔진입니다: 게임, 3D 프린팅, 프로토타입, AI 에이전트,
그리고 텍스트로 생성되는 지오메트리가 필요한 모든 제품에 쓰입니다. 오늘
갖춘 프리미티브(집, 커피 가공 헛간, 탱크, 울타리, 묘포)는
시작 예시일 뿐 엔진의 범위가 아닙니다. 3D 프린팅용 **STL**과
게임 및 뷰어용 **GLB**(glTF 2.0)를 내보내고, 부품을 사용하기 전에
확인할 **검증용 SVG**를 생성합니다.

모든 종류의 게임과 자체 제품을 위해 태어났습니다: 코드가 자체 제작이고
라이선스가 MIT이므로, 자신의 코드를 열 의무 없이
상용 제품에 사용할 수 있습니다.

## 왜 Python인가

Python 3, 표준 라이브러리만: Ubuntu에서 사용할 수 있고, 아무것도
설치하지 않으며, 파라메트릭 지오메트리, `struct`를 이용한
바이너리 STL/GLB, SVG에 차고 넘칩니다. 의존성 제로 = 에이전트와
패키징에 마찰 제로입니다.

## 빠른 시작

```bash
# Una casa con el techo azul, a GLB, con render de verificación
python3 -m text3d_engine "casa() | seleccionar(techo) | pintar(color=azul)" \
    -o casa.glb --render casa.svg --inspect

# Una escena completa desde un archivo de ejemplo
python3 -m text3d_engine --archivo examples/escena-ejemplo.text3d \
    -o escena.stl --render escena.svg
```

## 파이프라인 DSL

첫 단계는 `+`로 이은 부품을 만듭니다. `x`, `y`, `z`가 각
부품을 미터 단위로 배치합니다. 이후 `|`로 구분된 각 단계가
활성 선택을 변환합니다:

```text
casa(ancho=6, fondo=5) + tanque(x=-6, y=4) + vivero(y=8)
cerca(largo=12) | seleccionar(postes) | pintar(color=cafe)
vivero() | seleccionar(colinos) | escalar(z=1.4)
cerca(largo=4) | repetir(n=3, y=3) | rotar(grados=90)
```

연산: `seleccionar`, `pintar`, `mover`, `escalar`, `rotar`,
`repetir`. 선택자는 의미적입니다: 부위(`techo`,
`paredes`, `postes`, `colinos`, `tolva`, `camas_secado`...),
라벨(`vertical`, `horizontal`, `inclinado`) 또는 `todos`. 깨지기 쉬운
인덱스는 없습니다.

파서는 자체 제작이며 코드를 절대 평가하지 않습니다: 잘못된 DSL이나 문제가 있는
메시는 **어떤 파일도 쓰지 않습니다**(기본값 엄격).

## 예시 프리미티브

엔진은 범용입니다. 이 농장 프리미티브들은 첫 번째
예시 집합으로, 모든 영역(건축, 산업, 가구, 차량...)의
부품을 추가하는 패턴을 보여줍니다.

| 프리미티브 | 매개변수 | 선택 가능한 부위 |
|---|---|---|
| `casa` | `ancho`, `fondo`, `alto`, `techo` | 벽, 지붕, 문, 창문, 바닥 |
| `beneficiadero` | `ancho`, `fondo`, `alto`, `techo` | 기둥, 지붕, 호퍼, 발효 탱크, 건조 베드, 바닥 |
| `tanque` | `radio`, `alto` | 받침, 몸체, 뚜껑, 출구 |
| `cerca` | `largo`, `alto`, `postes` | 기둥, 가로대 |
| `vivero` | `ancho`, `fondo`, `alto`, `filas` | 기둥, 차광막, 묘상, 묘목 |

치수는 미터 단위. 축: `x` 동/너비, `y` 북/깊이, `z` 위.

## 라이브러리로

```python
from text3d_engine import build, to_glb, to_stl, to_svg

mesh = build("beneficiadero() + tanque(x=7)")
print(mesh.inspect())          # triángulos, partes, tamaño, problemas
open("escena.glb", "wb").write(to_glb(mesh))
open("escena.stl", "wb").write(to_stl(mesh))
open("escena.svg", "w").write(to_svg(mesh, view="iso"))
```

## GPU 없는 검증 렌더링

`to_svg`는 화가 알고리즘과 법선 음영으로 메시를 그리며,
`iso`, `frente`, `lado`, `planta` 뷰가 있습니다. 사람이나
에이전트가 브라우저나 그래픽 카드 없이 부품을 확인하는 데 쓰이며,
각 다각형은 그 부위의 이름을 지닙니다.

## 구조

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

## 테스트

```bash
python3 -m unittest discover -s tests -v
```

## 상태와 경로

버전 0.1.0: 최소한으로 작동하고 테스트된 코어. 다음은 실제
필요에 따라: 범용 프리미티브(상자, 원기둥, 구, 원뿔,
텍스트), 더 많은 예시 영역, 단순한 불리언, 그리고 에이전트용
컴팩트 MCP.

## 출처와 크레딧

일반적인 아이디어—의미적 선택자를 가진 파이프라인 언어,
기본값 엄격, GPU 없는 검증 렌더링—는
[Sculta](https://github.com/wrong-nebula/sculta) 프로젝트
(GPL-3.0)를 연구해 거둔 것입니다. **코드는 복사하지 않았습니다**: Text3D Engine은 처음부터 작성되었고,
자체 제품에 사용할 수 있도록 MIT 라이선스로 공개됩니다.

<!-- donaciones-lucas-mateo -->
## 이 프로젝트 후원하기

이 프로젝트는 라이선스에 따라 무료 오픈 소스이며 앞으로도 그럴 것입니다. 유용하다고 느끼고 Lucas Mateo Tabares Franco의 작업을 후원하고 싶다면 자발적으로 기부할 수 있습니다. 기부는 사용 요건이 아니며, 기능이나 지원을 구매하지 않고, 라이선스를 변경하지 않습니다.

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>암호화폐 기부</summary>

- **USDT (BEP20 / BNB Smart Chain 네트워크):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin 네트워크):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 네트워크; 최소 입금 >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

각 자산에 표시된 네트워크만 사용하세요. 다른 네트워크로 보내면 자금을 잃을 수 있습니다.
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

## 라이선스

MIT © 2026 Lucas Mateo Tabares Franco. [LICENSE](LICENSE) 참조.
