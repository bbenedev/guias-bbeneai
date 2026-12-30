# UNICO — que un pedido no se guarde dos veces

Necesitas Python 3. Usa SQLite, que ya viene con Python. El pedido es inventado.

Guarda todos los archivos en la misma carpeta.

## 1. `crear.py`
```python
import os, sqlite3
if os.path.exists('tienda.db'): os.remove('tienda.db')
db = sqlite3.connect('tienda.db')
db.execute('CREATE TABLE sin_clave (pedido TEXT, monto INTEGER)')
db.execute('CREATE TABLE con_clave (pedido TEXT UNIQUE, monto INTEGER)')
print('Tablas listas')
```

## 2. `correr.py`
```python
import sqlite3, sys
db = sqlite3.connect('tienda.db')
try:
    for fila in db.execute(open(sys.argv[1]).read()): print('Cobros:', *fila)
    db.commit()
except sqlite3.IntegrityError as error: print('Error:', error)
```

## 3. `sin.sql`
```sql
INSERT INTO sin_clave
VALUES ('A-15', 8000);
```

## 4. `cuenta-sin.sql`
```sql
SELECT count(*) FROM sin_clave;
```

## 5. `tabla.sql`
```sql
CREATE TABLE con_clave (
  pedido TEXT UNIQUE,
  monto INTEGER
);
```

## 6. `con.sql`
```sql
INSERT INTO con_clave
VALUES ('A-15', 8000);
```

## 7. `calma.sql`
```sql
INSERT INTO con_clave
VALUES ('A-15', 8000)
ON CONFLICT DO NOTHING;
```

## 8. `cuenta-con.sql`
```sql
SELECT count(*) FROM con_clave;
```

Corre, en orden:
```bash
cat sin.sql
python3 crear.py
python3 correr.py sin.sql
python3 correr.py sin.sql
python3 correr.py cuenta-sin.sql
cat tabla.sql
python3 crear.py
python3 correr.py con.sql
python3 correr.py con.sql | fold -sw 24
cat calma.sql
python3 crear.py
python3 correr.py calma.sql
python3 correr.py calma.sql
python3 correr.py cuenta-con.sql
```

## Qué vas a ver
- Sin `UNIQUE`: quedan 2 cobros del mismo pedido.
- Con `UNIQUE`: el segundo intento da error y no se guarda.
- Con `ON CONFLICT DO NOTHING`: no da error y queda 1.

## En tu proyecto
1. Usa un número de pedido que se cree una sola vez, antes de mostrar el botón.
2. Ponle `UNIQUE` a esa columna. Si ya hay repetidos, resuélvelos primero.
3. Guarda el pedido, y cobra solo si se guardó.
4. Mira si tu servicio de pagos acepta una «clave de idempotencia»: evita cobrar dos veces por el mismo intento.

## Límites
- Esto cuida tu tabla. No devuelve un cobro que el banco ya hizo.
- `ON CONFLICT` funciona en SQLite y PostgreSQL. En MySQL se escribe distinto.
- `DO NOTHING` no avisa. Si necesitas saberlo, mira cuántas filas se agregaron.

Fuentes: sqlite.org y postgresql.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
