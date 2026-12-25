"""La misma consulta de tareas, en SQLite (SQL).

Consulta: tareas pendientes con prioridad >= 2,
ordenadas por prioridad desc. y luego por id asc.
Datos de ejemplo en tareas.json (los mismos que usa documentos_demo.py).
"""
import json
import sqlite3
from pathlib import Path

AQUI = Path(__file__).parent

SQL = """
SELECT id, titulo, estado, prioridad
FROM tareas
WHERE estado = 'pendiente' AND prioridad >= 2
ORDER BY prioridad DESC, id ASC
"""


def cargar_tareas() -> list[dict]:
    with open(AQUI / "tareas.json", encoding="utf-8") as f:
        return json.load(f)


def consultar(tareas: list[dict]) -> list[dict]:
    con = sqlite3.connect(":memory:")
    con.execute(
        "CREATE TABLE tareas ("
        " id INTEGER PRIMARY KEY,"
        " titulo TEXT NOT NULL,"
        " estado TEXT NOT NULL,"
        " prioridad INTEGER NOT NULL)"
    )
    con.executemany(
        "INSERT INTO tareas (id, titulo, estado, prioridad) VALUES (?, ?, ?, ?)",
        [(t["id"], t["titulo"], t["estado"], t["prioridad"]) for t in tareas],
    )
    filas = con.execute(SQL).fetchall()
    con.close()
    return [
        {"id": i, "titulo": tit, "estado": est, "prioridad": pri}
        for (i, tit, est, pri) in filas
    ]


if __name__ == "__main__":
    resultado = consultar(cargar_tareas())
    print(SQL.strip())
    print(f"Filas: {len(resultado)}")
    for fila in resultado:
        print(fila)
