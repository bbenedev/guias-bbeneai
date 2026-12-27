# DESHACER — Prueba git reset y git revert sin romper nada

Necesitas Git. En Windows, usa Git Bash. Hazlo en una carpeta nueva y vacía.

## 1. Crea el proyecto de prueba
Guarda esto como `preparar.sh`:
```bash
#!/bin/bash
# Crea un repositorio de prueba con tres commits y dos copias iguales
set -e
export GIT_AUTHOR_NAME=demo GIT_AUTHOR_EMAIL=demo@example.com GIT_COMMITTER_NAME=demo GIT_COMMITTER_EMAIL=demo@example.com
rm -rf con-reset con-revert remoto-a.git remoto-b.git
git init -q -b main con-reset; cd con-reset
git config user.name demo; git config user.email demo@example.com
echo 'precio = 100' > tienda.py; git add .; git commit -qm 'crea la tienda'
echo 'envio = 5' >> tienda.py; git commit -qam 'suma el envio'
echo 'precio = 0' >> tienda.py; git commit -qam 'pone precio cero'
cd ..; cp -r con-reset con-revert
for x in a:con-reset b:con-revert; do git clone -q --bare con-reset remoto-${x%%:*}.git; git -C ${x##*:} remote add origin ../remoto-${x%%:*}.git; git -C ${x##*:} fetch -q; git -C ${x##*:} branch -q -u origin/main; done
```
Dale permiso y córrelo. Crea dos carpetas iguales con tres commits cada una:
```bash
chmod +x preparar.sh
./preparar.sh
```

## 2. Deshaz con reset
```bash
cd con-reset
git log --format='%s'
git reset -q --hard HEAD~1
git log --format='%s'
git push 2>&1 | grep '!' || true
```
El último commit sale del historial. Como el remoto todavía lo tiene, Git rechaza el push.

## 3. Deshaz con revert
```bash
cd ../con-revert
git revert --no-edit HEAD > /dev/null
git log --format='%s'
git show --format= HEAD | grep '^[-+][a-z]'
git push 2>&1 | grep -o 'main -> main.*'
git status -sb
```
Aparece un commit nuevo que quita el cambio, y el push entra.

## 4. El peligro de --hard
```bash
cd ../con-reset
echo 'oferta = 1' >> tienda.py; git status -s
git reset -q --hard; tail -1 tienda.py
```
La línea que no estaba en ningún commit desapareció. El reflog no la puede recuperar.

## 5. Recupera un commit perdido
```bash
git reflog --format='%h %s' | grep cero
git reset -q --hard $(git reflog --format='%h %s' | grep cero | cut -d' ' -f1)
git log -1 --format='%s'
```
El reflog es local y sus entradas vencen con el tiempo, así que no lo dejes para después.

## ¿Cuál elijo?
- **Ya lo compartiste:** `git revert`. No cambia el historial de los demás.
- **Es solo tuyo:** `git reset`. Sin `--hard`, los cambios quedan en tus archivos.

Fuentes: git-scm.com (git-reset, git-revert, git-reflog, git-push).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
