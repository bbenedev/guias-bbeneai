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
