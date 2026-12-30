"""La puerta: traduce HTTP a llamadas y revisa todo lo que entra."""

import json
import logging
import re
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .errores import Error

ORIGEN = "http://127.0.0.1:5173"  # el único frontend permitido
MAXIMO = 10_000  # bytes
log = logging.getLogger("tienda")


def revisar(datos, **campos):
    """Acepta solo los campos esperados, con su tipo y su largo."""
    if not isinstance(datos, dict) or set(datos) != set(campos):
        raise Error(422, "Campos esperados: " + ", ".join(campos))
    for nombre, (tipo, largo) in campos.items():
        v = datos[nombre]
        if type(v) is not tipo or (tipo is str and not 0 < len(v.strip()) <= largo):
            raise Error(422, f"Revisa el campo {nombre}")
    return datos


def crear(servicios, puerto=8002):
    class Api(BaseHTTPRequestHandler):
        timeout = 10

        def do_GET(self):
            self.atender("GET")

        def do_POST(self):
            self.atender("POST")

        def do_OPTIONS(self):
            self.responder(204, None)

        def atender(self, metodo):
            try:
                codigo, cuerpo, extra = self.ruta(metodo)
            except Error as e:
                codigo, cuerpo, extra = e.codigo, {"error": e.mensaje}, {}
            except Exception:
                log.exception("fallo en %s %s", metodo, self.path)  # el detalle queda en casa
                codigo, cuerpo, extra = 500, {"error": "Algo falló de nuestro lado"}, {}
            self.responder(codigo, cuerpo, extra)

        def ruta(self, metodo):
            if metodo == "POST" and self.headers.get("Origin", ORIGEN) != ORIGEN:
                raise Error(403, "Origen no permitido")
            if (metodo, self.path) == ("GET", "/salud"):
                return 200, {"ok": True}, {}
            if (metodo, self.path) == ("POST", "/registro"):
                d = revisar(self.json(), correo=(str, 200), clave=(str, 200))
                servicios.registrar(d["correo"], d["clave"])
                return 201, {"ok": True}, {}
            if (metodo, self.path) == ("POST", "/login"):
                d = revisar(self.json(), correo=(str, 200), clave=(str, 200))
                codigo = servicios.entrar(d["correo"], d["clave"])
                # En internet se agrega Secure: la cookie viaja solo por HTTPS.
                galleta = f"sesion={codigo}; HttpOnly; SameSite=Lax; Path=/; Max-Age=604800"
                return 200, {"ok": True}, {"Set-Cookie": galleta}

            usuario = servicios.quien_es(self.sesion())  # de aquí para abajo, con sesión
            if (metodo, self.path) == ("POST", "/salir"):
                servicios.salir(self.sesion())
                return 200, {"ok": True}, {"Set-Cookie": "sesion=; Path=/; Max-Age=0"}
            if metodo == "GET" and (m := re.fullmatch(r"/pedidos/(\d{1,12})", self.path)):
                return 200, servicios.ver_pedido(usuario, int(m[1])), {}
            if (metodo, self.path) == ("POST", "/pedidos"):
                d = revisar(self.json(), producto=(int, 0), direccion=(str, 200), llave=(str, 64))
                r = servicios.comprar(usuario, d["producto"], d["direccion"], d["llave"])
                return 200 if r["repetido"] else 201, r, {}
            raise Error(404, "Esa ruta no existe")

        def sesion(self):
            c = SimpleCookie(self.headers.get("Cookie", "")).get("sesion")
            return c.value if c else ""

        def json(self):
            largo = self.headers.get("Content-Length", "0")
            if not largo.isdigit() or int(largo) > MAXIMO:
                raise Error(413, "Pedido demasiado grande")
            if self.headers.get("Content-Type", "").split(";")[0] != "application/json":
                raise Error(415, "Solo se acepta JSON")
            try:
                return json.loads(self.rfile.read(int(largo)))
            except ValueError:
                raise Error(400, "JSON mal escrito") from None

        def responder(self, codigo, cuerpo, extra=None):
            b = b"" if cuerpo is None else json.dumps(cuerpo, ensure_ascii=False).encode()
            self.send_response(codigo)
            for k, v in {
                "Content-Type": "application/json; charset=utf-8",
                "X-Content-Type-Options": "nosniff",
                "Cache-Control": "no-store",
                "Access-Control-Allow-Origin": ORIGEN,
                "Access-Control-Allow-Credentials": "true",
                "Access-Control-Allow-Headers": "Content-Type",
                "Vary": "Origin",
                **(extra or {}),
            }.items():
                self.send_header(k, v)
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def log_message(self, *a):
            pass

    return ThreadingHTTPServer(("127.0.0.1", puerto), Api)
