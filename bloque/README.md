# BLOQUE — ¿Monolito o microservicios?

## Qué es cada uno
- **Monolito**: toda la app corre en un proceso y se publica junta.
- **Microservicios**: la app se parte en servicios. Cada uno corre y se publica por separado, y hablan por la red.

## La misma app de tareas, en esta prueba
| | Monolito | Dos servicios |
|---|---|---|
| Procesos y puertos | 1 | 2 |
| Comandos para arrancar | 1 | 2 |
| Terminales de logs | 1 | 2 |
| Completar una tarea (promedio) | 0,30 ms | 0,71 ms |
| Si se apaga notificaciones | no aplica: es una función interna | completar devuelve 502 |

Son 100 tareas por versión, en una sola computadora (127.0.0.1). Muestran el salto de red de esta demo; no son una cifra general.

## Para elegir
Empieza con un **monolito** si:
- tu equipo es pequeño;
- quieres publicar y depurar algo simple;
- todavía no sabes qué partes van a crecer.

Piensa en **microservicios** si:
- equipos distintos necesitan publicar sin esperarse;
- una parte necesita escalar mucho más que el resto;
- ya tienes cómo ver los logs de todos los servicios juntos.

## Antes de separar un servicio, responde
1. ¿Qué pasa si el otro servicio no contesta? Define un tiempo máximo de espera y una respuesta.
2. ¿Cómo sigues un pedido que pasa por dos logs?
3. ¿Quién lo publica y quién lo arregla si se cae?

## Repite la prueba
Necesitas Python 3 en Linux o macOS; para un comando, también `jq`. Guarda estos cinco archivos en la misma carpeta (están al final).

**Los tiempos.** Con todo apagado:
```bash
python3 medir.py
```
Arranca los servicios, crea y completa 100 tareas en cada versión y los apaga. Tus tiempos serán otros.

**A mano.** Abre una terminal para cada programa:
```bash
python3 mono.py
python3 micro_notificaciones.py
python3 micro_tareas.py
```
Y en otra terminal, los comandos del video:
```bash
pgrep -af "mono[.]py"
pgrep -af "micro_.*[.]py"
python3 cliente_demo.py http://127.0.0.1:8000
python3 cliente_demo.py http://127.0.0.1:8001
curl -s http://127.0.0.1:8001/salud | jq -r .servicio
curl -s http://127.0.0.1:8002/salud | jq -r .servicio
grep -o 'notificaciones.append(' mono.py
grep -o 'urlopen(req' micro_tareas.py
```

**La caída.** Detén `micro_notificaciones.py` y `micro_tareas.py` con Ctrl+C. Vuelve a abrir solo `micro_tareas.py` y corre:
```bash
curl -s -X POST -d '{"titulo":"Repasar"}' http://127.0.0.1:8001/tareas
curl -i -s -X POST -d '{}' http://127.0.0.1:8001/tareas/1/completar
```
La segunda respuesta es `502`: la tarea se completó, pero el aviso no llegó.

## Los archivos
### `mono.py`
```python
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
```

### `micro_tareas.py`
```python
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
```

### `micro_notificaciones.py`
```python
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
```

### `cliente_demo.py`
```python
"""Cliente mínimo (stdlib): crea una tarea, la completa y mide. Uso: python3 cliente_demo.py <url_base>
Ej.: python3 cliente_demo.py http://127.0.0.1:8000   (monolito)
     python3 cliente_demo.py http://127.0.0.1:8001   (microservicio tareas)
"""
import json
import sys
import time
import urllib.request


def llamar(base, ruta, datos=None):
    cuerpo = json.dumps(datos).encode() if datos is not None else None
    req = urllib.request.Request(base + ruta, data=cuerpo, method="POST" if datos is not None else "GET",
                                 headers={"Content-Type": "application/json"})
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=3) as resp:
            resultado = json.loads(resp.read() or b"{}")
            codigo = resp.status
    except urllib.error.HTTPError as e:
        resultado = json.loads(e.read() or b"{}")
        codigo = e.code
    ms = (time.perf_counter() - t0) * 1000
    print(f"{ruta:24} HTTP {codigo}  {ms:6.1f} ms  {resultado}")
    return codigo, resultado


def main():
    base = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000").rstrip("/")
    print(f"Base: {base}\n")
    llamar(base, "/salud")
    _, tarea = llamar(base, "/tareas", {"titulo": "Estudiar monolitos"})
    llamar(base, "/tareas")
    if tarea.get("id"):
        llamar(base, f"/tareas/{tarea['id']}/completar", {})


if __name__ == "__main__":
    main()
```

### `medir.py`
```python
"""Mide cuánto tarda «completar» en cada versión (solo 127.0.0.1). Arranca y apaga los tres servicios.
Uso: python3 medir.py   -> 100 tareas por versión, alternando una y una; las 5 primeras son de calentamiento y no cuentan."""
import json, os, socket, statistics, subprocess, sys, time
from urllib.request import Request, urlopen
AQUI = os.path.dirname(os.path.abspath(__file__)); N, CALIENTA = 100, 5


def post(url, datos):
    r = Request(url, json.dumps(datos).encode(), {'Content-Type': 'application/json'}, method='POST')
    t = time.perf_counter()
    with urlopen(r, timeout=5) as x: cuerpo = json.loads(x.read())
    return (time.perf_counter() - t) * 1000, cuerpo


def abierto(p):
    with socket.socket() as s: return s.connect_ex(('127.0.0.1', p)) == 0


servicios = (('mono.py', 8000), ('micro_notificaciones.py', 8002), ('micro_tareas.py', 8001))
if any(abierto(p) for _, p in servicios): sys.exit('Hay un puerto ocupado (8000, 8001 u 8002): cierra ese programa y repite.')
procesos = []
try:
    for archivo, p in servicios:
        procesos.append(subprocess.Popen([sys.executable, archivo], cwd=AQUI, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
        for _ in range(50):
            if abierto(p): break
            time.sleep(0.1)
        else: sys.exit(f'{archivo} no arrancó')
    casos = {'Monolito': (8000, 'ok (interna)'), 'Microservicios': (8001, 'ok (por red HTTP)')}; ms = {k: [] for k in casos}
    for i in range(N + CALIENTA):
        for k, (p, esperado) in casos.items():
            _, tarea = post(f'http://127.0.0.1:{p}/tareas', {'titulo': f'Tarea {i}'})
            t, r = post(f'http://127.0.0.1:{p}/tareas/{tarea["id"]}/completar', {})
            assert r['notificacion'] == esperado, r
            if i >= CALIENTA: ms[k].append(t)
    print(f'Completar una tarea ({N} por versión)')
    for k, v in ms.items(): print(f'{k:<15} promedio {statistics.mean(v):.2f} ms  mediana {statistics.median(v):.2f} ms'.replace('.', ','))
finally:
    for pr in procesos: pr.terminate()
    for pr in procesos: pr.wait(5)
```

Fuentes: martinfowler.com/articles/microservices.html y learn.microsoft.com (Microservices architecture style).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
