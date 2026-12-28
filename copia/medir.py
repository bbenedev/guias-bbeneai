import copy, timeit
notas = [['Ana', 10] for _ in range(1000)]
s = min(timeit.repeat(lambda: copy.copy(notas), number=200, repeat=5))
p = min(timeit.repeat(lambda: copy.deepcopy(notas), number=200, repeat=5))
print(f'profunda: {p / s:.0f} veces más lenta')
