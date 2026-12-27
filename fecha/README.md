# La fecha de un commit se puede cambiar

Cada commit guarda dos fechas: **AuthorDate** (cuándo se escribió) y **CommitDate** (cuándo se registró). Las dos salen de la compu de quien hace el commit.

## Míralas
```bash
git log -1 --format=fuller
git log --format='%ad | %cd | %s' --date=short
```

## Pruébalo en un repo de práctica
```bash
git init prueba && cd prueba
echo hola > a.txt && git add . && git commit -m "hoy"
echo x >> a.txt
GIT_AUTHOR_DATE="1999-12-31T23:59:00" git commit -am "arreglo urgente"
git log --format='%ad  %s' --date=short
echo y >> a.txt
GIT_AUTHOR_DATE="1999-12-31T23:59:00" GIT_COMMITTER_DATE="1999-12-31T23:59:00" git commit -am "las dos"
```
Si usas `export`, la fecha queda puesta para los commits siguientes. Quítala con `unset GIT_AUTHOR_DATE GIT_COMMITTER_DATE`.

## Qué sirve como prueba
La hora en que el servidor recibió el push o el pull request. Una firma prueba quién firmó y que el commit no cambió, no que la fecha sea real.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
