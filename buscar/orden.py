letras = ['c', 'a', 'b', 'a']
print(list(dict.fromkeys(letras)))
try:
    set(letras)[0]
except TypeError:
    print('set: sin posiciones')
