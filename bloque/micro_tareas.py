"""Microservicio de tareas: 1 proceso, puerto 8001. Al completar llama por HTTP a notificaciones."""
import json
import os
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PUERTO = int(os.environ.get("PUERTO_TAREAS", "8001"))
URL_NOTIF = os.environ.get("URL_NOTIFICACIONES", "http://127.0.0.1:8002")
tareas = []
siguiente_id = 1


def avisar(mensaje):
    """POST a otro servicio por red. Devuelve 'ok' o el error: esto no pasa dentro del monolito."""
    datos = json.dumps({"mensaje": mensaje}).encode()
    req = urllib.request.Request(
        URL_NOTIF + "/notificar", data=datos,
        headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=2) as resp:
            resp.read()
        return "ok (por red HTTP)"
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return f"fallo: {e}"


class Handler(BaseHTTPRequestHandler):
    def _json(self, codigo, datos):
        cuerpo = json.dumps(datos, ensure_ascii=False).encode()
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def _leer_json(self):
        largo = int(self.headers.get("Content-Length") or 0)
        if largo == 0:
            return {}
        return json.loads(self.rfile.read(largo) or b"{}")

    def do_GET(self):
        if self.path == "/salud":
            self._json(200, {"ok": True, "servicio": "tareas", "puerto": PUERTO})
        elif self.path == "/tareas":
            self._json(200, {"tareas": tareas})
        else:
            self._json(404, {"error": "ruta no encontrada"})

    def do_POST(self):
        global siguiente_id
        if self.path == "/tareas":
            titulo = (self._leer_json().get("titulo") or "").strip()
            if not titulo:
                return self._json(400, {"error": "falta titulo"})
            tarea = {"id": siguiente_id, "titulo": titulo, "hecha": False}
            siguiente_id += 1
            tareas.append(tarea)
            self._json(201, tarea)
        elif self.path.startswith("/tareas/") and self.path.endswith("/completar"):
            try:
                tid = int(self.path.split("/")[2])
            except (ValueError, IndexError):
                return self._json(404, {"error": "tarea no encontrada"})
            for tarea in tareas:
                if tarea["id"] == tid:
                    tarea["hecha"] = True
                    estado = avisar(f"Tarea {tid} completada")  # <-- llamada por red
                    codigo = 200 if estado.startswith("ok") else 502
                    return self._json(codigo, {**tarea, "notificacion": estado})
            self._json(404, {"error": "tarea no encontrada"})
        else:
            self._json(404, {"error": "ruta no encontrada"})

    def log_message(self, formato, *args):
        print(f"[tareas:{PUERTO}] {formato % args}", flush=True)


if __name__ == "__main__":
    print(f"Tareas en http://127.0.0.1:{PUERTO} -> avisa a {URL_NOTIF}  (Ctrl+C para parar)", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PUERTO), Handler).serve_forever()
