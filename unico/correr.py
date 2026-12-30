import sqlite3, sys
db = sqlite3.connect('tienda.db')
try:
    for fila in db.execute(open(sys.argv[1]).read()): print('Cobros:', *fila)
    db.commit()
except sqlite3.IntegrityError as error: print('Error:', error)
