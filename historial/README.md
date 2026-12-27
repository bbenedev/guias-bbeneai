# HISTORIAL — Merge y rebase sin romper nada

## 1. Crea dos repos iguales · `armar_repos.sh`
En una carpeta vacía:
```bash
#!/bin/bash
# Dos copias del mismo historial: una se une con merge, la otra con rebase.
set -e; export GIT_AUTHOR_NAME=Demo GIT_COMMITTER_NAME=Demo GIT_AUTHOR_EMAIL=demo@example.com GIT_COMMITTER_EMAIL=demo@example.com GIT_CONFIG_GLOBAL=/dev/null
export GIT_AUTHOR_DATE="2026-12-20T10:00:00Z" GIT_COMMITTER_DATE="2026-12-20T10:00:00Z"
for r in con-merge con-rebase; do
  rm -rf $r; git init -q -b main $r; cd $r; git config user.name Demo; git config user.email demo@example.com
  g() { echo "$2" > "$1"; git add "$1"; git commit -q -m "$3"; }
  g app.txt inicio "inicio"; git switch -q -c login; g login.txt a "formulario"; g clave.txt b "validar clave"
  git switch -q main; g precio.txt c "arreglar precio"; git switch -q login; cd ..
done
```
```bash
bash armar_repos.sh
```

## 2. Une uno con merge
```bash
cd con-merge
git log --graph --oneline --all
git switch main
git merge --no-edit login
git log --graph --oneline
cd ..
```

## 3. Une el otro con rebase
```bash
cd con-rebase
git log --oneline login        # anota los códigos
git switch login
git rebase main
git log --graph --oneline      # los códigos cambiaron
cd ..
```

## 4. Compara los archivos
```bash
diff -r --exclude=.git con-merge con-rebase && echo 'archivos iguales'
```

En el video, el cambio de rama y la unión van en una sola línea, sin mensajes de Git:
```bash
git switch -q main && git merge login --no-edit -q     # dentro de con-merge
git switch -q login && git rebase -q main              # dentro de con-rebase
```
Los códigos de partida son los del video. Los de los commits nuevos serán otros: dependen de la fecha en que los creas.

## ¿Cuál elijo?
- **Rebase**: para ordenar tu rama antes de compartirla.
- **Merge**: para unir trabajo que otros ya tienen.
- Si un rebase se complica, `git rebase --abort` te devuelve al punto de partida.

Fuente: git-scm.com (Pro Git, Git Branching - Rebasing; git-merge).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
