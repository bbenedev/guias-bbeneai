# AHORRO — lista o generador en Python, con código

Necesitas Python 3. Guarda cada archivo en la misma carpeta.

## 1. `lista.py`
```python
import tracemalloc
tracemalloc.start()
n = [x * 2 for x in range(1_000_000)]
print('lista:', tracemalloc.get_traced_memory()[0], 'bytes')
```

## 2. `generador.py`
```python
import tracemalloc
tracemalloc.start()
n = (x * 2 for x in range(1_000_000))
print('generador:', tracemalloc.get_traced_memory()[0], 'bytes')
```

## 3. `dosveces.py`
```python
n = (x * 2 for x in range(4))
print(sum(n))
print(sum(n))
```

## 4. `tercero.py`
```python
n = (x * 2 for x in range(4))
try: print(n[2])
except TypeError as e: print(e)
```

## Córrelos
```bash
sed -n 3p lista.py
python3 lista.py
sed -n 3p generador.py
python3 generador.py
cat dosveces.py
python3 dosveces.py
python3 tercero.py
```

## Qué vas a ver
- La lista ocupa unos 40 MB, contando los números que guarda. El generador, menos de 400 bytes. El número exacto cambia según tu versión de Python.
- `tracemalloc` es la herramienta de Python que mide la memoria que pide tu programa.
- El generador se usa una vez: la segunda suma da 0.
- No tiene posiciones: `n[2]` da error.

## ¿Cuál elijo?
- Recorres los datos una sola vez, o son muchísimos: generador.
- Los usas varias veces, o necesitas una posición: lista.

Fuente: docs.python.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
