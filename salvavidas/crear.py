import os, sqlite3
if os.path.exists('tienda.db'): os.remove('tienda.db')
db = sqlite3.connect('tienda.db')
db.execute('CREATE TABLE clientes (id INTEGER PRIMARY KEY, nombre TEXT)')
db.executemany('INSERT INTO clientes (nombre) VALUES (?)',
               [('Ana',), ('Luis',), ('Sofia',), ('Mateo',), ('Vale',)])
db.commit()
print('Clientes: 5')
