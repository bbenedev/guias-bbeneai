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
