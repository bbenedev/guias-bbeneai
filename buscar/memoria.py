import sys
datos = range(1_000_000)
print('lista:', sys.getsizeof(list(datos)) // 10**6, 'MB')
print('set:  ', sys.getsizeof(set(datos)) // 10**6, 'MB')
