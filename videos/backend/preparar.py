"""Crea las dos bases desde cero, con personas y productos inventados."""

import sqlite3
from pathlib import Path

from tienda.seguridad import guardar_clave

AQUI = Path(__file__).parent
CLAVES = {"lucia@tienda.example": "gato123", "marcos@tienda.example": "luna-verde-47-tren"}


def preparar(nombre, protegida):
    archivo = AQUI / "datos" / nombre
    archivo.parent.mkdir(exist_ok=True)
    archivo.unlink(missing_ok=True)
    db = sqlite3.connect(archivo)
    db.executescript((AQUI / "base.sql").read_text())
    for correo, clave in CLAVES.items():
        db.execute(
            "INSERT INTO usuarios (correo, clave) VALUES (?, ?)",
            (correo, guardar_clave(clave) if protegida else clave),
        )
    db.executemany(
        "INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)",
        [("Teclado", 4_500_000, 50), ("Entrada recital", 9_000_000, 1)],
    )
    db.execute(
        "INSERT INTO pedidos (usuario_id, producto_id, total, direccion, llave)"
        " VALUES (1, 1, 4500000, 'Calle Falsa 123', 'inicial')"
    )
    db.commit()
    db.close()
    return archivo


if __name__ == "__main__":
    print(preparar("mala.db", False).name, preparar("buena.db", True).name, "listas")
