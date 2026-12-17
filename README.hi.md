<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Text3D Engine

**ग्राफ़िकल इंटरफ़ेस के बिना सार्वभौमिक 3D इंजन: पाठ की एक पंक्ति से पैरामीट्रिक मॉडल, MIT लाइसेंस के साथ।**

लेखक: **Lucas Mateo Tabares Franco** · कृषि अभियंता · लेखक · सत्यापन योग्य एजेंटों के निर्माता

Text3D Engine पाठ की एक पंक्ति से पैरामीट्रिक 3D मॉडल बनाता है,
बिना ग्राफ़िकल इंटरफ़ेस, बिना GPU और बिना निर्भरताओं के। यह एक
सार्वभौमिक इंजन है: यह खेलों, 3D प्रिंटिंग, प्रोटोटाइप, AI एजेंटों
और हर उस उत्पाद के काम आता है जिसे पाठ से उत्पन्न ज्यामिति चाहिए। आज यह जो
प्रिमिटिव लाता है (घर, कॉफ़ी प्रसंस्करण शेड, टैंक, बाड़, नर्सरी)
केवल शुरुआती उदाहरण हैं, इंजन का दायरा नहीं। यह 3D प्रिंटिंग के लिए **STL**
और खेलों व दर्शकों के लिए **GLB** (glTF 2.0) निर्यात करता है, और भाग को उपयोग करने से पहले
जाँचने के लिए एक **सत्यापन SVG** बनाता है।

यह हर प्रकार के खेलों और अपने उत्पादों के लिए जन्मा: क्योंकि कोड अपना है
और लाइसेंस MIT है, इसका उपयोग वाणिज्यिक उत्पादों में अपने कोड को
खोलने के दायित्व के बिना किया जा सकता है।

## Python क्यों

Python 3, केवल मानक लाइब्रेरी: यह Ubuntu पर उपलब्ध है, कुछ भी
स्थापित नहीं करता, और पैरामीट्रिक ज्यामिति, `struct` के साथ बाइनरी STL/GLB
और SVG के लिए आवश्यकता से अधिक है। शून्य निर्भरताएँ = एजेंटों और
पैकेजिंग के लिए शून्य घर्षण।

## त्वरित उपयोग

```bash
# Una casa con el techo azul, a GLB, con render de verificación
python3 -m text3d_engine "casa() | seleccionar(techo) | pintar(color=azul)" \
    -o casa.glb --render casa.svg --inspect

# Una escena completa desde un archivo de ejemplo
python3 -m text3d_engine --archivo examples/escena-ejemplo.text3d \
    -o escena.stl --render escena.svg
```

## पाइपलाइन DSL

पहला चरण `+` से जुड़े भाग बनाता है; `x`, `y`, `z` हर
भाग को मीटर में रखते हैं। फिर `|` से अलग किया गया हर चरण
सक्रिय चयन को बदलता है:

```text
casa(ancho=6, fondo=5) + tanque(x=-6, y=4) + vivero(y=8)
cerca(largo=12) | seleccionar(postes) | pintar(color=cafe)
vivero() | seleccionar(colinos) | escalar(z=1.4)
cerca(largo=4) | repetir(n=3, y=3) | rotar(grados=90)
```

संचालन: `seleccionar`, `pintar`, `mover`, `escalar`, `rotar`,
`repetir`। चयनकर्ता अर्थपूर्ण हैं: एक भाग (`techo`,
`paredes`, `postes`, `colinos`, `tolva`, `camas_secado`...), एक
लेबल (`vertical`, `horizontal`, `inclinado`) या `todos`। कोई
नाज़ुक इंडेक्स नहीं।

पार्सर अपना है और कभी कोड का मूल्यांकन नहीं करता: अमान्य DSL या समस्याओं वाली
मेश **कोई फ़ाइल नहीं लिखती** (डिफ़ॉल्ट रूप से सख़्त)।

## उदाहरण प्रिमिटिव

इंजन सार्वभौमिक है; ये खेत प्रिमिटिव उदाहरणों का पहला समूह हैं
और किसी भी क्षेत्र (वास्तुकला, उद्योग, फ़र्नीचर, वाहन...) के
भाग जोड़ने का पैटर्न दिखाते हैं।

