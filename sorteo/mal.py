from random import choices, seed
seed(8)  # para repetir la prueba
personas = open("personas.txt").read().split()
ganan = choices(personas, k=3)
print("\n".join(ganan))
