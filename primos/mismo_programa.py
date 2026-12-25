#!/usr/bin/env python3
"""Mismo programa que mismo_programa.js: contar primos hasta N.

Uso: python3 mismo_programa.py [N]   (N por defecto: 200000)
Imprime solo el conteo, para comparar salida y tiempo entre lenguajes.
"""
import sys

limit = int(sys.argv[1]) if len(sys.argv) > 1 else 200000

count = 0
for n in range(2, limit + 1):
    prime = True
    d = 2
    while d * d <= n:
        if n % d == 0:
            prime = False
            break
        d += 1
    if prime:
        count += 1

print(count)
