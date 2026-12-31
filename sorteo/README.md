# SORTEO — que nadie gane dos veces

`choices` devuelve cada nombre a la bolsa: puede repetirse. `sample` no lo devuelve.

Necesitas Python 3. Guarda los archivos en la misma carpeta. Los nombres son inventados.

## `personas.txt`

```text
Ana
Carla
Diego
Elena
Luz
Marta
Pablo
Sofía
```

## `mal.py`

```python
from random import choices, seed
seed(8)  # para repetir la prueba
personas = open("personas.txt").read().split()
ganan = choices(personas, k=3)
print("\n".join(ganan))
```

## `bien.py`

```python
from random import sample, seed
seed(8)  # para repetir la prueba
personas = open("personas.txt").read().split()
ganan = sample(personas, k=3)
print("\n".join(ganan))
```

## `mil.py`

```python
import random, sys
random.seed(2027)
sortear = getattr(random, sys.argv[1])
personas = open("personas.txt").read().split()
repetidos = 0
for _ in range(1000):
    ganan = sortear(personas, k=3)
    if len(set(ganan)) < 3:
        repetidos += 1
print(repetidos, "de 1000")
```

## `limpiar.py`

```python
anotados = ["Ana", "Luz", "Ana"]
print(len(anotados), "anotados")
unicos = set(anotados)
print(len(unicos), "personas")
```

## Repite la prueba

```bash
cat personas.txt
sed -n 4p mal.py
python3 mal.py
sed -n 6,10p mil.py
python3 mil.py choices
sed -n 4p bien.py
python3 bien.py
python3 mil.py sample
python3 limpiar.py
```

Con ocho personas y tres premios, `choices` repitió a alguien en 357 de 1000 sorteos. `sample`, en ninguno.

## Para tu sorteo real

- Quita la línea `seed(8)`. Está para que la prueba salga siempre igual: si la dejas, el resultado se puede adivinar.
- Limpia la lista con `sorted(set(anotados))`: `sample` no acepta un `set` directo desde Python 3.11.
- «Ana» y «ana» cuentan como dos personas. Compara por usuario o correo, no por nombre.
- Si hay premios de mucho valor, usa `secrets.SystemRandom().sample(personas, 3)`.
- Si pides más ganadores que personas, `sample` da error.

Fuente: docs.python.org/es/3/library/random.html.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
