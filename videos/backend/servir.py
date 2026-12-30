"""Prende las dos tiendas y la pantalla. Todo en 127.0.0.1; se corta con Ctrl+C."""

import functools
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import mala
from preparar import preparar
from tienda.api import crear
from tienda.datos import Datos
from tienda.servicios import Servicios

AQUI = Path(__file__).parent


class Pantalla(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def prender(servidor):
    threading.Thread(target=servidor.serve_forever, daemon=True).start()


if __name__ == "__main__":
    preparar("mala.db", False)
    prender(mala.servidor())
    prender(crear(Servicios(Datos(preparar("buena.db", True)))))
    carpeta = functools.partial(Pantalla, directory=AQUI / "pantalla")
    print("mala      http://127.0.0.1:8001\nbuena     http://127.0.0.1:8002\npantalla  http://127.0.0.1:5173")
    try:
        ThreadingHTTPServer(("127.0.0.1", 5173), carpeta).serve_forever()
    except KeyboardInterrupt:
        print("\napagadas")
