# AZAR — random y secrets en Python, con código

Necesitas Python 3. Guarda cada archivo en la misma carpeta.

## 1. `adivinar.py`
```python
import random
random.seed(2026)
codigo = random.randint(100000, 999999)
random.seed(2026)
intento = random.randint(100000, 999999)
print('código: ', codigo)
print('intento:', intento)
```

## 2. `seguro.py`
```python
import secrets
print(secrets.choice(range(10**5, 10**6)))
print(secrets.token_hex(8))
```

## 3. `semilla.py`
```python
import secrets
print('seed' in dir(secrets))
```

## 4. `dado.py`
```python
import random
random.seed(7)
print([random.randint(1, 6) for _ in range(5)])
```

## Córrelos
```bash
sed -n 2,5p adivinar.py
python3 adivinar.py
sed -n 2,3p seguro.py
python3 seguro.py
cat semilla.py
python3 semilla.py
sed -n 2p dado.py
python3 dado.py
python3 dado.py
```

## Qué vas a ver
- Con la misma semilla, `random` da el mismo código las dos veces.
- `secrets` da valores distintos cada vez y no tiene `seed`.
- `dado.py` tiene la semilla fija y repite la misma tirada: sirve para probar un juego.

## ¿Cuál elijo?
- Juegos, simulaciones y pruebas: `random`.
- Claves, códigos de acceso y enlaces para cambiar la contraseña: `secrets`.
- Para una clave de uso real, usa al menos `secrets.token_hex(32)`.

Si no pones semilla, `random` arranca con un valor del sistema, pero igual no sirve para seguridad: la documentación aclara que sus números salen de una cuenta determinista.

Fuentes: docs.python.org (random y secrets).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
