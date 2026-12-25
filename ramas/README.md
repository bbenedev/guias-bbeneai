# RAMAS — Git Flow y trunk based, paso a paso

Copia cada bloque en una carpeta vacía. Los commits son vacíos (`--allow-empty`): sirven para ver el historial sin crear archivos.

## Git Flow: dos ramas permanentes
```bash
git init -b main demo-gitflow && cd demo-gitflow
git commit --allow-empty -m "inicio"
git switch -c develop

# función nueva: sale de develop y vuelve a develop
git switch -c feature/acceso
git commit --allow-empty -m "agregar acceso"
git switch develop
git merge --no-ff feature/acceso -m "fusionar acceso"

# versión: va a main con etiqueta y vuelve a develop
git switch -c release/1.0
git commit --allow-empty -m "preparar 1.0"
git switch main
git merge --no-ff release/1.0 -m "publicar 1.0"
git tag v1.0
git switch develop
git merge --no-ff release/1.0 -m "traer 1.0 a develop"

# arreglo urgente: sale de main y vuelve a las dos
git switch -c hotfix/error main
git commit --allow-empty -m "corregir error"
git switch main
git merge --no-ff hotfix/error -m "publicar arreglo"
git tag v1.0.1
git switch develop
git merge --no-ff hotfix/error -m "traer arreglo a develop"
```
Resultado: 9 commits y 5 fusiones.

## Trunk based: una rama permanente
Vuelve a la carpeta de afuera con `cd ..` y sigue:
```bash
git init -b main demo-trunk && cd demo-trunk
git commit --allow-empty -m "inicio"

# rama corta: vuelve pronto a main
git switch -c feature/acceso
git commit --allow-empty -m "agregar acceso"
git switch main
git merge --no-ff feature/acceso -m "fusionar acceso"

# cambio chico: directo a main
git commit --allow-empty -m "segunda mejora"
git tag v1.0

git switch -c fix/error
git commit --allow-empty -m "corregir error"
git switch main
git merge --no-ff fix/error -m "fusionar arreglo"
git tag v1.0.1
```
Resultado: 6 commits y 2 fusiones.

## Cuéntalo tú, dentro de cada repo
```bash
git branch
git rev-list --all --count
git log --all --merges --oneline | wc -l
git log --graph --oneline --all --decorate
git log --graph --all --format=%s
git tag
git log --tags --no-walk --format="%d %s"
git log --first-parent main --format=%s
git log --all --merges --format=%s
git rev-list --all --merges --count
```
Para contar los dos repos sin entrar en ellos, desde la carpeta de afuera:
```bash
git -C demo-gitflow rev-list --all --count
git -C demo-trunk rev-list --all --count
git -C demo-gitflow rev-list --all --merges --count
git -C demo-trunk rev-list --all --merges --count
```
En el video los mensajes de los commits son un poco distintos; las ramas, las etiquetas y las cuentas son las mismas.

## ¿Cuál elijo?
- **Git Flow**: si mantienes varias versiones publicadas a la vez.
- **Trunk based**: si publicas seguido, con cambios chicos y pruebas automáticas.

Fuentes: nvie.com/posts/a-successful-git-branching-model y trunkbaseddevelopment.com.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
