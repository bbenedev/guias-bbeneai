# 🛟 GIT — 5 comandos que salvan proyectos

1. `git reflog` — historial de todo lo que hizo HEAD. Ahí están los commits "perdidos".
2. `git reset --hard <hash>` — vuelve la rama a ese commit. Borra los cambios sin confirmar y no se recuperan: corre antes `git status` y, si hay algo, `git stash -u`.
3. `git stash -u` / `git stash pop` — aparta cambios a medias y los recupera después. Sin `-u`, los archivos nuevos quedan afuera.
4. `git restore <archivo>` — descarta los cambios de un archivo que no agregaste con `git add`. No se recuperan.
5. `git revert <hash>` — deshace un commit ya subido creando uno nuevo, sin reescribir historia.

Nota: los commits huérfanos se mantienen por un tiempo (por defecto ~30–90 días) antes de que git los limpie. Actúa pronto.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
