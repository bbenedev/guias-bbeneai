import sys
from zipfile import ZipFile

with ZipFile(sys.argv[1]) as z:
    lista = z.infolist()
clave = any(a.flag_bits & 1 for a in lista)
print('Tiene clave:', 'sí' if clave else 'no')
for a in lista:
    print(a.filename)
