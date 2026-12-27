# CENTAVOS — float y Decimal en Python, con código

Necesitas Python 3. Guarda cada archivo en la misma carpeta.

## 1. `suma.py`
```python
total = 0.1 + 0.2
print(total)
print(total == 0.3)
```

## 2. `trampa.py`
```python
from decimal import Decimal
print(Decimal(0.1))
print(Decimal('0.1'))
```

## 3. `caja.py`
```python
from decimal import Decimal
con_float = 0.0
con_decimal = Decimal('0')
for _ in range(1000000):
    con_float += 0.10
    con_decimal += Decimal('0.10')
print('float:  ', con_float)
print('Decimal:', con_decimal)
```

## 4. `medir.py`
```python
from decimal import Decimal
from timeit import repeat
f = [0.1] * 100000
d = [Decimal('0.1')] * 100000
tf = min(repeat(lambda: sum(f, 0.0), number=50, repeat=5))
td = min(repeat(lambda: sum(d), number=50, repeat=5))
print(f'Decimal: {td / tf:.0f} veces más lento')
```

## 5. `cerca.py`
```python
import math
total = 0.1 + 0.2
print('igual', total == 0.3)
print('cerca', math.isclose(total, 0.3))
```

## Córrelos
```bash
cat suma.py
python3 suma.py
sed -n 2,3p trampa.py
python3 trampa.py
sed -n 4,6p caja.py
python3 caja.py
python3 medir.py
sed -n 3,4p cerca.py
python3 cerca.py
```

## Qué vas a ver
- `0.1 + 0.2` da `0.30000000000000004`: en binario, 0.1 no entra exacto.
- `Decimal(0.1)` copia el error del float. `Decimal('0.1')`, con comillas, guarda 0.1 justo.
- Un millón de sumas de 0.10: el float se pasa por muy poco; Decimal da 100000.00.
- Decimal es varias veces más lento. Tu número será distinto.

## ¿Cuál elijo?
- Dinero: `Decimal`, siempre creado desde texto.
- Gráficos, medidas y cálculos científicos: `float`.
- Para comparar floats: `math.isclose`, nunca `==`.

`Decimal` también redondea cuando una división no termina, como 1 / 3: por defecto usa 28 cifras.

Fuentes: docs.python.org (aritmética de punto flotante, decimal y math.isclose).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
