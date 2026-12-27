"""Dos usuarios y una página de administración. 401: no sé quién eres. 403: sé quién eres, pero no puedes."""
from http.server import BaseHTTPRequestHandler, HTTPServer
ROLES = {"llave-ana": "lectora", "llave-leo": "admin"}   # llaves de ejemplo
class S(BaseHTTPRequestHandler):
    def do_GET(self):
        llave = (self.headers.get("Authorization") or "").removeprefix("Bearer ")
        rol = ROLES.get(llave)
        if rol is None: codigo, texto = 401, "¿quién eres?"
        elif self.path == "/admin" and rol != "admin": codigo, texto = 403, "te conozco, pero aquí no entras"
        else: codigo, texto = 200, "adelante"
        c = (texto + "\n").encode(); self.send_response(codigo)
        if codigo == 401: self.send_header("WWW-Authenticate", "Bearer")
        self.send_header("Content-Length", str(len(c))); self.end_headers(); self.wfile.write(c)
    def log_message(self, *a): pass
HTTPServer(("127.0.0.1", 8044), S).serve_forever()
