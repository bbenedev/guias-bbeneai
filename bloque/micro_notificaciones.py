"""Microservicio de notificaciones: 1 proceso, puerto 8002. Solo stdlib."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PUERTO = int(os.environ.get("PUERTO_NOTIF", "8002"))
notificaciones = []


class Handler(BaseHTTPRequestHandler):
    def _json(self, codigo, datos):
        cuerpo = json.dumps(datos, ensure_ascii=False).encode()
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        if self.path == "/salud":
            self._json(200, {"ok": True, "servicio": "notificaciones", "puerto": PUERTO})
        elif self.path == "/notificaciones":
            self._json(200, {"notificaciones": notificaciones})
        else:
            self._json(404, {"error": "ruta no encontrada"})

    def do_POST(self):
        if self.path != "/notificar":
            return self._json(404, {"error": "ruta no encontrada"})
        largo = int(self.headers.get("Content-Length") or 0)
        datos = json.loads(self.rfile.read(largo) or b"{}") if largo else {}
        mensaje = (datos.get("mensaje") or "").strip()
        if not mensaje:
            return self._json(400, {"error": "falta mensaje"})
        notificaciones.append({"mensaje": mensaje})
        self._json(201, {"ok": True, "mensaje": mensaje})

    def log_message(self, formato, *args):
        print(f"[notificaciones:{PUERTO}] {formato % args}", flush=True)


if __name__ == "__main__":
    print(f"Notificaciones en http://127.0.0.1:{PUERTO}  (Ctrl+C para parar)", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PUERTO), Handler).serve_forever()
