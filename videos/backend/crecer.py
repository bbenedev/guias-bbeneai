"""Tres escalones medidos: caché, cola y dos copias del servidor. Todo en 127.0.0.1."""

import http.server
import itertools
import logging
import random
import sqlite3
import threading
import time
import urllib.error
import urllib.request

from atacar import Cliente
from preparar import preparar
from tienda.api import crear
from tienda.datos import Datos
from tienda.seguridad import FrenoCompartido
from tienda.servicios import Servicios

CORREO = 0.3  # segundos que tarda mandar un correo: supuesto, no medido


def ms(f):
    a = time.perf_counter()
    r = f()
    return (time.perf_counter() - a) * 1000, r


def cache():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE ventas (producto INTEGER, total INTEGER)")
    al = random.Random(7)
    db.executemany("INSERT INTO ventas VALUES (?, ?)", ((al.randrange(500), 1) for _ in range(1_000_000)))
    guardado = {}

    def mas_vendidos(dura=60):
        if "lista" in guardado and time.monotonic() - guardado["lista"][0] < dura:
            return guardado["lista"][1]
        r = db.execute(
            "SELECT producto, count(*) n FROM ventas GROUP BY producto ORDER BY n DESC, producto LIMIT 3"
        ).fetchall()
        guardado["lista"] = time.monotonic(), r
        return r

    t1, antes = ms(mas_vendidos)
    t2, _ = ms(mas_vendidos)
    db.executemany("INSERT INTO ventas VALUES (?, 1)", ((499,) for _ in range(5000)))
    vieja = mas_vendidos()
    nueva = mas_vendidos(dura=0)
    print("CACHÉ  los 3 más vendidos sobre 1.000.000 de ventas")
    print(f"  primera vez {t1:8.2f} ms\n  guardado    {t2:8.4f} ms")
    print(f"  después de 5.000 ventas del 499: la caché dice {vieja[0][0]}, la verdad es {nueva[0][0]}\n")


def cola():
    d = Datos(preparar("cola.db", True))

    def mandar(_):
        time.sleep(CORREO)

    def anotar(dato):
        with d.todo_o_nada() as db:
            db.execute("INSERT INTO tareas (tipo, dato) VALUES ('correo', ?)", (dato,))

    def pendientes():
        return d.uno("SELECT count(*) FROM tareas WHERE hecha = 0")[0]

    def trabajador(cuantas):
        for _ in range(cuantas):
            t = d.uno("SELECT id, dato FROM tareas WHERE hecha = 0 ORDER BY id")
            if not t:
                return
            mandar(t["dato"])
            with d.todo_o_nada() as db:
                db.execute("UPDATE tareas SET hecha = 1 WHERE id = ?", (t["id"],))

    junto, _ = ms(lambda: mandar("pedido 1"))
    aparte, _ = ms(lambda: anotar("pedido 1"))
    for i in range(2, 6):
        anotar(f"pedido {i}")
    print(f"COLA  mandar un correo tarda {CORREO * 1000:.0f} ms (supuesto)")
    print(f"  el cliente espera el correo {junto:7.1f} ms\n  se anota y sigue            {aparte:7.1f} ms")
    trabajador(2)
    print(f"  el trabajador hizo 2 y se apagó: quedan {pendientes()} anotados")
    trabajador(99)
    print(f"  volvió a prenderse:              quedan {pendientes()}\n")


def balanceador(puertos):
    turno = itertools.cycle(puertos)
    candado = threading.Lock()
    reparto = dict.fromkeys(puertos, 0)

    class B(http.server.BaseHTTPRequestHandler):
        def pasar(self):
            with candado:
                p = next(turno)
                reparto[p] += 1
            cuerpo = self.rfile.read(int(self.headers.get("Content-Length", 0))) or None
            cab = {k: v for k, v in self.headers.items() if k in ("Cookie", "Content-Type", "Origin")}
            q = urllib.request.Request(f"http://127.0.0.1:{p}{self.path}", cuerpo, cab, method=self.command)
            try:
                r = urllib.request.urlopen(q, timeout=30)
            except urllib.error.HTTPError as e:
                r = e
            b = r.read()
            self.send_response(r.status)
            for k in ("Content-Type", "Set-Cookie"):
                if r.headers[k]:
                    self.send_header(k, r.headers[k])
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        do_GET = do_POST = pasar

        def log_message(self, *a):
            pass

    return http.server.ThreadingHTTPServer(("127.0.0.1", 0), B), reparto


def prender(s):
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s.server_address[1]


def copias():
    print("DOS COPIAS  detrás de un balanceador")
    for nombre, compartido in (("freno en la memoria de cada copia", False), ("freno en la base", True)):
        d = Datos(preparar("copias.db", True))
        servidores = [
            crear(Servicios(d, FrenoCompartido(d, 5, 60) if compartido else None), 0) for _ in range(2)
        ]
        b, reparto = balanceador([prender(s) for s in servidores])
        c = Cliente(prender(b))
        pasaron = 0
        for i in range(15):
            s, _ = c.pedir("POST", "/login", {"correo": "lucia@tienda.example", "clave": f"mala-{i}"})
            pasaron += s != 429
        print(f"  {nombre:<36} dejó probar {pasaron} claves de 15")
        if compartido:
            c.pedir("POST", "/login", {"correo": "marcos@tienda.example", "clave": "luna-verde-47-tren"})
            reparto.update(dict.fromkeys(reparto, 0))
            bien = sum(c.pedir("GET", "/pedidos/1")[0] == 404 for _ in range(10))
            print(f"  misma sesión, 10 pedidos: {bien} reconocidos, reparto {list(reparto.values())}")
        for s in (b, *servidores):
            s.shutdown()
            s.server_close()


if __name__ == "__main__":
    logging.disable(logging.CRITICAL)
    cache()
    cola()
    copias()
