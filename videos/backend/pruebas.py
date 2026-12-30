import unittest
import warnings

import archivos
import atacar
import rastro
from preparar import preparar
from tienda import seguridad
from tienda.datos import Datos
from tienda.errores import Error
from tienda.servicios import Servicios


def setUpModule():
    warnings.simplefilter("ignore", ResourceWarning)  # la tienda mala no cierra sus conexiones


class Ataques(unittest.TestCase):
    def test_mala_cae_y_buena_aguanta(self):
        m, b = atacar.correr()
        self.assertTrue(all(p for p, _ in m.values()), m)
        self.assertFalse(any(p for p, _ in b.values()), b)


    def test_archivos_y_enlaces(self):
        r = archivos.correr()
        self.assertTrue(all(p for p, _ in r["MALA"].values()), r)
        self.assertFalse(any(p for p, _ in r["BUENA"].values()), r)

    def test_el_registro_encuentra_la_falla_y_tapa_la_clave(self):
        (mensaje,) = rastro.correr()
        texto = rastro.REGISTRO.read_text()
        self.assertIn(mensaje[-8:] + " ERROR", texto)
        self.assertNotIn("gato123", texto)


class Reglas(unittest.TestCase):
    def setUp(self):
        self.s = Servicios(Datos(preparar("prueba.db", True)))

    def test_salir_corta_la_sesion(self):
        c = self.s.entrar("marcos@tienda.example", "luna-verde-47-tren")
        self.assertEqual(self.s.quien_es(c)["id"], 2)
        self.s.salir(c)
        with self.assertRaises(Error):
            self.s.quien_es(c)

    def test_el_dueno_ve_su_pedido(self):
        self.assertEqual(self.s.ver_pedido({"id": 1}, 1)["direccion"], "Calle Falsa 123")
        with self.assertRaises(Error) as e:
            self.s.ver_pedido({"id": 2}, 1)
        self.assertEqual(e.exception.codigo, 404)

    def test_cambio_de_clave_sirve_una_vez_y_corta_sesiones(self):
        sesion = self.s.entrar("marcos@tienda.example", "luna-verde-47-tren")
        codigo = self.s.pedir_cambio("marcos@tienda.example")
        self.s.cambiar_clave(codigo, "otra-clave-bien-larga")
        for f in (
            lambda: self.s.cambiar_clave(codigo, "tercera-clave-bien-larga"),
            lambda: self.s.quien_es(sesion),
            lambda: self.s.entrar("marcos@tienda.example", "luna-verde-47-tren"),
        ):
            with self.assertRaises(Error):
                f()
        self.assertTrue(self.s.entrar("marcos@tienda.example", "otra-clave-bien-larga"))
        self.assertIsNone(self.s.pedir_cambio("nadie@tienda.example"))

    def test_misma_clave_distinta_huella(self):
        a, b = seguridad.guardar_clave("repetida"), seguridad.guardar_clave("repetida")
        self.assertNotEqual(a, b)
        self.assertTrue(seguridad.clave_correcta("repetida", a))
        self.assertFalse(seguridad.clave_correcta("otra", a))


if __name__ == "__main__":
    unittest.main()
