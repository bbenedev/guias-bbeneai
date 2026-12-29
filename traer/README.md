# TRAER — git fetch y git pull, con comandos

Necesitas Git. Practica en una carpeta nueva y vacía.

## 1. `preparar.sh`
```bash
#!/bin/bash
# dos copias del mismo proyecto: la tuya y la de Ana
git init -q --bare -b main central.git
git clone -q central.git ana 2>/dev/null; cd ana
git config user.name Ana; git config user.email ana@example.com
echo 'precio = 10' > app.py; git add .; git commit -qm 'precio'; git push -q
cd ..; git clone -q central.git mio
cd ana; echo 'precio = 99' > app.py; git commit -qam 'sube el precio'; git push -q
```

Crea dos copias del mismo proyecto: la tuya (`mio`) y la de Ana. Dale permiso: `chmod +x preparar.sh`

## Córrelos
```bash
./preparar.sh
git -C mio fetch -q
cat mio/app.py
git -C mio diff HEAD origin/main | tail -2
git -C mio pull -q
cat mio/app.py
```

## Qué vas a ver
- Después de `fetch`, tu archivo sigue en 10: lo nuevo se descargó, pero no se mezcló.
- `git diff HEAD origin/main` muestra qué cambió, antes de aceptarlo.
- Después de `pull`, tu archivo pasa a 99.

## ¿Cuál elijo?
- Quieres mirar antes: `git fetch` y después `git diff HEAD origin/main`.
- Quieres ponerte al día: `git pull`.
- Tienes cambios sin guardar: haz un commit antes del `pull`.

Fuente: git-scm.com.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
