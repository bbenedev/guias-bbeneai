# TABLA — La misma consulta en SQL y en documentos

Solo necesitas Python 3. La parte de documentos es una lista JSON en Python, no MongoDB: muestra la idea sin instalar un servidor.

## Los datos · `tareas.json`
```json
[
  {"id": 1, "titulo": "Revisar informe", "estado": "pendiente", "prioridad": 3},
  {"id": 2, "titulo": "Pagar servicios", "estado": "pendiente", "prioridad": 2},
  {"id": 3, "titulo": "Llamar al cliente", "estado": "hecha", "prioridad": 3},
  {"id": 4, "titulo": "Ordenar archivos", "estado": "pendiente", "prioridad": 1},
  {"id": 5, "titulo": "Enviar presupuesto", "estado": "pendiente", "prioridad": 2},
  {"id": 6, "titulo": "Actualizar sitio", "estado": "hecha", "prioridad": 1},
  {"id": 7, "titulo": "Preparar presentacion", "estado": "pendiente", "prioridad": 3},
  {"id": 8, "titulo": "Responder correos", "estado": "pendiente", "prioridad": 1}
]
```

## Con tabla · `sqlite_demo.py`
```python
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
```

## Con documentos · `documentos_demo.py`
```python
"""La misma consulta, en un almacen de documentos JSON (sin MongoDB).

Esto imita la idea de un documento por tarea: cada documento es un
objeto JSON con sus campos. No es MongoDB: es una lista de dicts
cargada desde tareas.json con el modulo json de Python.
"""
import json
from pathlib import Path

AQUI = Path(__file__).parent


def cargar_documentos() -> list[dict]:
    with open(AQUI / "tareas.json", encoding="utf-8") as f:
        return json.load(f)


def consultar(documentos: list[dict]) -> list[dict]:
    resultado = [
        d
        for d in documentos
        if d.get("estado") == "pendiente" and d.get("prioridad", 0) >= 2
    ]
    return sorted(resultado, key=lambda d: (-d["prioridad"], d["id"]))


if __name__ == "__main__":
    resultado = consultar(cargar_documentos())
    print("documentos con estado == 'pendiente' y prioridad >= 2")
    print("orden: prioridad desc., id asc.")
    print(f"Documentos: {len(resultado)}")
    for doc in resultado:
        print(doc)
```

Guarda los tres archivos en la misma carpeta y corre:
```bash
python3 sqlite_demo.py
python3 documentos_demo.py
```
Los dos devuelven las mismas cuatro tareas: 1, 7, 2 y 5.

## Compruébalo · `comparar.py`
```python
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
```
Los comandos del video:
```bash
python3 sqlite_demo.py | head -4
sed -n 29,33p sqlite_demo.py | tr -d '"'
grep -o 'sqlite3.connect.*' sqlite_demo.py
python3 -m json.tool tareas.json | sed -n 2,7p
grep -o 'd.get([^)]*) [=>]* [^ ]*' documentos_demo.py
python3 sqlite_demo.py | grep -o "'id': [0-9]*" | xargs
python3 documentos_demo.py | grep -o "'id': [0-9]*" | xargs
python3 comparar.py | grep ids
python3 comparar.py | grep -o 'iguales = True' | head -1
python3 comparar.py | grep -o 'no column named etiquetas'
python3 comparar.py | grep -o 'ALTER TABLE.*OK'
python3 comparar.py | grep -A3 'Campo extra'
```

## ¿Y si agregas un campo?
- **Documento**: lo escribes solo en la tarea que lo necesita.
- **Tabla**: primero agregas la columna.
```sql
ALTER TABLE tareas ADD COLUMN etiquetas TEXT;
```

## ¿Cuál elijo?
- **SQL**: si tus datos se relacionan entre sí.
- **Documentos**: si cada registro puede tener una forma distinta.
- PostgreSQL también guarda JSON con el tipo `jsonb`, así que puedes combinar.

Fuentes: docs.python.org/3/library/sqlite3.html, postgresql.org/docs (JSON Types) y mongodb.com/docs.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
