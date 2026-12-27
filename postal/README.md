# POSTAL — Mira qué anota un servidor con GET y con POST

Necesitas Python 3 y `curl`. Todo corre en tu computadora. `gato123` es una clave de ejemplo: no uses una real.

## 1. El servidor · `servidor.py`
```python
"""Qué anota el servidor con GET y con POST. Solo biblioteca estándar. Claves y pedidos de ejemplo."""
from http.server import BaseHTTPRequestHandler, HTTPServer
PEDIDOS = []
class S(BaseHTTPRequestHandler):
    def responde(self, texto):
        c = (texto + "\n").encode(); self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8"); self.send_header("Content-Length", str(len(c)))
        self.end_headers(); self.wfile.write(c)
    def do_GET(self):
        self.responde(f"pedidos guardados: {len(PEDIDOS)}" if self.path == "/pedidos" else "recibido")
    def do_POST(self):
        datos = self.rfile.read(int(self.headers.get("Content-Length") or 0)).decode()
        if self.path == "/pedidos": PEDIDOS.append(datos); self.responde(f"pedido {len(PEDIDOS)} creado")
        else: self.responde("recibido")
    def log_message(self, formato, *a):   # como muchos servidores: anota la línea del pedido, no el contenido
        with open("registro.txt", "a") as r: r.write(f"{a[0]}\n")
HTTPServer(("127.0.0.1", 8043), S).serve_forever()
```
Ábrelo en una terminal y déjalo corriendo. Se detiene con Ctrl + C:
```bash
python3 servidor.py
```

## 2. Manda la misma clave de las dos formas
En otra terminal, en la misma carpeta:
```bash
curl -s 'http://127.0.0.1:8043/entrar?clave=gato123'
curl -s -d 'clave=gato123' http://127.0.0.1:8043/entrar
```

## 3. Lee el registro
```bash
cut -d' ' -f1,2 registro.txt
```
Con GET la clave queda escrita. Con POST solo aparece `/entrar`.

## 4. Mira dónde viajan los datos
```bash
curl -s --trace-ascii - 'http://127.0.0.1:8043/entrar?clave=gato123' | grep -oE 'GET [^ ]*'
curl -s --trace-ascii - -d 'clave=gato123' http://127.0.0.1:8043/entrar | grep -oE 'POST .*|clave=.*'
```

## 5. POST sin HTTPS no oculta nada · `espia.py`
```python
"""Muestra lo que viaja por la red, sin HTTPS. Recibe un solo pedido en tu propia computadora."""
import socket
with socket.create_server(("127.0.0.1", 8143)) as s:
    c, _ = s.accept()
    with c:
        d = b""
        while b"\r\n\r\n" not in d: d += c.recv(4096)
        cab, cuerpo = d.split(b"\r\n\r\n", 1)
        largo = next(int(l.split(b":")[1]) for l in cab.split(b"\r\n") if l.lower().startswith(b"content-length"))
        while len(cuerpo) < largo: cuerpo += c.recv(4096)
        c.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 0\r\nConnection: close\r\n\r\n")
open("viaje.txt", "w").write(f"{cab.decode().splitlines()[0]}\n{cuerpo.decode()}\n")
```
```bash
python3 espia.py & sleep 0.5; curl -s -d 'clave=gato123' http://127.0.0.1:8143/entrar; wait; cat viaje.txt
```

## 6. Repetir un GET y repetir un POST
```bash
curl -s http://127.0.0.1:8043/pedidos
curl -s http://127.0.0.1:8043/pedidos
curl -s -d 'producto=mouse' http://127.0.0.1:8043/pedidos
curl -s -d 'producto=mouse' http://127.0.0.1:8043/pedidos
```
Leer dos veces no cambia nada. Enviar dos veces crea dos pedidos.

## Para recordar
- GET para leer. POST para enviar o cambiar.
- Nunca pongas claves en la dirección: además del registro, pueden quedar en el historial del navegador.
- Usa HTTPS siempre, también con POST.
- Un servidor puede guardar el contenido de un POST si alguien lo programa así: revisa qué anota el tuyo.

Fuentes: RFC 9110 (secciones 9.2 y 17.9) y MDN (GET, POST).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
