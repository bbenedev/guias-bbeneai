"""Comprueba que el laboratorio hace lo que dice el video. Corre: python3 -m unittest pruebas"""

import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path

import leer_registros
import pagina
import vpn
from amenaza import MENSAJES, revisar
from casa import Router
from cgnat import PUBLICA, quien
from clasificar import clasificar
from mapa import buscar
from proveedor_ve import RUTA, SITIO, pedido_http, primer_mensaje_https


class Laboratorio(unittest.TestCase):
    def test_bordes_de_los_rangos(self):
        for ip, esperado in {
            "172.15.255.255": "pública",
            "172.16.0.0": "privada",
            "172.31.255.255": "privada",
            "172.32.0.0": "pública",
            "100.63.255.255": "pública",
            "100.64.0.0": "compartida del proveedor (CGNAT)",
            "100.127.255.255": "compartida del proveedor (CGNAT)",
            "100.128.0.0": "pública",
        }.items():
            self.assertEqual(clasificar(ip), esperado, ip)

    def test_ip_mal_escrita(self):
        with self.assertRaises(ValueError):
            clasificar("192.168.1.999")

    def test_router(self):
        r = Router("203.0.113.24")
        a, b = r.sale("192.168.1.35", 50000), r.sale("192.168.1.36", 50000)
        self.assertEqual(a[0], b[0])
        self.assertNotEqual(a[1], b[1])
        self.assertEqual(r.entra(b[1]), ("192.168.1.36", 50000))
        self.assertIsNone(r.entra(45000))

    def test_cuaderno(self):
        self.assertEqual(len(quien(PUBLICA)), 4)
        self.assertEqual(len(quien(PUBLICA, "21:15")), 3)
        self.assertEqual(quien(PUBLICA, "21:15", 24810), ["Casa B"])
        self.assertEqual(quien(PUBLICA, "22:15", 24810), ["Casa D"])
        self.assertEqual(quien("203.0.113.24"), [])

    def test_mapa(self):
        self.assertEqual(buscar("203.0.113.1"), buscar("203.0.113.254"))
        self.assertIsNone(buscar("127.0.0.1"))

    def test_http_y_https(self):
        self.assertIn(RUTA.encode(), pedido_http())
        saludo = primer_mensaje_https()
        self.assertIn(SITIO.encode(), saludo)
        self.assertNotIn(RUTA.encode(), saludo)

    def test_amenazas(self):
        self.assertIn("privada", revisar(MENSAJES[0]))
        self.assertIn("zona", revisar(MENSAJES[1]))
        self.assertIn("en serio", revisar(MENSAJES[2]))
        self.assertIn("ni siquiera", revisar("Tu IP es 300.1.1.1"))

    def test_pagina_con_intermediario(self):
        """Usa conexiones reales dentro de esta computadora y un registro temporal."""
        original = pagina.REGISTRO
        with tempfile.TemporaryDirectory() as carpeta:
            pagina.REGISTRO = leer_registros.REGISTRO = Path(carpeta) / "a.jsonl"
            web = pagina.servidor(0)
            medio = vpn.ThreadingHTTPServer((vpn.INTERMEDIARIO, 0), vpn.Repetidor)
            vpn.Repetidor.destino = web.server_address
            try:
                for s in (web, medio):
                    threading.Thread(target=s.serve_forever, daemon=True).start()
                galleta = vpn.visitar(vpn.LUCIA, web.server_address)
                vpn.visitar(vpn.LUCIA, medio.server_address, galleta)
                directa, tapada = leer_registros.leer()
                self.assertEqual(directa["ip"], vpn.LUCIA)
                self.assertEqual(tapada["ip"], vpn.INTERMEDIARIO)
                self.assertEqual(directa["visitante"], tapada["visitante"])
                self.assertEqual(tapada["reenviado_por"], "")
            finally:
                for s in (web, medio):
                    s.shutdown()
                    s.server_close()
                pagina.REGISTRO = leer_registros.REGISTRO = original

    def test_solo_escucha_en_esta_computadora(self):
        web = pagina.servidor(0)
        self.assertEqual(web.server_address[0], "127.0.0.1")
        web.server_close()

    def test_todos_los_programas_corren(self):
        for nombre in "clasificar casa mapa cgnat proveedor_ve amenaza".split():
            r = subprocess.run([sys.executable, f"{nombre}.py"], capture_output=True)
            self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    unittest.main()
