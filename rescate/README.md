# RESCATE — recuperar commits borrados con git reflog

## Si te acaba de pasar
1. No borres la carpeta ni la vuelvas a clonar: el reflog está solo en tu computadora.
2. Mira los movimientos: `git reflog`
3. Busca la línea justo anterior al error y copia su código, el que está al principio (por ejemplo `e6aa59b`).
4. ¿Tienes cambios nuevos sin guardar? Guárdalos antes en un commit: el paso 5 los borra.
5. Vuelve a ese punto: `git reset --hard CODIGO`

¿No quieres mover tu rama? Crea otra con lo perdido: `git branch rescate CODIGO`

## Pruébalo sin riesgo
Necesitas Git y una terminal con bash (en Windows, Git Bash).

## 1. `preparar.sh`
```bash
#!/bin/bash
# Arma una carpeta de prueba con una semana de trabajo.
git init -q -b main tesis; cd tesis
git config user.name Demo; git config user.email demo@example.com
for d in inicio lunes martes miercoles jueves viernes; do
  echo "avance del $d" >> tesis.txt
  git add tesis.txt; git commit -q -m "$d"
done
```

Dale permiso con `chmod +x preparar.sh` y corre, en orden:
```bash
./preparar.sh
cd tesis; git log --format='%s'
git reset -q --hard HEAD~5
git log --format='%s'
git reflog -5 --format='%gd %gs'
git reset -q --hard HEAD@{1}
git log --format='%s'
echo 'sin commit' >> tesis.txt; git status -s
git reset -q --hard; tail -1 tesis.txt
```

## Límites
- Solo vuelve lo que guardaste en un commit. Un cambio sin commit no está en el reflog.
- No dura para siempre. Por defecto, Git puede borrar a los 30 días las entradas que ya no están en tu rama.
- Es local: no viaja con `git push` ni con `git clone`.

## ¿Cuál uso?
- Ver el historial de tu rama: `git log`.
- Encontrar algo perdido: `git reflog`.

Fuente: git-scm.com/docs/git-reflog.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
