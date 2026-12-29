# DUPLICADOS — UNION y UNION ALL en SQL

Necesitas Python 3. Trae SQLite incluido. Guarda cada archivo en la misma carpeta.

## 1. `datos.sql`
```sql
CREATE TABLE enero (cliente TEXT, pago INTEGER);
CREATE TABLE febrero (cliente TEXT, pago INTEGER);
INSERT INTO enero VALUES ('Ana', 50), ('Leo', 30);
INSERT INTO febrero VALUES ('Ana', 50), ('Sol', 20);
```

## 2. `consulta.py`
```python
import sqlite3, sys
db = sqlite3.connect(':memory:')
db.executescript(open('datos.sql').read())
for fila in db.execute(open(sys.argv[1]).read()):
    print(*('NULL' if x is None else x for x in fila))
```

## 3. `suma-union.sql`
```sql
SELECT SUM(pago) FROM (
  SELECT * FROM enero
  UNION
  SELECT * FROM febrero);
```

## 4. `suma-all.sql`
```sql
SELECT SUM(pago) FROM (
  SELECT * FROM enero
  UNION ALL
  SELECT * FROM febrero);
```

## 5. `union.sql`
```sql
SELECT * FROM enero
UNION
SELECT * FROM febrero;
```

## 6. `all.sql`
```sql
SELECT * FROM enero
UNION ALL
SELECT * FROM febrero;
```

## Córrelos
```bash
cat suma-union.sql
python3 consulta.py suma-union.sql
cat suma-all.sql
python3 consulta.py suma-all.sql
cat union.sql
python3 consulta.py union.sql
cat all.sql
python3 consulta.py all.sql
```

## Qué vas a ver
- `UNION` borra las filas repetidas: Ana aparece una vez y el total da 100.
- `UNION ALL` deja todo: Ana aparece dos veces y el total da 150, el correcto.

## ¿Cuál elijo?
- Pagos, ventas, registros: `UNION ALL`.
- Una lista de nombres sin repetir: `UNION`.
- Consejo: agrega la fecha a la consulta. Así dos ventas distintas nunca parecen la misma.

Fuentes: postgresql.org y sqlite.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
