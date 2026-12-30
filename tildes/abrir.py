# Imita a un programa que, sin aviso, usa la codificación antigua.
datos = open('notas.csv', 'rb').read()
aviso = datos.startswith(b'\xef\xbb\xbf')
print(datos.decode('utf-8-sig' if aviso else 'cp1252'))
