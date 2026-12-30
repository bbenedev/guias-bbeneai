# Corre un archivo .sql, una orden por vez, y muestra lo que devuelve.
import sqlite3, sys
db = sqlite3.connect('tienda.db', isolation_level=None)
for orden in open(sys.argv[1]).read().split(';'):
    if orden.strip():
        for fila in db.execute(orden): print(*fila)
