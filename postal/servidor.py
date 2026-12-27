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
