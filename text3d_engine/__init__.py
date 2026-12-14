"""Text3D Engine: motor 3D universal sin interfaz, licencia MIT.

Autor: Lucas Mateo Tabares Franco.
"""
from .core import Mesh, Triangle, color_hex
from .dsl import build
from .export import to_glb, to_stl
from .primitives import PRIMITIVES, beneficiadero, casa, cerca, tanque, vivero
from .render import to_svg

__version__ = "0.1.0"
__all__ = [
    "Mesh", "Triangle", "color_hex", "build", "to_glb", "to_stl",
    "to_svg", "PRIMITIVES", "casa", "beneficiadero", "tanque",
    "cerca", "vivero", "__version__",
]
