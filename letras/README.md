# LETRAS — Por qué se rompe la ñ: UTF-8 y Latin-1, con código

Necesitas Python 3. Guarda cada archivo en la misma carpeta.

## 1. `guardar.py`
```python
texto = 'mañana'
with open('nota.txt', 'w', encoding='utf-8') as f:
    f.write(texto)
```

## 2. `leer.py`
```python
print(open('nota.txt', encoding='latin-1').read())
print(open('nota.txt', encoding='utf-8').read())
```

## 3. `bytes.py`
```python
print('utf-8:  ', 'ñ'.encode('utf-8').hex(' '))
print('latin-1:', 'ñ'.encode('latin-1').hex(' '))
```

## 4. `emoji.py`
```python
try:
    '👍'.encode('latin-1')
except UnicodeEncodeError:
    print('latin-1: no puede')
print('utf-8:', len('👍'.encode('utf-8')), 'bytes')
```

## 5. `arreglar.py`
```python
roto = 'maÃ±ana'
print(roto.encode('latin-1').decode('utf-8'))
```

## Córrelos
```bash
cat guardar.py
python3 guardar.py; cat leer.py
python3 leer.py
python3 bytes.py
python3 emoji.py
cat arreglar.py
python3 arreglar.py
grep -o "encoding='utf-8'" guardar.py leer.py
```

## Qué vas a ver
- El mismo archivo se lee como `maÃ±ana` con Latin-1 y como `mañana` con UTF-8.
- En UTF-8, la ñ son dos bytes: `c3 b1`. En Latin-1, uno: `f1`.
- Latin-1 tiene 256 lugares y un emoji no entra. UTF-8 usa de uno a cuatro bytes.
- `arreglar.py` hace el camino inverso. Solo funciona si el texto se leyó mal una vez y no se perdió nada.

## ¿Cuál elijo?
- Archivos nuevos: UTF-8, y escrito siempre: `encoding='utf-8'`.
- Un sistema viejo que pide Latin-1: Latin-1 al leer, y conviertes a UTF-8 al guardar.
- Si ves `Ã` seguida de un símbolo raro, casi seguro es UTF-8 leído con Latin-1.

Fuentes: docs.python.org (Unicode HOWTO) y developer.mozilla.org (UTF-8).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
