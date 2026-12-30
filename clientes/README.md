# CLIENTES — COUNT(*) y COUNT(columna) en SQL

Necesitas Python 3. Trae SQLite incluido. Guarda cada archivo en la misma carpeta.

## 1. `datos.sql`
```sql
CREATE TABLE clientes (nombre TEXT, telefono TEXT);
INSERT INTO clientes VALUES ('Ana', '555-01'), ('Leo', NULL),
  ('Sol', '555-02'), ('Max', NULL), ('Eva', '555-02');
```

## 2. `consulta.py`
```python
import sqlite3, sys
db = sqlite3.connect(':memory:')
db.executescript(open('datos.sql').read())
for fila in db.execute(open(sys.argv[1]).read()):
    print(*('NULL' if x is None else x for x in fila))
```

## 3. `todos.sql`
```sql
SELECT COUNT(*)
FROM clientes;
```

## 4. `telefono.sql`
```sql
SELECT COUNT(telefono)
FROM clientes;
```

## 5. `tabla.sql`
```sql
SELECT * FROM clientes;
```

## 6. `distintos.sql`
```sql
SELECT
COUNT(DISTINCT telefono)
FROM clientes;
```

## Córrelos
```bash
cat todos.sql
python3 consulta.py todos.sql
cat telefono.sql
python3 consulta.py telefono.sql
python3 consulta.py tabla.sql
cat distintos.sql
python3 consulta.py distintos.sql
```

## Qué vas a ver
- `COUNT(*)` cuenta filas: 5 clientes.
- `COUNT(telefono)` cuenta solo las filas con teléfono: 3. Los `NULL` no cuentan.
- `COUNT(DISTINCT telefono)` cuenta teléfonos diferentes: 2, porque Sol y Eva comparten uno.

## ¿Cuál elijo?
- ¿Cuántos registros hay? `COUNT(*)`.
- ¿Cuántos completaron un dato? `COUNT(columna)`.
- ¿Cuántos valores diferentes hay? `COUNT(DISTINCT columna)`.
- Ojo: un texto vacío `''` no es `NULL`, así que sí se cuenta.

Fuentes: sqlite.org y postgresql.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
