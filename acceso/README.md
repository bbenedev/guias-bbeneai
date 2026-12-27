# ACCESO — Prueba los errores 401 y 403

Necesitas Python 3 y `curl`. Todo corre en tu computadora. Las llaves son de ejemplo.

## 1. El servidor · `servidor.py`
```python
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
```
Ábrelo en una terminal y déjalo corriendo. Se detiene con Ctrl + C:
```bash
python3 servidor.py
```

## 2. Sin llave: 401
En otra terminal:
```bash
curl -si http://127.0.0.1:8044/admin | grep -vE 'Server|Date'
```

## 3. Ana, que solo puede leer: 403
```bash
curl -si -H 'Authorization: Bearer llave-ana' http://127.0.0.1:8044/admin | grep -vE 'Server|Date'
```

## 4. Ana en la página común: 200
```bash
curl -si -H 'Authorization: Bearer llave-ana' http://127.0.0.1:8044/ | grep -vE 'Server|Date'
```

## 5. Leo, que es administrador: 200
```bash
curl -si -H 'Authorization: Bearer llave-leo' http://127.0.0.1:8044/admin | grep -vE 'Server|Date'
```

## 6. Dónde se decide
```bash
grep -o 'ROLES = {[^}]*}' servidor.py | tr ',' '\n'
grep -oE '(if|elif) .*texto = [0-9]+' servidor.py
```

## ¿Qué hago si me aparece?
- **401**: el servidor no sabe quién eres. Inicia sesión, o renueva tu llave si venció.
- **403**: entendió el pedido y lo rechaza. Con la misma cuenta no vas a entrar: pide el permiso.
- **404**: puede que no exista, o que el sitio no quiera decirte que existe. GitHub lo hace con los repositorios privados.

Fuentes: RFC 9110 (secciones 15.5.2, 15.5.4 y 15.5.5), MDN (401, 403) y GitHub Docs.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
