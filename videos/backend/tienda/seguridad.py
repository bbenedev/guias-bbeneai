"""Claves, códigos de sesión y freno de intentos."""

import hashlib
import hmac
import secrets
import threading
import time
from collections import defaultdict, deque

COSTO = {"n": 2**17, "r": 8, "p": 1, "maxmem": 2**28}


def guardar_clave(clave):
    sal = secrets.token_bytes(16)
    return sal.hex() + "$" + hashlib.scrypt(clave.encode(), salt=sal, **COSTO).hex()


def clave_correcta(clave, guardada):
    sal, esperada = guardada.split("$")
    probada = hashlib.scrypt(clave.encode(), salt=bytes.fromhex(sal), **COSTO).hex()
    return hmac.compare_digest(probada, esperada)


def codigo_nuevo():
    return secrets.token_urlsafe(32)


def huella(codigo):
    return hashlib.sha256(codigo.encode()).hexdigest()


class Freno:
    """Deja pasar pocos intentos por ventana de tiempo."""

    def __init__(self, maximo, segundos):
        self.maximo, self.segundos = maximo, segundos
        self.intentos = defaultdict(deque)
        self.candado = threading.Lock()

    def permite(self, quien):
        ahora = time.monotonic()
        with self.candado:
            cola = self.intentos[quien]
            while cola and ahora - cola[0] > self.segundos:
                cola.popleft()
            if len(cola) >= self.maximo:
                return False
            cola.append(ahora)
            return True


class FrenoCompartido:
    """El mismo freno, guardado en la base: todas las copias del servidor ven la misma cuenta."""

    def __init__(self, datos, maximo, segundos):
        self.datos, self.maximo, self.segundos = datos, maximo, segundos

    def permite(self, quien):
        ahora = time.time()
        with self.datos.todo_o_nada() as db:
            db.execute("DELETE FROM intentos WHERE quien = ? AND cuando < ?", (quien, ahora - self.segundos))
            n = db.execute("SELECT count(*) FROM intentos WHERE quien = ?", (quien,)).fetchone()[0]
            if n >= self.maximo:
                return False
            db.execute("INSERT INTO intentos VALUES (?, ?)", (quien, ahora))
            return True
