"""Compara la misma consulta en SQLite y en el almacen JSON.

- Verifica que ambos devuelven exactamente lo mismo (con los datos
  de ejemplo y con 10.000 tareas sinteticas generadas aquí).
- Mide el tiempo de la consulta en esta maquina, con estos datos y
  estas dos implementaciones. No mide Postgres ni MongoDB reales.
- Muestra la diferencia de modelo: en documentos, un documento
  puede traer un campo extra sin tocar a los demas; en una tabla,
  ese campo no existe hasta que se agrega con ALTER TABLE.
"""
import sqlite3
import time

from documentos_demo import cargar_documentos, consultar as consultar_json
from sqlite_demo import cargar_tareas, consultar as consultar_sqlite

N_SINTETICAS = 10_000
REPETICIONES = 200


def tareas_sinteticas(n: int) -> list[dict]:
    return [
        {
            "id": i,
            "titulo": f"Tarea {i}",
            "estado": "pendiente" if i % 3 else "hecha",
            "prioridad": i % 4,
        }
        for i in range(1, n + 1)
    ]


def medir_consulta_sqlite(tareas: list[dict]) -> float:
    """Prepara la tabla una vez y mide solo el SELECT, repetido."""
    con = sqlite3.connect(":memory:")
    con.execute(
        "CREATE TABLE tareas (id INTEGER PRIMARY KEY, titulo TEXT,"
        " estado TEXT, prioridad INTEGER)"
    )
    con.executemany(
        "INSERT INTO tareas VALUES (?, ?, ?, ?)",
        [(t["id"], t["titulo"], t["estado"], t["prioridad"]) for t in tareas],
    )
    sql = (
        "SELECT id FROM tareas WHERE estado = 'pendiente' AND prioridad >= 2"
        " ORDER BY prioridad DESC, id ASC"
    )
    inicio = time.perf_counter()
    for _ in range(REPETICIONES):
        con.execute(sql).fetchall()
    ms = (time.perf_counter() - inicio) * 1000
    con.close()
    return ms


def medir_consulta_json(documentos: list[dict]) -> float:
    """Los documentos ya estan en memoria: mide solo filtrar y ordenar."""
    inicio = time.perf_counter()
    for _ in range(REPETICIONES):
        consultar_json(documentos)
    return (time.perf_counter() - inicio) * 1000  # ms


def campo_extra() -> None:
    print("\nCampo extra solo en una tarea ('etiquetas'):")
    documentos = cargar_documentos()
    documentos.append(
        {
            "id": 9,
            "titulo": "Ejemplo con etiquetas",
            "estado": "pendiente",
            "prioridad": 3,
            "etiquetas": ["trabajo", "urgente"],
        }
    )
    r = consultar_json(documentos)
    nueva = next(d for d in documentos if d["id"] == 9)
    print(f"  JSON/documentos: sin error, {len(r)} resultados, "
          f"el nuevo trae etiquetas: {nueva['etiquetas']}")

    con = sqlite3.connect(":memory:")
    con.execute(
        "CREATE TABLE tareas (id INTEGER PRIMARY KEY, titulo TEXT,"
        " estado TEXT, prioridad INTEGER)"
    )
    try:
        con.execute(
            "INSERT INTO tareas (id, titulo, estado, prioridad, etiquetas)"
            " VALUES (9, 'Ejemplo con etiquetas', 'pendiente', 3, 'urgente')"
        )
    except sqlite3.Error as e:
        print(f"  SQLite/tabla: sin la columna -> {type(e).__name__}: {e}")
    con.execute("ALTER TABLE tareas ADD COLUMN etiquetas TEXT")
    con.execute(
        "INSERT INTO tareas (id, titulo, estado, prioridad, etiquetas)"
        " VALUES (9, 'Ejemplo con etiquetas', 'pendiente', 3, 'urgente')"
    )
    print("  SQLite/tabla: tras ALTER TABLE ... ADD COLUMN etiquetas, inserta OK")
    con.close()


if __name__ == "__main__":
    tareas = cargar_tareas()
    r_sql = consultar_sqlite(tareas)
    r_json = consultar_json(cargar_documentos())
    print(f"Misma consulta, datos de ejemplo: iguales = {r_sql == r_json}")
    print(f"Filas: {len(r_sql)} -> ids {[d['id'] for d in r_sql]}")

    sinteticas = tareas_sinteticas(N_SINTETICAS)
    r_sql = consultar_sqlite(sinteticas)
    r_json = consultar_json(sinteticas)
    print(f"\n{N_SINTETICAS} tareas sinteticas: iguales = {r_sql == r_json}, "
          f"filas = {len(r_sql)}")

    ms_sql = medir_consulta_sqlite(sinteticas)
    ms_json = medir_consulta_json(sinteticas)
    print(f"\nTiempo de {REPETICIONES} consultas, sin contar cargar los datos")
    print("(esta maquina, estos datos, sin indices):")
    print(f"  SQLite (tabla en memoria):               {ms_sql:.1f} ms")
    print(f"  JSON en Python (recorrido completo):     {ms_json:.1f} ms")

    campo_extra()
    print("\nOK: ambos modelos responden la misma consulta.")
