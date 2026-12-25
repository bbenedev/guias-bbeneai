# 🛟 GIT — 5 comandos que salvan proyectos

1. `git reflog` — historial de todo lo que hizo HEAD. Ahí están los commits "perdidos".
2. `git reset --hard <hash>` — vuelve la rama a ese commit (ojo: descarta cambios sin commitear).
3. `git stash` / `git stash pop` — guarda cambios a medias sin commitear y recupéralos después.
4. `git restore <archivo>` — descarta cambios de un archivo y vuelve a la última versión guardada.
5. `git revert <hash>` — deshace un commit ya subido creando uno nuevo, sin reescribir historia.

Nota: los commits huérfanos se mantienen por un tiempo (por defecto ~30–90 días) antes de que git los limpie. Actúa pronto.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
