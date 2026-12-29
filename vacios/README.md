# VACIOS — buscar datos que faltan en SQL

Necesitas Python 3. Trae SQLite incluido. Guarda cada archivo en la misma carpeta.

## 1. `datos.sql`
```sql
CREATE TABLE clientes (nombre TEXT, tel TEXT, ciudad TEXT);
INSERT INTO clientes VALUES
 ('Ana', '555-01', 'Madrid'), ('Leo', NULL, 'Lima'),
 ('Sol', '555-03', NULL), ('Paz', NULL, 'Madrid');
```

## 2. `consulta.py`
```python
import sqlite3, sys
db = sqlite3.connect(':memory:')
db.executescript(open('datos.sql').read())
for fila in db.execute(open(sys.argv[1]).read()):
    print(*('NULL' if x is None else x for x in fila))
```

## 3. `contar.sh`
```bash
#!/bin/bash
echo "filas: $(python3 consulta.py $1 | wc -l)"
```

## 4. `igual.sql`
```sql
SELECT nombre FROM clientes
WHERE tel = NULL;
```

## 5. `todos.sql`
```sql
SELECT nombre, tel FROM clientes;
```

## 6. `compara.sql`
```sql
SELECT NULL = NULL;
```

## 7. `is.sql`
```sql
SELECT nombre FROM clientes
WHERE tel IS NULL;
```

## 8. `distinto.sql`
```sql
SELECT nombre, ciudad
FROM clientes
WHERE ciudad <> 'Madrid';
```

## 9. `ciudades.sql`
```sql
SELECT nombre, ciudad FROM clientes;
```

Dale permiso al contador: `chmod +x contar.sh`

## Córrelos
```bash
cat igual.sql
./contar.sh igual.sql
python3 consulta.py todos.sql
cat compara.sql
python3 consulta.py compara.sql
cat is.sql
python3 consulta.py is.sql
cat distinto.sql
python3 consulta.py distinto.sql
python3 consulta.py ciudades.sql
```

## Qué vas a ver
- `tel = NULL` devuelve cero filas, aunque hay dos clientes sin teléfono.
- `NULL = NULL` no da verdadero: da `NULL`.
- `tel IS NULL` encuentra a Leo y a Paz.
- `ciudad <> 'Madrid'` deja afuera a Sol, que no tiene ciudad.

## ¿Cuál elijo?
- Buscas un valor: `=`.
- Buscas lo que falta: `IS NULL`. Lo contrario: `IS NOT NULL`.
- Quieres los que no son de Madrid, con los vacíos incluidos: `WHERE ciudad <> 'Madrid' OR ciudad IS NULL`.

Fuentes: postgresql.org y sqlite.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
