import tracemalloc
tracemalloc.start()
n = [x * 2 for x in range(1_000_000)]
print('lista:', tracemalloc.get_traced_memory()[0], 'bytes')