| प्रिमिटिव | पैरामीटर | चयन योग्य भाग |
|---|---|---|
| `casa` | `ancho`, `fondo`, `alto`, `techo` | दीवारें, छत, दरवाज़ा, खिड़कियाँ, फ़र्श |
| `beneficiadero` | `ancho`, `fondo`, `alto`, `techo` | खंभे, छत, हॉपर, किण्वन टैंक, सुखाने की क्यारियाँ, फ़र्श |
| `tanque` | `radio`, `alto` | आधार, शरीर, ढक्कन, निकास |
| `cerca` | `largo`, `alto`, `postes` | खंभे, रेलें |
| `vivero` | `ancho`, `fondo`, `alto`, `filas` | खंभे, छाया कपड़ा, क्यारियाँ, पौधे |

माप मीटर में। अक्ष: `x` पूर्व/चौड़ाई, `y` उत्तर/गहराई, `z` ऊपर।

## लाइब्रेरी के रूप में

```python
from text3d_engine import build, to_glb, to_stl, to_svg

mesh = build("beneficiadero() + tanque(x=7)")
print(mesh.inspect())          # triángulos, partes, tamaño, problemas
open("escena.glb", "wb").write(to_glb(mesh))
open("escena.stl", "wb").write(to_stl(mesh))
open("escena.svg", "w").write(to_svg(mesh, view="iso"))
```

## GPU के बिना सत्यापन रेंडर

`to_svg` मेश को चित्रकार एल्गोरिथ्म और नॉर्मल के अनुसार छायांकन से बनाता है,
`iso`, `frente`, `lado` और `planta` दृश्यों में। यह किसी व्यक्ति या
एजेंट को ब्राउज़र या ग्राफ़िक्स कार्ड के बिना भाग जाँचने के काम आता है,
और हर बहुभुज अपने भाग का नाम लिए होता है।

## संरचना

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

## परीक्षण

```bash
python3 -m unittest discover -s tests -v
```

## स्थिति और मार्ग

संस्करण 0.1.0: न्यूनतम कार्यशील और परखा हुआ कोर। आगे, असली
आवश्यकता के अनुसार: सामान्य प्रिमिटिव (बॉक्स, बेलन, गोला, शंकु,
पाठ), अधिक उदाहरण क्षेत्र, सरल बूलियन और एजेंटों के लिए एक
कॉम्पैक्ट MCP।

## उत्पत्ति और श्रेय

सामान्य विचार —अर्थपूर्ण चयनकर्ताओं वाली पाइपलाइन भाषा,
डिफ़ॉल्ट रूप से सख़्त, GPU के बिना सत्यापन रेंडर— [Sculta](https://github.com/wrong-nebula/sculta)
परियोजना (GPL-3.0) का अध्ययन करके जुटाए गए। **कोड की नकल नहीं हुई**: Text3D Engine शून्य से लिखा गया है और
अपने उत्पादों में उपयोग हो सके इसलिए MIT लाइसेंस के तहत प्रकाशित है।

<!-- donaciones-lucas-mateo -->
## इस परियोजना का समर्थन करें

यह परियोजना अपने लाइसेंस के तहत मुफ़्त और ओपन सोर्स है, और ऐसी ही रहेगी। यदि यह आपको उपयोगी लगे और आप Lucas Mateo Tabares Franco के काम का समर्थन करना चाहें, तो आप स्वैच्छिक दान कर सकते हैं। दान करना इसके उपयोग की शर्त नहीं है, इससे सुविधाएँ या सहायता नहीं मिलती, और लाइसेंस नहीं बदलता।

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>क्रिप्टोकरेंसी दान</summary>

- **USDT (BEP20 / BNB Smart Chain नेटवर्क):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin नेटवर्क):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 नेटवर्क; न्यूनतम जमा >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

प्रत्येक संपत्ति के लिए दिखाए गए नेटवर्क का ही उपयोग करें; किसी अन्य नेटवर्क से भेजने पर धन खो सकता है।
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

## लाइसेंस

MIT © 2026 Lucas Mateo Tabares Franco। [LICENSE](LICENSE) देखें।
