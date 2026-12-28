# COPIA — Copia superficial y copia profunda, con código

Necesitas Python 3 y, para la última parte, Node. Guarda cada archivo en la misma carpeta.

## 1. `igual.py`
```python
a = [10, 9]
b = a
b[0] = 1
print('a:', a)
print('b es a:', b is a)
```
## 2. `superficial.py`
```python
import copy
notas = [['Ana', 10], ['Leo', 9]]
copia = copy.copy(notas)
copia[0][1] = 1
print('original:', notas[0])
print('copia:   ', copia[0])
```
## 3. `ids.py`
```python
import copy
notas = [['Ana', 10], ['Leo', 9]]
copia = copy.copy(notas)
print('misma lista:  ', copia is notas)
print('misma por dentro:', copia[0] is notas[0])
```
## 4. `profunda.py`
```python
import copy
notas = [['Ana', 10], ['Leo', 9]]
copia = copy.deepcopy(notas)
copia[0][1] = 1
print('original:', notas[0])
print('copia:   ', copia[0])
```
## 5. `medir.py`
```python
import copy, timeit
notas = [['Ana', 10] for _ in range(1000)]
s = min(timeit.repeat(lambda: copy.copy(notas), number=200, repeat=5))
p = min(timeit.repeat(lambda: copy.deepcopy(notas), number=200, repeat=5))
print(f'profunda: {p / s:.0f} veces más lenta')
```
## 6. `simple.py`
```python
import copy
precios = [10, 9]
copia = copy.copy(precios)
copia[0] = 1
print('original:', precios)
```
## 7. `copia.js`
```javascript
const notas = [['Ana', 10], ['Leo', 9]];
const suelta = [...notas];
const total = structuredClone(notas);
suelta[0][1] = 1;
console.log('[...notas]:     ', suelta[0][1]);
console.log('original:       ', notas[0][1]);
console.log('structuredClone:', total[0][1]);
```

## Córrelos
```bash
head -3 igual.py
python3 igual.py
sed -n 3,4p superficial.py
python3 superficial.py
python3 ids.py
sed -n 3,4p profunda.py
python3 profunda.py
python3 medir.py
sed -n 2,4p simple.py
python3 simple.py
sed -n 2,3p copia.js
node copia.js
```

## Qué vas a ver
- **`b = a`** no copia: las dos letras nombran la misma lista.
- **`copy.copy`** crea una lista nueva, pero las listas de adentro siguen compartidas.
- **`copy.deepcopy`** duplica todo. En la prueba, con mil listas chicas, fue cientos de veces más lenta. Tu número será distinto.
- En JavaScript, **`[...notas]`** copia por fuera y **`structuredClone`** copia también lo de adentro.

## ¿Cuál elijo?
- Lista con valores simples (números, textos): alcanza la superficial.
- Listas dentro de listas que vas a cambiar: profunda.
- `structuredClone` no copia funciones.

Fuentes: docs.python.org (copy) y developer.mozilla.org (structuredClone, Shallow copy).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
