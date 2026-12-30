"""Tres ataques con archivos y enlaces, contra una versión mala y una buena. Todo queda en esta computadora."""

import secrets
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen

FOTOS = Path(__file__).parent.resolve() / "fotos"
SITIOS = {"fotos.tienda.example"}  # los únicos sitios que visitamos
PNG = b"\x89PNG\r\n\x1a\n"  # así empieza todo archivo PNG
MAXIMO = 2_000_000  # bytes


class Mala:
    def ver(self, nombre):
        return open(f"{FOTOS}/{nombre}", "rb").read()

    def subir(self, nombre, datos):
        (FOTOS / nombre).write_bytes(datos)
        return nombre

    def vista_previa(self, enlace):
        return urlopen(enlace, timeout=2).read()


class Buena:
    def ver(self, nombre):
        ruta = (FOTOS / nombre).resolve()
        if not ruta.is_relative_to(FOTOS) or not ruta.is_file():
            raise ValueError("Esa foto no existe")
        return ruta.read_bytes()

    def subir(self, nombre, datos):
        if len(datos) > MAXIMO or not datos.startswith(PNG):
            raise ValueError("Solo fotos PNG de hasta 2 MB")
        nuevo = secrets.token_hex(8) + ".png"  # el nombre lo ponemos nosotros
        (FOTOS / nuevo).write_bytes(datos)
        return nuevo

    def vista_previa(self, enlace):
        u = urlsplit(enlace)
        if u.scheme != "https" or u.hostname not in SITIOS:
            raise ValueError("Ese sitio no está en la lista")
        return urlopen(enlace, timeout=2).read()


class Panel(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"PANEL INTERNO: 3 administradores")

    def log_message(self, *a):
        pass


def correr():
    secreto = FOTOS.parent / "datos" / "secretos.txt"
    secreto.parent.mkdir(exist_ok=True)
    secreto.write_text("CLAVE_DE_LA_BASE=inventada-123")
    panel = HTTPServer(("127.0.0.1", 0), Panel)
    threading.Thread(target=panel.serve_forever, daemon=True).start()
    ataques = {
        "Leer un archivo de afuera": lambda t: t.ver("../datos/secretos.txt"),
        "Subir una página como foto": lambda t: t.subir("gato.png", b"<script>robar()</script>"),
        "Hacer que visite el panel": lambda t: t.vista_previa(f"http://127.0.0.1:{panel.server_port}/"),
    }
    r = {}
    for tienda in (Mala(), Buena()):
        r[type(tienda).__name__.upper()] = f = {}
        for nombre, atacar in ataques.items():
            try:
                x = atacar(tienda)
                f[nombre] = (True, x.decode() if isinstance(x, bytes) else f"guardada como {x}")
            except ValueError as e:
                f[nombre] = (False, str(e))
    panel.shutdown()
    panel.server_close()
    (FOTOS / "gato.png").unlink()
    return r


if __name__ == "__main__":
    for tienda, filas in correr().items():
        print(tienda)
        for nombre, (paso, detalle) in filas.items():
            print(f"  {'PASÓ' if paso else 'FRENADO':8} {nombre:28} {detalle}")
        print(f"  {sum(p for p, _ in filas.values())} de {len(filas)} ataques pasaron\n")
