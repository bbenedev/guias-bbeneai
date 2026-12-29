# CEROS — número o texto en Python, con código

Necesitas Python 3. Guarda cada archivo en la misma carpeta.

## 1. `telefono.py`
```python
print(int('0341555010'))
print('0341555010')
```

## 2. `datos.csv`
```csv
nombre,postal
Ana,01001
Leo,28013
```

## 3. `postal.py`
```python
import csv
fila = next(csv.DictReader(open('datos.csv')))
print('como texto: ', fila['postal'])
print('como número:', int(fila['postal']))
```

## 4. `sumar.py`
```python
print('2' + '2')
print(2 + 2)
```

## 5. `ordenar.py`
```python
print(sorted(['1', '10', '9']))
print(sorted([1, 10, 9]))
```

## Córrelos
```bash
cat telefono.py
python3 telefono.py
head -2 datos.csv
python3 postal.py
cat sumar.py
python3 sumar.py
cat ordenar.py
python3 ordenar.py
```

## Qué vas a ver
- Como número, el teléfono pierde el primer cero. Entre comillas, lo conserva.
- `'2' + '2'` da `22`, porque pega los textos. `2 + 2` da `4`.
- Ordenados como texto, el `10` queda antes que el `9`: Python compara letra por letra.

## ¿Cuál elijo?
- ¿Vas a hacer cuentas con el dato? Número: precio, edad, cantidad.
- ¿Solo lo guardas y lo muestras? Texto: teléfono, código postal, documento.
- Si te llega un texto y necesitas la cuenta, conviértelo con `int()` en ese momento.

Fuente: docs.python.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
