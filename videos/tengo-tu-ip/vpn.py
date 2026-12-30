"""Un intermediario de juguete para ver qué cambia. NO es una VPN: no cifra nada."""

import http.client
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from leer_registros import leer
from pagina import servidor

# Todas son de tu computadora. En macOS hay que crear .10 y .20 antes de usarlas.
LUCIA = "127.0.0.10"
INTERMEDIARIO = "127.0.0.20"
VISTO = []  # lo que anota el intermediario


def visitar(desde, hacia, galleta="", delatar=""):
    """Abre la página saliendo desde una dirección elegida."""
    c = http.client.HTTPConnection(*hacia, source_address=(desde, 0), timeout=5)
    cabeceras = {"User-Agent": "Navegador de prueba"}
    if galleta:
        cabeceras["Cookie"] = galleta
    if delatar:
        cabeceras["X-Forwarded-For"] = delatar
    c.request("GET", "/", headers=cabeceras)
    r = c.getresponse()
    r.read()
    c.close()
    return r.getheader("Set-Cookie", "").split(";")[0]


class Repetidor(BaseHTTPRequestHandler):
    delata = False
    destino = ("127.0.0.1", 8000)

    def do_GET(self):
        VISTO.append((self.client_address[0], self.destino[0]))
        galleta = visitar(
            INTERMEDIARIO,
            self.destino,
            self.headers.get("Cookie", ""),
            self.client_address[0] if self.delata else "",
        )
        self.send_response(200)
        self.send_header("Set-Cookie", galleta)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *args):
        pass


def mostrar(titulo):
    v = leer()[-1]
    print(titulo)
    print(f"  IP {v['ip']} · navegador {v['visitante']}", end="")
    print(f" · reenviado por {v['reenviado_por'] or '(nada)'}")


if __name__ == "__main__":
    web = servidor(0)  # 0 = el sistema elige un puerto libre
    medio = ThreadingHTTPServer((INTERMEDIARIO, 0), Repetidor)
    Repetidor.destino = web.server_address
    for s in (web, medio):
        threading.Thread(target=s.serve_forever, daemon=True).start()

    galleta = visitar(LUCIA, web.server_address)
    mostrar("1. Lucía entra directo")
    visitar(LUCIA, medio.server_address)
    mostrar("2. Con intermediario y navegador limpio")
    visitar(LUCIA, medio.server_address, galleta)
    mostrar("3. Con intermediario y la misma cookie")
    Repetidor.delata = True
    visitar(LUCIA, medio.server_address)
    mostrar("4. Con un intermediario que la delata")
    print("\nEl intermediario anotó (quién, a dónde):", VISTO[0])

    web.shutdown()
    medio.shutdown()
