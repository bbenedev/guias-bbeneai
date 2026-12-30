"""Mide antes de escalar: índice, consultas de más y clave lenta. Los números dependen de tu equipo."""

import random
import sqlite3
import statistics
import time

from tienda.seguridad import guardar_clave

USUARIOS, PEDIDOS = 20_000, 1_000_000


def ms(f, veces=30):
    t = []
    for _ in range(veces):
        a = time.perf_counter()
        f()
        t.append((time.perf_counter() - a) * 1000)
    return statistics.median(t)


db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, correo TEXT)")
db.execute("CREATE TABLE pedidos (id INTEGER PRIMARY KEY, usuario_id INTEGER, total INTEGER)")
al = random.Random(7)
db.executemany("INSERT INTO usuarios VALUES (?, ?)", ((i, f"u{i}@x.example") for i in range(USUARIOS)))
db.executemany(
    "INSERT INTO pedidos (usuario_id, total) VALUES (?, ?)",
    ((al.randrange(USUARIOS), al.randrange(1000, 90000)) for _ in range(PEDIDOS)),
)


def pedidos_de(u=1234):
    return db.execute("SELECT * FROM pedidos WHERE usuario_id = ?", (u,)).fetchall()


print(f"{PEDIDOS:,} pedidos. Buscar los de una persona ({len(pedidos_de())}):")
sin = ms(pedidos_de)
db.execute("CREATE INDEX por_usuario ON pedidos (usuario_id)")
con = ms(pedidos_de)
print(f"  sin índice {sin:8.3f} ms\n  con índice {con:8.3f} ms   {sin / con:,.0f} veces menos\n")


def de_a_uno():
    ps = db.execute("SELECT id, usuario_id FROM pedidos LIMIT 200").fetchall()
    return [db.execute("SELECT correo FROM usuarios WHERE id = ?", (u,)).fetchone() for _, u in ps]


def junta():
    return db.execute(
        "SELECT p.id, u.correo FROM (SELECT * FROM pedidos LIMIT 200) p JOIN usuarios u ON u.id = p.usuario_id"
    ).fetchall()


VIAJE = 1  # ms de ida y vuelta a una base en otra máquina: supuesto, no medido
print("Lista de 200 pedidos con su comprador:")
print("  de a uno: 201 consultas ->", f"{ms(de_a_uno) + 201 * VIAJE:6.1f} ms con {VIAJE} ms de viaje")
print("  juntas:     1 consulta  ->", f"{ms(junta) + VIAJE:6.1f} ms\n")
print(f"Guardar una clave con scrypt: {ms(lambda: guardar_clave('una-clave-larga'), 5):.0f} ms")
