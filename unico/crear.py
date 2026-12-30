import os, sqlite3
if os.path.exists('tienda.db'): os.remove('tienda.db')
db = sqlite3.connect('tienda.db')
db.execute('CREATE TABLE sin_clave (pedido TEXT, monto INTEGER)')
db.execute('CREATE TABLE con_clave (pedido TEXT UNIQUE, monto INTEGER)')
print('Tablas listas')
