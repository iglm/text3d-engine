import json
import struct
import unittest

from text3d_engine import build, to_glb, to_stl, to_svg
from text3d_engine.core import Mesh
from text3d_engine.primitives import beneficiadero, casa, cerca, tanque, vivero


class PrimitivasTest(unittest.TestCase):
    def test_todas_las_primitivas_son_validas(self):
        for factory in (casa, beneficiadero, tanque, cerca, vivero):
            mesh = factory()
            self.assertGreater(len(mesh), 10, factory.__name__)
            self.assertEqual(mesh.validate(), [], factory.__name__)

    def test_casa_tiene_partes_semanticas(self):
        parts = casa().inspect()["partes"]
        for part in ("paredes", "techo", "puerta", "ventanas", "piso"):
            self.assertIn(part, parts)

    def test_medidas_en_metros(self):
        mesh = casa(ancho=6, fondo=5, alto=2.8, techo=1.4)
        self.assertAlmostEqual(mesh.inspect()["tamano_m"][2], 4.2, places=3)

    def test_parametro_invalido(self):
        with self.assertRaises(ValueError):
            casa(ancho=0)


class DslTest(unittest.TestCase):
    def test_tuberia_con_union_y_mover(self):
        mesh = build("casa() + tanque() | mover(x=8)")
        self.assertEqual(mesh.validate(), [])
        self.assertGreater(mesh.bounds()[1][0], 8)

    def test_selector_semantico_solo_pinta_el_techo(self):
        mesh = build("casa() | seleccionar(techo) | pintar(color=azul)")
        for t in mesh.triangles:
            if t.part == "techo":
                self.assertEqual(t.color, "#2e6da4")
            elif t.part == "paredes":
                self.assertNotEqual(t.color, "#2e6da4")

    def test_selector_por_etiqueta(self):
        mesh = build("cerca() | seleccionar(vertical) | pintar(color=cafe)")
        pintados = [t for t in mesh.triangles if t.color == "#6b4a2f"]
        self.assertTrue(pintados)
        self.assertTrue(all("vertical" in t.tags for t in pintados))

    def test_repetir_y_rotar(self):
        mesh = build("cerca(largo=4) | repetir(n=3, y=3) | rotar(grados=90)")
        self.assertEqual(len(mesh), 3 * len(cerca(largo=4)))
        self.assertEqual(mesh.validate(), [])

    def test_selector_vacio_es_error(self):
        with self.assertRaises(ValueError):
            build("casa() | seleccionar(colinos)")

    def test_dsl_invalido_no_ejecuta_codigo(self):
        for source in ("__import__('os')", "casa(ancho=__import__('os'))",
                       "desconocida()", "casa() | borrar()"):
            with self.assertRaises(ValueError, msg=source):
                build(source)


class ExportTest(unittest.TestCase):
    def test_stl_binario(self):
        mesh = build("tanque()")
        data = to_stl(mesh)
        count = struct.unpack("<I", data[80:84])[0]
        self.assertEqual(count, len(mesh))
        self.assertEqual(len(data), 84 + 50 * count)

    def test_glb_valido(self):
        mesh = build("casa() + vivero() | mover(x=9)")
        data = to_glb(mesh)
        magic, version, total = struct.unpack("<4sII", data[:12])
        self.assertEqual((magic, version, total), (b"glTF", 2, len(data)))
        json_len, json_type = struct.unpack("<I4s", data[12:20])
        self.assertEqual(json_type, b"JSON")
        gltf = json.loads(data[20:20 + json_len])
        self.assertEqual(gltf["asset"]["version"], "2.0")
        self.assertTrue(gltf["meshes"][0]["primitives"])
        self.assertTrue(gltf["materials"])

    def test_no_exporta_malla_vacia(self):
        with self.assertRaises(ValueError):
            to_stl(Mesh())


class RenderTest(unittest.TestCase):
    def test_svg_todas_las_vistas(self):
        mesh = build("beneficiadero()")
        for view in ("iso", "frente", "lado", "planta"):
            svg = to_svg(mesh, view=view)
            self.assertIn("<svg", svg)
            self.assertIn("<polygon", svg)
            self.assertIn("triángulos", svg)

    def test_vista_invalida(self):
        with self.assertRaises(ValueError):
            to_svg(build("casa()"), view="arriba")


if __name__ == "__main__":
    unittest.main()
