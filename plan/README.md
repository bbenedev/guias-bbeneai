# PLAN — ¿Tu consulta usa un índice?

## Pruébalo · `indice.py`
Solo necesitas Python 3.
```python
"""La misma consulta con y sin índice: qué plan elige SQLite y cuántos pasos internos da (no mide tiempo)."""
import sqlite3, sys
N = 100_000; Q = "SELECT nombre FROM clientes WHERE correo = ?"; QUIEN = ("cliente73000@example.com",)
con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT, correo TEXT)")
con.executemany("INSERT INTO clientes (nombre, correo) VALUES (?, ?)", ((f"Cliente {i}", f"cliente{i}@example.com") for i in range(1, N + 1)))
def pasos(f):
    n = [0]
    def uno(): n[0] += 1
    con.set_progress_handler(uno, 1); r = f(); con.set_progress_handler(None, 0); return n[0], r
def consulta(nombre):
    plan = con.execute("EXPLAIN QUERY PLAN " + Q, QUIEN).fetchone()[3]
    n, r = pasos(lambda: con.execute(Q, QUIEN).fetchall())
    print(nombre); print(" ", plan.split(" (")[0].replace("USING INDEX ", "\n  USING INDEX ")); print(f"  pasos: {n:,}".replace(",", ".")); return r
def guardar(i): return pasos(lambda: con.execute("INSERT INTO clientes (nombre, correo) VALUES (?, ?)", (f"Nuevo {i}", f"nuevo{i}@example.com")))[0]
if sys.argv[1:] == ["guardar"]:
    a = guardar(1); con.execute("CREATE INDEX por_correo ON clientes(correo)"); b = guardar(2)
    print("guardar un cliente"); print("  sin índice:", a, "pasos"); print("  con índice:", b, "pasos"); assert b > a
else:
    a = consulta("SIN ÍNDICE"); con.execute("CREATE INDEX por_correo ON clientes(correo)"); b = consulta("CON ÍNDICE")
    assert a == b == [("Cliente 73000",)]; print("mismo resultado:", a[0][0])
```
```bash
python3 indice.py           # la misma búsqueda, sin y con índice
python3 indice.py guardar   # lo que cuesta agregar una fila
```
En mi computadora: 300.010 pasos sin índice y 16 con índice. Son pasos internos de SQLite, no tiempo; pueden cambiar según la versión.

## Los comandos del video
También se buscan dos partes de `indice.py`: la consulta y la línea que crea el índice.
```bash
grep -o 'SELECT[^"]*' indice.py
grep -o 'CREATE INDEX[^"]*' indice.py | head -1
```

## Crea el índice
```sql
CREATE INDEX por_correo ON clientes(correo);
```

## Pide el plan en tu base
| Base | Comando | Revisa la tabla entera | Usa el índice |
|---|---|---|---|
| SQLite | `EXPLAIN QUERY PLAN SELECT …` | `SCAN` | `SEARCH … USING INDEX` |
| PostgreSQL | `EXPLAIN SELECT …` | `Seq Scan` | `Index Scan` |

## Cuándo conviene
- Sí: columnas por las que buscas seguido en tablas grandes.
- No hace falta: tablas muy chicas o columnas que casi no consultas.
- Cada índice ocupa espacio y agrega trabajo al guardar. Quita los que no uses.

Fuentes: sqlite.org (Query Planning, EXPLAIN QUERY PLAN) y postgresql.org/docs (Indexes).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
