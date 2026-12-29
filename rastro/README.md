# RASTRO — sacar un archivo que Git ya guardaba

Necesitas Git. Practica en una carpeta nueva y vacía, con la clave de mentira.

## 1. `preparar.sh`
```bash
#!/bin/bash
# repo de práctica con un archivo secreto ya guardado en un commit
git init -q -b main . && git config user.name Ana && git config user.email ana@example.com
echo 'CLAVE=de-mentira' > .env; echo "print('hola')" > app.py
git add . && git commit -qm 'primer commit'
```

Dale permiso para ejecutarse: `chmod +x preparar.sh`

## Córrelos
```bash
./preparar.sh
echo '.env' > .gitignore
echo 'CLAVE=otra' > .env
git status -s .env
git rm --cached .env
ls .env
git commit -qam 'saco .env'
git status -s .env
git check-ignore .env
git show HEAD~1:.env
```

## Qué vas a ver
- `M .env` quiere decir «modificado»: Git lo sigue mirando aunque esté en `.gitignore`.
- `git rm --cached .env` lo saca de Git y lo deja en tu carpeta.
- Después del commit, `git check-ignore .env` confirma que ahora sí lo ignora.
- `git show HEAD~1:.env` muestra la clave vieja: sigue en la historia.

## Si ya subiste una clave real
1. Entra al servicio que te la dio, anúlala y crea otra. Es lo primero.
2. Saca el archivo con `git rm --cached` y haz el commit.
3. Borrarla de la historia no alcanza: puede seguir en las copias de otras personas.

## Para un proyecto nuevo
Escribe `.env` en `.gitignore` antes del primer commit.

Fuentes: git-scm.com (gitignore y git rm) y docs.github.com.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
