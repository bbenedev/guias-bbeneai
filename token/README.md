# TOKEN — Sesión y JWT: qué pasa al salir

Solo necesitas Python 3.

## `servidor.py`
```python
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
```

## `cliente.py`
```python
"""Entra, pide el perfil, cierra sesión y vuelve a pedirlo con los mismos datos. 'leer' y 'alterar' prueban el token."""
import base64, json, sys, urllib.error, urllib.request
U = "http://127.0.0.1:8010"; T = {200: "200 entra", 401: "401 rechazado"}
def pide(r, cab={}, post=False):
    q = urllib.request.Request(U + r, headers=cab, method="POST" if post else "GET")
    try:
        with urllib.request.urlopen(q) as x: return x.status, json.load(x)
    except urllib.error.HTTPError as e: return e.code, {}
d = pide("/entrar", post=True)[1]; ses = {"X-Sesion": d["sesion"]}; jwt = lambda t: {"Authorization": "Bearer " + t}
cab, dat, fir = d["jwt"].split("."); claro = json.loads(base64.urlsafe_b64decode(dat + "=" * (-len(dat) % 4)))
modo = sys.argv[1]
if modo == "entrar": print("sesión:", d["sesion"]); print("jwt:", d["jwt"])
if modo == "leer": print("sin la clave se lee:"); print(json.dumps(claro, indent=1))
if modo == "alterar":
    claro["rol"] = "admin"; falso = base64.urlsafe_b64encode(json.dumps(claro).encode()).rstrip(b"=").decode()
    print("original:", T[pide("/perfil", jwt(d["jwt"]))[0]]); print("rol cambiado:", T[pide("/perfil", jwt(f"{cab}.{falso}.{fir}"))[0]])
if modo == "salir":
    for m in ("antes", "después"):
        print(f"{m} de salir"); print("  sesión:", T[pide("/perfil", ses)[0]]); print("  jwt:   ", T[pide("/perfil", jwt(d["jwt"]))[0]])
        pide("/salir", ses, True)
```

## Córrelo
En una terminal: `python3 servidor.py`. En otra:
```bash
python3 cliente.py leer      # el contenido se lee sin la clave
python3 cliente.py alterar   # cambiar el rol rompe la firma: 401
python3 cliente.py salir     # la sesión da 401; el JWT sigue en 200
```
Es una demostración: en producción usa una librería mantenida y HTTPS.

## Los comandos del video
También se ven estos, con `servidor.py` corriendo:
```bash
python3 cliente.py entrar
grep -o 'hmac.compare_digest(f, firma(' servidor.py
grep -o 'SESIONES.pop(' servidor.py
```

## ¿Cuál elijo?
- **Sesión**: una web común. Se borra en el servidor y se corta al instante.
- **JWT**: varios servicios que comprueban la firma sin consultar una sesión central.

## Si usas JWT
1. Dale poca vida (`exp`).
2. No pongas secretos: firmado no es cifrado.
3. Si necesitas cortar antes, lleva una lista de revocados.

Fuentes: RFC 7519 y OWASP (JSON Web Token y Session Management Cheat Sheets).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
