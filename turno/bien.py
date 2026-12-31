import sys
from simple import simple
buscado = simple(sys.argv[1])
turnos = open("turnos.txt").read().splitlines()
hay = [t for t in turnos if buscado in simple(t)]
print("\n".join(hay) or "No tiene turno")
