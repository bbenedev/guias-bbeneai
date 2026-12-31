# TURNO — un buscador que encuentra con y sin tilde

Para el programa, «María» y «Maria» son distintas. Quita las tildes de las dos solo al comparar; el nombre guardado no cambia.

Necesitas Python 3. Guarda los archivos en la misma carpeta. Los turnos son inventados.

## `turnos.txt`

```text
Pedro Ruiz 9:00
María Gómez 10:30
Lucía Peña 11:15
Julia Pena 12:00
```

## `mal.py`

```python
import sys
buscado = sys.argv[1]
turnos = open("turnos.txt").read().splitlines()
hay = [t for t in turnos if buscado in t]
print("\n".join(hay) or "No tiene turno")
```

## `simple.py`

```python
from unicodedata import normalize, combining

def simple(texto):
    letras = normalize("NFD", texto.lower())
    return "".join(c for c in letras if not combining(c))
```

## `bien.py`

```python
import sys
from simple import simple
buscado = simple(sys.argv[1])
turnos = open("turnos.txt").read().splitlines()
hay = [t for t in turnos if buscado in simple(t)]
print("\n".join(hay) or "No tiene turno")
```

## `ver.py`

```python
from simple import simple
print("María" == "Maria")
print(simple("María") == simple("Maria"))
```

## Repite la prueba

```bash
cat turnos.txt
python3 mal.py Maria
python3 mal.py María
python3 ver.py
python3 bien.py maria
python3 bien.py pena
```

`mal.py` no encuentra «Maria». `bien.py` sí, aunque la escribas en minúscula.

## Cómo funciona

`NFD` separa cada letra de su tilde. Después, el programa se queda solo con las letras.

## Límites

- La ñ también se separa: «Peña» y «Pena» salen juntas. Muestra las dos y pregunta cuál es.
- No uses el texto sin tildes para guardar ni para imprimir.
- No corrige errores de escritura: «Marya» sigue sin aparecer.

Fuente: docs.python.org/es/3/library/unicodedata.html.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
