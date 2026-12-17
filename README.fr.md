<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

# Text3D Engine

**Moteur 3D universel, sans interface graphique : des modèles paramétriques depuis une ligne de texte, sous licence MIT.**

Auteur : **Lucas Mateo Tabares Franco** · Ingénieur agronome · Auteur · Constructeur d'agents vérifiables

Text3D Engine crée des modèles 3D paramétriques depuis une ligne de texte,
sans interface graphique, sans GPU et sans dépendances. C'est un moteur
universel : il sert aux jeux, à l'impression 3D, aux prototypes, aux agents d'IA
et à tout produit ayant besoin de géométrie générée par texte. Les
primitives qu'il apporte aujourd'hui (maison, hangar de traitement du café, réservoir, clôture, pépinière)
ne sont que des exemples de départ, pas la portée du moteur. Il exporte **STL** pour
l'impression 3D et **GLB** (glTF 2.0) pour les jeux et les visionneuses, et génère un
**SVG de vérification** pour examiner la pièce avant de l'utiliser.

Il est né pour les jeux et les produits maison de tout type : comme le code est propre
et la licence MIT, il peut servir dans des produits commerciaux sans
obligation d'ouvrir son propre code.

## Pourquoi Python

Python 3, bibliothèque standard seulement : il est disponible sous Ubuntu, n'installe
rien, et suffit largement pour la géométrie paramétrique, le STL/GLB
binaire avec `struct` et le SVG. Zéro dépendance = zéro friction pour
les agents et pour l'empaquetage.

## Usage rapide

```bash
# Una casa con el techo azul, a GLB, con render de verificación
python3 -m text3d_engine "casa() | seleccionar(techo) | pintar(color=azul)" \
    -o casa.glb --render casa.svg --inspect

# Una escena completa desde un archivo de ejemplo
python3 -m text3d_engine --archivo examples/escena-ejemplo.text3d \
    -o escena.stl --render escena.svg
```

## Le DSL par pipeline

La première étape crée des pièces unies par `+` ; `x`, `y`, `z` placent chaque
pièce en mètres. Ensuite, chaque étape séparée par `|` transforme la
sélection active :

```text
casa(ancho=6, fondo=5) + tanque(x=-6, y=4) + vivero(y=8)
cerca(largo=12) | seleccionar(postes) | pintar(color=cafe)
vivero() | seleccionar(colinos) | escalar(z=1.4)
cerca(largo=4) | repetir(n=3, y=3) | rotar(grados=90)
```

Opérations : `seleccionar`, `pintar`, `mover`, `escalar`, `rotar`,
`repetir`. Les sélecteurs sont sémantiques : une partie (`techo`,
`paredes`, `postes`, `colinos`, `tolva`, `camas_secado`...), une
étiquette (`vertical`, `horizontal`, `inclinado`) ou `todos`. Pas d'indices
fragiles.

Le parseur est maison et n'évalue jamais de code : un DSL invalide ou un maillage
avec des problèmes **n'écrit aucun fichier** (strict par défaut).

## Primitives d'exemple

Le moteur est universel ; ces primitives de ferme sont le premier jeu
d'exemples et montrent le motif pour ajouter des pièces de tout
domaine (architecture, industrie, mobilier, véhicules...).

| Primitive | Paramètres | Parties sélectionnables |
|---|---|---|
| `casa` | `ancho`, `fondo`, `alto`, `techo` | murs, toit, porte, fenêtres, sol |
| `beneficiadero` | `ancho`, `fondo`, `alto`, `techo` | poteaux, toit, trémie, cuve de fermentation, lits de séchage, sol |
| `tanque` | `radio`, `alto` | base, corps, couvercle, sortie |
| `cerca` | `largo`, `alto`, `postes` | poteaux, lisses |
| `vivero` | `ancho`, `fondo`, `alto`, `filas` | poteaux, toile d'ombrage, planches, plants |

Mesures en mètres. Axes : `x` est/largeur, `y` nord/profondeur, `z` vers le haut.

## Comme bibliothèque

```python
from text3d_engine import build, to_glb, to_stl, to_svg

mesh = build("beneficiadero() + tanque(x=7)")
print(mesh.inspect())          # triángulos, partes, tamaño, problemas
open("escena.glb", "wb").write(to_glb(mesh))
open("escena.stl", "wb").write(to_stl(mesh))
open("escena.svg", "w").write(to_svg(mesh, view="iso"))
```

## Rendu de vérification sans GPU

`to_svg` dessine le maillage avec l'algorithme du peintre et un ombrage par
normale, en vues `iso`, `frente`, `lado` et `planta`. Il permet à une
personne ou à un agent d'examiner la pièce sans navigateur ni carte
graphique, et chaque polygone porte le nom de sa partie.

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

## État et route

Version 0.1.0 : noyau minimal fonctionnel et testé. Ensuite, selon le
besoin réel : primitives génériques (boîte, cylindre, sphère, cône,
texte), plus de domaines d'exemple, des booléens simples et un MCP compact
pour les agents.

## Origine et crédits

Les idées générales —langage par pipeline avec sélecteurs sémantiques,
strict par défaut, rendu de vérification sans GPU— ont été récoltées en
étudiant le projet [Sculta](https://github.com/wrong-nebula/sculta)
(GPL-3.0). **Aucun code n'a été copié** : Text3D Engine est écrit de zéro et
publié sous licence MIT pour pouvoir servir dans des produits maison.

<!-- donaciones-lucas-mateo -->
## Soutenir ce projet

Ce projet est gratuit et open source sous sa licence, et il le restera. Si vous le trouvez utile et souhaitez soutenir le travail de Lucas Mateo Tabares Franco, vous pouvez faire un don volontaire. Le don n'est pas requis pour l'utiliser, n'achète ni fonctionnalités ni support, et ne change pas la licence.

- **Binance Pay ID (UID Binance):** `73300140`

<details>
<summary>Don en cryptomonnaies</summary>

- **USDT (réseau BEP20 / BNB Smart Chain):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (réseau Bitcoin):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (réseau Tron / TRC20 ; dépôt minimum >0,99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

Utilisez uniquement le réseau indiqué pour chaque actif ; un envoi sur un autre réseau peut entraîner la perte des fonds.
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

## Licence

MIT © 2026 Lucas Mateo Tabares Franco. Voir [LICENSE](LICENSE).
