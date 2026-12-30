# SALVAVIDAS — borrar sin miedo en una base de datos

Necesitas Python 3 y bash. No hay que instalar nada más: usa SQLite, que ya viene con Python. Los clientes son inventados.

Guarda todos los archivos en la misma carpeta.

## 1. `crear.py`
```python
import os, sqlite3
if os.path.exists('tienda.db'): os.remove('tienda.db')
db = sqlite3.connect('tienda.db')
db.execute('CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT)')
db.executemany('INSERT INTO clientes (nombre) VALUES (?)',
               [('Ana',), ('Luis',), ('Sofia',), ('Mateo',), ('Vale',)])
db.commit()
print('Clientes: 5')
```

## 2. `correr.py`
```python
# Corre un archivo .sql, una orden por vez, y muestra lo que devuelve.
import sqlite3, sys
db = sqlite3.connect('tienda.db', isolation_level=None)
for orden in open(sys.argv[1]).read().split(';'):
    if orden.strip():
        for fila in db.execute(orden): print(*fila)
```

## 3. `mal.sql`
```sql
DELETE FROM clientes;
```

## 4. `bien.sql`
```sql
DELETE FROM clientes
WHERE id = 2;
```

## 5. `quedan.sql`
```sql
SELECT 'Quedan:', COUNT(*)
FROM clientes;
```

## 6. `rollback.sql`
```sql
BEGIN;
DELETE FROM clientes;
SELECT 'Quedan:', COUNT(*)
FROM clientes;
ROLLBACK;
```

## 7. `commit.sql`
```sql
BEGIN;
DELETE FROM clientes
WHERE id = 2;
SELECT 'Quedan:', COUNT(*)
FROM clientes;
COMMIT;
```

Corre, en orden:
```bash
cat mal.sql
cat bien.sql
python3 crear.py
python3 correr.py mal.sql
python3 correr.py quedan.sql
cat rollback.sql
python3 crear.py
python3 correr.py rollback.sql
python3 correr.py quedan.sql
cat commit.sql
python3 crear.py
python3 correr.py commit.sql
python3 correr.py quedan.sql
```

## Qué vas a ver
- `mal.sql` no tiene `WHERE`: quedan 0 clientes.
- Con `rollback.sql`, dentro de la transacción quedan 0. Después de `ROLLBACK`, vuelven los 5.
- Con `commit.sql` se borra solo un cliente y quedan 4, ya guardado.

## Antes de borrar en serio
1. Haz una copia de la base.
2. Corre primero un `SELECT` con el mismo `WHERE` y mira qué filas salen.
3. Escribe `BEGIN;`, borra y cuenta cuántas quedan.
4. Si está bien, `COMMIT;`. Si no, `ROLLBACK;`.

## Límites
- Si borras sin `BEGIN`, el cambio se confirma solo. `ROLLBACK` ya no lo trae.
- Después de `COMMIT` tampoco hay vuelta atrás. Para eso está la copia.
- En MySQL se puede escribir `START TRANSACTION`, y las tablas tienen que ser InnoDB. Algunos programas confirman solos: revisa la opción «autocommit».
- Una transacción abierta puede hacer esperar a otras personas. No la dejes abierta.

Fuentes: sqlite.org y postgresql.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
