"""Monolito: tareas + notificaciones en 1 proceso, 1 puerto. Solo stdlib."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PUERTO = int(os.environ.get("PUERTO", "8000"))
tareas = []
notificaciones = []
siguiente_id = 1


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
            self._json(200, {"ok": True, "servicio": "monolito", "puerto": PUERTO})
        elif self.path == "/tareas":
            self._json(200, {"tareas": tareas})
        elif self.path == "/notificaciones":
            self._json(200, {"notificaciones": notificaciones})
        else:
            self._json(404, {"error": "ruta no encontrada"})

    def do_POST(self):
        global siguiente_id
        if self.path == "/tareas":
            datos = self._leer_json()
            titulo = (datos.get("titulo") or "").strip()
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
                    notificaciones.append({"mensaje": f"Tarea {tid} completada"})
                    return self._json(200, {**tarea, "notificacion": "ok (interna)"})
            self._json(404, {"error": "tarea no encontrada"})
        else:
            self._json(404, {"error": "ruta no encontrada"})

    def log_message(self, formato, *args):
        print(f"[monolito:{PUERTO}] {formato % args}", flush=True)


if __name__ == "__main__":
    print(f"Monolito en http://127.0.0.1:{PUERTO}  (Ctrl+C para parar)", flush=True)
    ThreadingHTTPServer(("127.0.0.1", PUERTO), Handler).serve_forever()
