#!/usr/bin/env python3
"""Mide el mismo programa en Python y en Node, y verifica que den lo mismo.

Uso: python3 medir.py [N]   (N por defecto: 200000; corridas por lenguaje: 5)
Mide el proceso completo (arranque incluido) con time.perf_counter y
reporta la mediana. Sale con código 1 si las salidas no coinciden
y con código 2 si N no está entre 1 y 2000000.
"""
import statistics
import subprocess
import sys
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent
N = sys.argv[1] if len(sys.argv) > 1 else "200000"
RUNS = 5


def medir(nombre, comando):
    tiempos = []
    salidas = set()
    for _ in range(RUNS):
        inicio = time.perf_counter()
        resultado = subprocess.run(
            comando, capture_output=True, text=True, check=True
        )
        tiempos.append(time.perf_counter() - inicio)
        salidas.add(resultado.stdout.strip())
    return nombre, statistics.median(tiempos), salidas


def main():
    try:
        n = int(N)
    except ValueError:
        print(f"ERROR: N debe ser un entero entre 1 y 2000000 (recibido: {N!r}).")
        return 2
    if not 1 <= n <= 2000000:
        print(f"ERROR: N debe estar entre 1 y 2000000 (recibido: {n}).")
        return 2

    python = medir(
        "Python",
        [sys.executable, str(BASE / "mismo_programa.py"), N],
    )
    node = medir(
        "Node",
        ["node", str(BASE / "mismo_programa.js"), N],
    )

    print(f"N={N}  corridas por lenguaje={RUNS}  (mediana del proceso completo)")
    for nombre, mediana, salidas in (python, node):
        print(f"{nombre:7s} {mediana:6.3f} s   salida={sorted(salidas)}")

    if python[2] != node[2] or len(python[2]) != 1:
        print("ERROR: las salidas no coinciden.")
        return 1

    ratio = python[1] / node[1] if node[1] > 0 else float("inf")
    print(f"Resultado en ambos: {next(iter(python[2]))}")
    print(f"En esta computadora, Python tardó {ratio:.1f}x lo que Node en este bucle.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
