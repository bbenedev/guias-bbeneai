import csv
fila = next(csv.DictReader(open('datos.csv')))
print('como texto: ', fila['postal'])
print('como número:', int(fila['postal']))
