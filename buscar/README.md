# BUSCAR — Lista y set en Python, con código

Necesitas Python 3. Guarda cada archivo en la misma carpeta.

## 1. `buscar.py`
```python
from timeit import timeit
lista = list(range(1_000_000))
conjunto = set(lista)
a = timeit(lambda: -1 in lista, number=20) / 20
b = timeit(lambda: -1 in conjunto, number=20) / 20
print(f'lista: {a * 1e6:7.0f} µs')
print(f'set:   {b * 1e6:7.2f} µs')
assert a > b * 1000
```

## 2. `repetidos.py`
```python
correos = ['ana', 'leo', 'ana', 'sol']
print(len(correos), 'en la lista')
print(len(set(correos)), 'en el set')
```

## 3. `orden.py`
```python
letras = ['c', 'a', 'b', 'a']
print(list(dict.fromkeys(letras)))
try:
    set(letras)[0]
except TypeError:
    print('set: sin posiciones')
```

## 4. `memoria.py`
```python
import sys
datos = range(1_000_000)
print('lista:', sys.getsizeof(list(datos)) // 10**6, 'MB')
print('set:  ', sys.getsizeof(set(datos)) // 10**6, 'MB')
```

## 5. `cero.py`
```python
print(set('cab')[0])
```

## Córrelos
```bash
sed -n 4,5p buscar.py
python3 buscar.py
head -1 repetidos.py
python3 repetidos.py
sed -n 2p orden.py
python3 orden.py
cat cero.py
(python3 cero.py || true) 2>&1 | tail -1
python3 memoria.py
```

## Qué vas a ver
- Buscar en la lista un número que no está obliga a mirar el millón. En el set, no. Tus tiempos serán distintos.
- El set guarda cada valor una sola vez.
- El set no tiene posiciones: `set('cab')[0]` da `TypeError`.
- `list(dict.fromkeys(letras))` quita repetidos y respeta el orden.
- El set ocupa más memoria: aquí, 33 MB contra 8 MB, sin contar los números.

## ¿Cuál elijo?
- Importa el orden o hay repetidos que quieres conservar: lista.
- Solo quieres saber si algo está, muchas veces: set.
- Con pocos datos, la diferencia no se nota.

Fuentes: docs.python.org (Estructuras de datos) y wiki.python.org (TimeComplexity).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
