# ENTROPÍA — frase larga contra clave corta y complicada

La fuerza de una clave elegida al azar se mide en bits: largo × log2(cantidad de símbolos posibles). Estos números suponen 10.000 millones de intentos por segundo contra un hash rápido:

| Clave | Bits | Tiempo para probar todo |
|---|---|---|
| 7 letras minúsculas y números | 36 | 8 segundos |
| 7 caracteres con símbolos | 46 | 2 horas |
| 4 palabras al azar (lista de 7776) | 52 | 4 días |
| 5 palabras al azar | 65 | 90 años |

Una clave como `messi10` cae todavía antes: está en todas las listas de claves filtradas.

## Cómo crear tu frase

1. Elige 5 palabras al azar, sin relación entre sí. Nada de equipos, cumpleaños ni frases de películas. Si las eliges tú, suelen ser predecibles: usa cinco dados y la lista de palabras de `https://www.eff.org/dice` (en inglés), o el generador de frases de tu gestor de contraseñas.
2. Únelas con guiones o espacios, según lo que acepte el sitio.
3. Usa una frase distinta en cada sitio y guárdala en un gestor de contraseñas.

## Calcúlalo tú

Guarda esto como `calcular.py`:

```python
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
```

```bash
python3 calcular.py
```

## Límites

- Con hashes lentos (bcrypt, Argon2) cada intento cuesta mucho más y los tiempos crecen.
- En promedio, la clave aparece en la mitad del tiempo de la tabla.
- Si la frase se filtra o la repites en dos sitios, el largo ya no te protege.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
