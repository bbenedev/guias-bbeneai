from random import sample, seed
seed(8)  # para repetir la prueba
personas = open("personas.txt").read().split()
ganan = sample(personas, k=3)
print("\n".join(ganan))
