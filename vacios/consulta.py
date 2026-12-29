import sqlite3, sys
db = sqlite3.connect(':memory:')
db.executescript(open('datos.sql').read())
for fila in db.execute(open(sys.argv[1]).read()):
    print(*('NULL' if x is None else x for x in fila))
