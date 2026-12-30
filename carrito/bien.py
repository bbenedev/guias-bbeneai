def agregar(cosa, carrito=None):
    if carrito is None:
        carrito = []
    carrito.append(cosa)
    return carrito

print('Ana:', agregar('zapatos'))
print('Luz:', agregar('libro'))
