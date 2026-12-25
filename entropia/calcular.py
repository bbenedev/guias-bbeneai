"""Bits y tiempo máximo para probar todas las combinaciones."""
import math

INTENTOS = 10_000_000_000  # por segundo, hash rápido

def mostrar(nombre, simbolos, largo):
    total = simbolos ** largo
    s = total / INTENTOS
    for unidad, div in (("años", 31_557_600), ("días", 86400), ("horas", 3600), ("segundos", 1)):
        if s >= div:
            break
    print(f"{nombre:32} {math.log2(total):5.1f} bits  {s / div:8.1f} {unidad}")

mostrar("7 minúsculas y números", 36, 7)
mostrar("7 con símbolos", 94, 7)
mostrar("4 palabras de una lista de 7776", 7776, 4)
mostrar("5 palabras de una lista de 7776", 7776, 5)
