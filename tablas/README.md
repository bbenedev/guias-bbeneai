# TABLAS — INNER JOIN y LEFT JOIN, con código

Necesitas Python 3, que ya trae SQLite. Guarda cada archivo en la misma carpeta.

## 1. `datos.sql`
```sql
CREATE TABLE clientes (id INTEGER, nombre TEXT);
CREATE TABLE pedidos (cliente_id INTEGER, total INTEGER);
INSERT INTO clientes VALUES (1, 'Ana'), (2, 'Leo'), (3, 'Sol');
INSERT INTO pedidos VALUES (1, 50), (2, 30);
```

## 2. `consulta.py`
```python
import sqlite3, sys
db = sqlite3.connect(':memory:')
db.executescript(open('datos.sql').read())
for fila in db.execute(open(sys.argv[1]).read()):
    print(*('NULL' if x is None else x for x in fila))
```

## 3. `clientes.sql`
```sql
SELECT * FROM clientes;
```

## 4. `pedidos.sql`
```sql
SELECT * FROM pedidos;
```

## 5. `inner.sql`
```sql
SELECT nombre, total
FROM clientes
INNER JOIN pedidos ON cliente_id = id;
```

## 6. `left.sql`
```sql
SELECT nombre, total
FROM clientes
LEFT JOIN pedidos ON cliente_id = id;
```

## 7. `faltan.sql`
```sql
SELECT nombre
FROM clientes
LEFT JOIN pedidos ON cliente_id = id
WHERE total IS NULL;
```

## 8. `trampa.sql`
```sql
SELECT nombre, total
FROM clientes
LEFT JOIN pedidos ON cliente_id = id
WHERE total > 0;
```

## Córrelos
```bash
python3 consulta.py clientes.sql
python3 consulta.py pedidos.sql
cat inner.sql
python3 consulta.py inner.sql
cat left.sql
python3 consulta.py left.sql
cat faltan.sql
python3 consulta.py faltan.sql
cat trampa.sql
python3 consulta.py trampa.sql
```

## Qué vas a ver
- `INNER JOIN` devuelve dos filas: Sol no tiene pedidos y desaparece.
- `LEFT JOIN` devuelve tres: Sol aparece con `NULL`.
- `WHERE total IS NULL` encuentra a quien nunca compró.
- `WHERE total > 0` borra a Sol otra vez, porque comparar con `NULL` no da verdadero.

## ¿Cuál elijo?
- Solo lo que existe en las dos tablas, como las ventas del día: `INNER JOIN`.
- Todo lo de la primera tabla, tenga pareja o no: `LEFT JOIN`.
- Si quieres filtrar pedidos sin perder clientes, pon la condición en el `ON`: `LEFT JOIN pedidos ON cliente_id = id AND total > 0`.

Fuentes: postgresql.org (Joined Tables, Comparison Functions) y sqlite.org (SELECT).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
