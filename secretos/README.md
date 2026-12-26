# gitleaks en 2 minutos
1. Instalar: `brew install gitleaks` / descargar binario de github.com/gitleaks/gitleaks/releases
2. Revisar TODO el historial del repo: `gitleaks git -v`
3. Bloquear antes de cada commit (pre-commit):
```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.30.1
    hooks: [{id: gitleaks}]
```
`pip install pre-commit && pre-commit install`
Si ya subiste una clave: 1) REVÓCALA y crea otra (es lo único que de verdad la anula), 2) después, si quieres, limpia el historial con git filter-repo, 3) revisa los logs del proveedor por uso no autorizado.
En GitHub activa también Secret scanning + Push protection (Settings → Advanced Security).

**Actualización 01/12/2026:** gitleaks está "completo": solo recibe parches de seguridad (última versión v8.30.1, marzo 2026). Su creador ahora desarrolla **Betterleaks** (github.com/betterleaks/betterleaks, MIT), con comandos casi iguales: `brew install betterleaks` y `betterleaks git .`. Además puede revisar una organización entera de GitHub: `betterleaks github https://github.com/TU_USUARIO`.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
