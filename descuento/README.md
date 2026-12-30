# DESCUENTO — quién cambió esta línea, y qué decía antes

Necesitas Git, Python 3 y bash. En Mac, cambia `sed -i` por `sed -i ''` en `preparar.sh`. Si repites la prueba, usa una carpeta nueva. Las personas y los precios son inventados.

Guarda los dos archivos en la misma carpeta y dale permiso al primero con `chmod +x preparar.sh`.

## 1. `preparar.sh`
```bash
#!/bin/bash
# Arma una tienda de prueba con tres personas y tres cambios.
git init -q -b main tienda; cd tienda
guardar() { # quién, fecha, mensaje
  export GIT_AUTHOR_DATE="$2T12:00:00" GIT_COMMITTER_DATE="$2T12:00:00"
  git add .
  git -c user.name="$1" -c user.email=demo@example.com commit -q -m "$3"
}
printf 'envio = 500\ndescuento = 10\niva = 21\n' > precios.py
guardar Ana 2027-01-04 'Primeros precios'
sed -i 's/500/600/' precios.py
guardar Sofia 2027-01-05 'Sube el envio'
sed -i 's/descuento = 10/descuento = 100/' precios.py
guardar Luis 2027-01-07 'Arreglos varios'
```

## 2. `venta.py`
```python
import sys; sys.path.insert(0, 'tienda')
from precios import descuento
precio = 8000
print('Camiseta: $', precio * (100 - descuento) // 100)
```

Primero, en esa carpeta:
```bash
./preparar.sh
python3 venta.py
```
Después entra con `cd tienda` y corre:
```bash
cat precios.py
git log --format='%an: %s'
git blame -s precios.py
git blame -L2,2 --porcelain precios.py | grep -E '^(author|summary) '
git show --format='%an %as' -U0 | grep -E '^(Luis|[-+]d)'
```

Tus códigos de commit pueden ser distintos a los del video.

## Para tu proyecto
- Ver la lista de cambios: `git log`
- Ver quién tocó cada línea: `git blame archivo`
- Solo una línea, por ejemplo la 2: `git blame -L2,2 archivo`
- Ver qué cambió en un commit: `git show CODIGO`
- Deshacerlo sin borrar la historia: `git revert CODIGO`

## Límites
- `git blame` muestra el último cambio de cada línea, no quién creó el error. Alguien pudo solo mover o acomodar el texto.
- El nombre sale de `user.name`, que cada persona configura. No prueba quién estaba en el teclado.
- Úsalo para encontrar el cambio y arreglarlo, no para acusar.

## ¿Cuál uso?
- Toda la historia: `git log`.
- Una línea: `git blame`.

Fuente: git-scm.com.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
