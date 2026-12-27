from decimal import Decimal
from timeit import repeat
f = [0.1] * 100000
d = [Decimal('0.1')] * 100000
tf = min(repeat(lambda: sum(f, 0.0), number=50, repeat=5))
td = min(repeat(lambda: sum(d), number=50, repeat=5))
print(f'Decimal: {td / tf:.0f} veces más lento')
