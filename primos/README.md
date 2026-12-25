# PRIMOS — El mismo programa en Python y en Node

Los dos cuentan cuántos números primos hay hasta 200.000. La respuesta es 17.984.

## `mismo_programa.py`
```python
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
```

## `mismo_programa.js`
```js
#!/usr/bin/env node
// Mismo programa que mismo_programa.py: contar primos hasta N.
//
// Uso: node mismo_programa.js [N]   (N por defecto: 200000)
// Imprime solo el conteo, para comparar salida y tiempo entre lenguajes.
"use strict";

const limit = process.argv[2] !== undefined ? parseInt(process.argv[2], 10) : 200000;

let count = 0;
for (let n = 2; n <= limit; n++) {
  let prime = true;
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) {
      prime = false;
      break;
    }
  }
  if (prime) count++;
}

console.log(count);
```

## Mídelo tú
```bash
time python3 mismo_programa.py
time node mismo_programa.js
```
En la computadora del video, con 5 corridas de cada uno, la mediana fue 0,478 s en Python y 0,071 s en Node. El «6.8x» que se ve en pantalla sale de dividir los tiempos sin redondear. La tuya dará otros números, según tu equipo y la carga que tenga en ese momento.

### La cuenta del video · `medir.py`
Guárdalo en la misma carpeta. Corre cinco veces cada programa y muestra la mediana.
```python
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
```

## Los comandos del video
Desde esa carpeta:
```bash
python3 medir.py
sed -n '/^count/,/break/p' mismo_programa.py
sed -n '/^let count/,/break/p' mismo_programa.js
```

## Qué significa y qué no
- Es un bucle de cálculo puro: ahí el motor de JavaScript optimiza el código que se repite.
- No dice que Node gane siempre. Si tu programa espera red o disco, los dos pueden atender varias cosas a la vez.
- Un bucle lento de Python puede pasar a un módulo compilado.

## ¿Cuál elijo?
- **JavaScript**: para la web, y con Node para servicios de red.
- **Python**: para scripts y cálculo científico.

Fuentes: docs.python.org, nodejs.org y developer.mozilla.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
