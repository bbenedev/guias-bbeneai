import copy
notas = [['Ana', 10], ['Leo', 9]]
copia = copy.copy(notas)
print('misma lista:  ', copia is notas)
print('misma por dentro:', copia[0] is notas[0])
