"""Encontrar una falla: cada pedido lleva un código, y el registro se puede buscar por ese código."""

import logging
import random
import re
import secrets
import sys
import time
from contextvars import ContextVar
from pathlib import Path

REGISTRO = Path(__file__).parent / "datos" / "registro.log"
SECRETOS = {"clave", "sesion", "tarjeta"}
pedido = ContextVar("pedido", default="-")
log = logging.getLogger("rastro")


class Codigo(logging.Filter):
    def filter(self, r):
        r.pedido = pedido.get()  # cada renglón sale con el código del pedido
        return True


def tapar(datos):
    return {k: "***" if k in SECRETOS else v for k, v in datos.items()}


def cuota(total, cuotas):
    return total // cuotas


def atender(ruta, datos):
    pedido.set(secrets.token_hex(4))
    inicio = time.perf_counter()
    log.info("entra %s %s", ruta, tapar(datos))
    try:
        cuota(45_000_00, datos["cuotas"])
        return 200, "Listo"
    except Exception:
        log.exception("se rompió")
        return 500, f"Algo falló de nuestro lado. Código: {pedido.get()}"
    finally:
        log.info("sale en %.2f ms", (time.perf_counter() - inicio) * 1000)


def correr():
    REGISTRO.parent.mkdir(exist_ok=True)
    REGISTRO.unlink(missing_ok=True)
    h = logging.FileHandler(REGISTRO)
    h.addFilter(Codigo())
    h.setFormatter(logging.Formatter("%(pedido)s %(levelname)s %(message)s"))
    log.addHandler(h)
    log.propagate = False
    log.setLevel(logging.INFO)
    malo = random.randrange(200)
    respuestas = [
        atender("POST /cuotas", {"usuario": i, "clave": "gato123", "cuotas": 0 if i == malo else 3})
        for i in range(200)
    ]
    log.removeHandler(h)
    h.close()
    return [m for c, m in respuestas if c == 500]


if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("200 pedidos. Lo que vio el cliente que falló:")
        print(" ", *correr())
        texto = REGISTRO.read_text()
        print(f"Renglones en el registro: {len(texto.splitlines())}")
        print(f"Veces que aparece la clave: {texto.count('gato123')}")
    else:
        mio = False
        for r in REGISTRO.read_text().splitlines():
            if re.match(r"[0-9a-f]{8} ", r):  # acá empieza un renglón nuevo del registro
                mio = r.startswith(sys.argv[1])
            if mio:
                print(r)
