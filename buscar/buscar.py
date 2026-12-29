from timeit import timeit
lista = list(range(1_000_000))
conjunto = set(lista)
a = timeit(lambda: -1 in lista, number=20) / 20
b = timeit(lambda: -1 in conjunto, number=20) / 20
print(f'lista: {a * 1e6:7.0f} µs')
print(f'set:   {b * 1e6:7.2f} µs')
assert a > b * 1000
