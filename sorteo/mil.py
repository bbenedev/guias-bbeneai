import random, sys
random.seed(2027)
sortear = getattr(random, sys.argv[1])
personas = open("personas.txt").read().split()
repetidos = 0
for _ in range(1000):
    ganan = sortear(personas, k=3)
    if len(set(ganan)) < 3:
        repetidos += 1
print(repetidos, "de 1000")
