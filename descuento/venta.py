import sys; sys.path.insert(0, 'tienda')
from precios import descuento
precio = 8000
print('Camiseta: $', precio * (100 - descuento) // 100)
