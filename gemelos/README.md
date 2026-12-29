# GEMELOS — is y == en Python, con código

Necesitas Python 3. Guarda cada archivo en la misma carpeta.

## 1. `numeros.py`
```python
x = int('5'); y = int('5')
print('5:', x is y)
x = int('5000'); y = int('5000')
print('5000:', x is y)
```

## 2. `listas.py`
```python
a = [1, 2, 3]
b = [1, 2, 3]
print('==:', a == b)
print('is:', a is b)
```

## 3. `misma.py`
```python
a = [1, 2, 3]
c = a
print('is:', a is c)
c.append(4)
print(a)
```

## 4. `nada.py`
```python
dato = None
print(dato is None)
```

## Córrelos
```bash
sed -n 3p numeros.py
python3 numeros.py
sed -n 1,2p listas.py
python3 listas.py
sed -n 2,4p misma.py
python3 misma.py
cat nada.py
python3 nada.py
```

## Qué vas a ver
- `==` compara el valor: las dos listas valen lo mismo.
- `is` pregunta si son el mismo objeto: son dos listas separadas.
- `c = a` no copia: le pone otro nombre a la misma lista.
- 5 da `True` y 5000 da `False` porque Python guarda los números chicos. El límite cambia según la versión, así que no lo uses.

## ¿Cuál elijo?
- Comparar precios, nombres, listas: `==`.
- Preguntar si falta el dato: `is None`.

Fuentes: docs.python.org y PEP 8.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
