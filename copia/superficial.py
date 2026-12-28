import copy
notas = [['Ana', 10], ['Leo', 9]]
copia = copy.copy(notas)
copia[0][1] = 1
print('original:', notas[0])
print('copia:   ', copia[0])
