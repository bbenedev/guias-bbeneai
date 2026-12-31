# DIPLOMA — cambia una palabra sin romper otras

`replace("Ana", "Eva")` busca letras, no nombres. Por eso Anabel pasa a ser Evabel. Con `\b` a cada lado, solo cambia la palabra completa.

Necesitas Python 3. Guarda los archivos en la misma carpeta. Los nombres son inventados.

## `lista.txt`

```text
Ana Ruiz
Anabel Soto
Luz Vega
Anahí Paz
```

## `mal.py`

```python
lista = open("lista.txt").read()

lista = lista.replace("Ana", "Eva")

print(lista)
```

## `bien.py`

```python
import re
lista = open("lista.txt").read()

lista = re.sub(r"\bAna\b", "Eva", lista)

print(lista)
```

## Repite la prueba

```bash
cat lista.txt
python3 mal.py
python3 bien.py
```

El primero muestra Evabel y Evahí. El segundo cambia solo a Ana Ruiz. Ninguno modifica `lista.txt`: solo muestran el resultado.

## Sin programar

- **Word:** abre Reemplazar, toca «Más» y marca «Solo palabras completas».
- **VS Code:** abre Reemplazar y activa el botón de palabra completa (`ab` subrayado).

## Límites

- Si hay dos personas que se llaman Ana, cambia a las dos. Para una sola, busca el nombre con el apellido.
- También cambia «Ana» en «Ana María» y en «Ana-Luz».
- Distingue mayúsculas: «ana» no cambia.
- Lee la lista completa antes de imprimir.

Fuente: docs.python.org/es/3/library/re.html.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
