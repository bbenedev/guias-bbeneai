# ORDEN — sort y sorted en Python, con código

Necesitas Python 3. Guarda cada archivo en la misma carpeta.

## 1. `perdi.py`
```python
notas = [7, 10, 4]
notas = notas.sort()
print(notas)
```

## 2. `misma.py`
```python
notas = [7, 10, 4]
notas.sort()
print(notas)
```

## 3. `copia.py`
```python
notas = [7, 10, 4]
orden = sorted(notas)
print(orden)
print(notas)
```

## 4. `texto.py`
```python
print(sorted('hola'))
```

## Córrelos
```bash
sed -n 1,2p perdi.py
python3 perdi.py
sed -n 1,2p misma.py
python3 misma.py
sed -n 1,2p copia.py
python3 copia.py
cat texto.py
python3 texto.py
```

## Qué vas a ver
- `notas.sort()` ordena la misma lista y devuelve `None`. Si guardas ese `None` en `notas`, pierdes la lista.
- `sorted(notas)` devuelve una lista nueva. La original no cambia.
- `sorted` acepta más cosas: un texto, un conjunto, una tupla. `sort` es solo de las listas.

## ¿Cuál elijo?
- No necesitas el orden original: `notas.sort()`, en una línea sola, sin `=`.
- Quieres conservar la original: `orden = sorted(notas)`.
- De mayor a menor: agrega `reverse=True` en cualquiera de las dos.

Fuente: docs.python.org.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
