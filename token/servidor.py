"""Servidor de demostración: la misma cuenta con sesión guardada en el servidor y con JWT firmado (HS256)."""
import base64, hashlib, hmac, json, secrets, time
from http.server import BaseHTTPRequestHandler, HTTPServer
CLAVE = secrets.token_bytes(32); SESIONES = {}
b64 = lambda b: base64.urlsafe_b64encode(b).rstrip(b"=").decode()
de64 = lambda s: base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))
firma = lambda t: b64(hmac.new(CLAVE, t.encode(), hashlib.sha256).digest())
def crear_jwt(u):
    t = b64(json.dumps({"alg": "HS256", "typ": "JWT"}).encode()) + "." + b64(json.dumps({"sub": u, "rol": "lector", "exp": int(time.time()) + 900}).encode())
    return t + "." + firma(t)
def leer_jwt(tok):
    try:
        cab, dat, f = tok.split(".")
        if json.loads(de64(cab)).get("alg") != "HS256" or not hmac.compare_digest(f, firma(cab + "." + dat)): return None
        d = json.loads(de64(dat)); return d["sub"] if d["exp"] > time.time() else None
    except (ValueError, KeyError): return None
class S(BaseHTTPRequestHandler):
    def resp(self, c, o):
        b = json.dumps(o).encode(); self.send_response(c); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        if self.path == "/entrar":
            s = secrets.token_hex(8); SESIONES[s] = "ana"; return self.resp(200, {"sesion": s, "jwt": crear_jwt("ana")})
        if self.path == "/salir": SESIONES.pop(self.headers.get("X-Sesion"), None); return self.resp(200, {})
        self.resp(404, {})
    def do_GET(self):
        s, a = self.headers.get("X-Sesion"), self.headers.get("Authorization", "")
        u = SESIONES.get(s) if s else leer_jwt(a.removeprefix("Bearer "))
        self.resp(200 if u else 401, {"usuario": u})
    def log_message(self, *a): pass
if __name__ == "__main__": HTTPServer(("127.0.0.1", 8010), S).serve_forever()
