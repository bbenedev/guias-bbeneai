# PERMISO — 644 y 755 en Linux

Necesitas Linux, macOS o WSL. `stat -c` es de Linux; en macOS usa `ls -l`.

## 1. `hola.sh`
```bash
#!/bin/bash
echo "hola, funciono"
```

## Córrelos
```bash
(./hola.sh || true) 2>&1 | grep -o "Perm.*"
stat -c '%a %A' hola.sh
chmod 755 hola.sh
./hola.sh
stat -c '%a %A' hola.sh
LC_ALL=C MANWIDTH=70 man chmod | grep -o "values 4.*1"
```

## Cómo se arma el número
- Leer vale 4, escribir vale 2, ejecutar vale 1. Se suman.
- El primero es para ti, el segundo para tu grupo, el tercero para el resto.
- 644: tú lees y escribes; los demás solo leen.
- 755: tú haces todo; los demás leen y ejecutan.

## ¿Cuál elijo?
- Notas, fotos, páginas: 644.
- Programas y scripts: 755.
- Archivos con claves: 600, solo para ti.
- 777 deja que cualquier usuario del equipo cambie el archivo. Evítalo.

Fuente: manual de chmod (GNU coreutils).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
