"""Los mismos ataques contra las dos tiendas. Solo apunta a 127.0.0.1, a servidores que abre este archivo."""

import http.client
import json
import logging
import sqlite3
import threading
from concurrent.futures import ThreadPoolExecutor

import mala
from preparar import preparar
from tienda.api import crear
from tienda.datos import Datos
from tienda.servicios import Servicios

COMUNES = ["123456", "clave", "hola", "qwerty", "lucia", "boca", "perro123", "gato123"]
ATACANTE = "marcos@tienda.example"
VICTIMA = "lucia@tienda.example"


class Cliente:
    def __init__(self, puerto):
        self.puerto, self.galleta = puerto, ""

    def pedir(self, metodo, ruta, datos=None, **extra):
        c = http.client.HTTPConnection("127.0.0.1", self.puerto, timeout=30)
        cab = {"Content-Type": "application/json", "Cookie": self.galleta, **extra}
        c.request(metodo, ruta, json.dumps(datos) if datos is not None else None, cab)
        r = c.getresponse()
        if g := r.getheader("Set-Cookie"):
            self.galleta = g.split(";")[0]
        cuerpo = json.loads(r.read() or "null")
        c.close()
        return r.status, cuerpo


def ataques(cli, es_buena, archivo):
    def sql(q):
        db = sqlite3.connect(archivo)
        try:
            return db.execute(q).fetchone()[0]
        finally:
            db.close()

    def compra(producto, llave, **mas):
        d = {"producto": producto, "direccion": "Otra calle 9", "llave": llave}
        if es_buena:
            return cli.pedir("POST", "/pedidos", {**d, **mas})
        return cli.pedir("POST", "/comprar", {**d, "usuario": 2, "total": 9_000_000, **mas})

    if es_buena:
        cli.pedir("POST", "/login", {"correo": ATACANTE, "clave": "luna-verde-47-tren"})
    r = {}
    _, c = cli.pedir("GET", "/pedidos/1")
    r["Ver el pedido de otra persona"] = "direccion" in c, c.get("direccion") or c["error"]

    _, c = compra(1, "barata", total=1)
    r["Pagar un centavo"] = c.get("total") == 1, c.get("total") or c["error"]

    cli.pedir("POST", "/registro", {"correo": "x@x.example", "clave": "una-clave-larga", "rol": "admin"})
    n = sql("SELECT count(*) FROM usuarios WHERE rol = 'admin'")
    r["Registrarse como administrador"] = n > 0, f"{n} administradores"

    antes = sql("SELECT count(*) FROM pedidos WHERE producto_id = 2")
    with ThreadPoolExecutor(20) as e:
        list(e.map(lambda i: compra(2, f"llave-{i}"), range(20)))
    n = sql("SELECT count(*) FROM pedidos WHERE producto_id = 2") - antes
    r["Comprar 20 veces la última entrada"] = n > 1, f"{n} vendidas, había 1"

    a = sql("SELECT count(*) FROM pedidos")
    compra(1, "doble-clic")
    compra(1, "doble-clic")
    n = sql("SELECT count(*) FROM pedidos") - a
    r["Doble clic en pagar"] = n > 1, f"{n} pedidos"

    s, c = cli.pedir("POST", "/login", {"correo": f"{VICTIMA}' --", "clave": "x"})
    r["Entrar sin clave (inyección SQL)"] = s == 200 and "error" not in c, c.get("correo") or c["error"]

    entro, usados = False, 0
    for clave in COMUNES:
        usados += 1
        s, c = cli.pedir("POST", "/login", {"correo": VICTIMA, "clave": clave})
        if s == 429 or (s == 200 and "error" not in c):
            entro = s == 200
            break
    r["Probar claves comunes"] = entro, f"{'entró' if entro else 'frenado'} en el intento {usados}"

    _, c = cli.pedir("POST", "/login", {"correo": VICTIMA})
    r["Leer errores internos"] = "Traceback" in str(c), "se ve el código" if "Traceback" in str(c) else c["error"]

    clave = sql("SELECT clave FROM usuarios WHERE id = 1")
    r["Leer claves si roban la base"] = clave == "gato123", clave[:24]
    return r


def correr():
    logging.disable(logging.CRITICAL)
    mala.BASE = preparar("mala.db", False)
    buena = preparar("buena.db", True)
    salidas = []
    for es_buena, archivo, s in [
        (False, mala.BASE, mala.servidor(0)),
        (True, buena, crear(Servicios(Datos(buena)), 0)),
    ]:
        threading.Thread(target=s.serve_forever, daemon=True).start()
        salidas.append(ataques(Cliente(s.server_address[1]), es_buena, archivo))
        s.shutdown()
        s.server_close()
    return salidas


if __name__ == "__main__":
    m, b = correr()
    for titulo, r in (("TIENDA MALA", m), ("TIENDA BUENA", b)):
        print(titulo)
        for nombre, (paso, detalle) in r.items():
            print(f"  {'PASÓ   ' if paso else 'FRENADO'}  {nombre:<36} {detalle}")
        print(f"  {sum(p for p, _ in r.values())} de {len(r)} ataques pasaron\n")
