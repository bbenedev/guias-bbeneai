"""Servidor mínimo: la primera vez manda una cookie; después muestra la que el cliente devolvió. Solo biblioteca estándar."""
from http.server import BaseHTTPRequestHandler, HTTPServer
class S(BaseHTTPRequestHandler):
    def do_GET(self):
        c = self.headers.get("Cookie")
        cuerpo = f"el servidor recibió: {c or 'nada'}\n".encode()
        self.send_response(200)
        if not c: self.send_header("Set-Cookie", "sesion=abc123; Max-Age=3600; HttpOnly")
        self.send_header("Content-Length", str(len(cuerpo))); self.end_headers(); self.wfile.write(cuerpo)
    def log_message(self, *a): pass
HTTPServer(("127.0.0.1", 8034), S).serve_forever()
