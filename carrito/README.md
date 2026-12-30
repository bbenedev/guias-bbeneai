# CARRITO — que cada persona tenga su lista

Necesitas Python 3. Guarda los tres archivos en la misma carpeta.

## 1. `mal.py`
```python
def agregar(cosa, carrito=[]):
    carrito.append(cosa)
    return carrito

print('Ana:', agregar('zapatos'))
print('Luz:', agregar('libro'))
```

## 2. `misma.py`
```python
from mal import agregar
ana = agregar('gorra')
luz = agregar('taza')
print('¿Misma lista?', ana is luz)
```

## 3. `bien.py`
```python
def agregar(cosa, carrito=None):
    if carrito is None:
        carrito = []
    carrito.append(cosa)
    return carrito

print('Ana:', agregar('zapatos'))
print('Luz:', agregar('libro'))
```

```bash
python3 mal.py
python3 misma.py | tail -1
python3 bien.py
```

## Qué vas a ver
- `mal.py`: a Luz le aparecen los zapatos y el libro.
- `misma.py`: ¿Misma lista? True.
- `bien.py`: cada una con lo suyo.

## Búscalo en tu código
```bash
grep -rnE "def .*= ?(\[\]|\{\}|set\(\))" --include="*.py" .
```
Muestra las funciones que empiezan con una lista, un diccionario o un conjunto vacío. Puede no encontrar las que ocupan varias líneas.

## Límites
- Pasa con lo que se puede modificar: listas, diccionarios y conjuntos. Con números y textos, no.
- Solo se nota si la función cambia esa lista.
- Es un ejemplo. En una tienda de verdad, el carrito se guarda por cliente, en una base de datos.

Fuente: docs.python.org/es/3/faq/programming.html. Ana, Luz y sus compras son inventadas.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
