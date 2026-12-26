# CARPETAS — ¿Un repo o varios?

## Monorepo: un solo repositorio
```text
mi-proyecto/
├── README.md
├── .github/workflows/ci.yml
├── apps/
│   ├── web/main.py
│   └── api/main.py
└── packages/
    └── compartido/saludo.py
```

## Varios repos: uno por componente
```text
web/          README.md · .github/workflows/ci.yml · src/
api/          README.md · .github/workflows/ci.yml · src/
compartido/   README.md · .github/workflows/ci.yml · src/
```

En esta demo: 1 README y 1 workflow contra 3 y 3.

Cuéntalo tú: entra en la carpeta que tiene tu repo (o tus repos) y corre:
```bash
find . -name README.md | wc -l
find . -path '*.github/workflows/*' -name '*.yml' | wc -l
```

En el video la cuenta la hace un script propio (`arbol.py`); estos comandos dan el mismo resultado: 1 y 1 contra 3 y 3.

Para ver rápido los títulos de un README y los comandos de Python que trae:
```bash
grep '^#' README.md
grep '^python3' README.md
```

## Un workflow mínimo · `.github/workflows/ci.yml`
```yaml
name: ci
on: [push]
jobs:
  echo:
    runs-on: ubuntu-latest
    steps:
      - run: echo "monorepo: 1 workflow para todo el repo"
```
GitHub lo encuentra solo si está en `.github/workflows` y termina en `.yml` o `.yaml`.

## Qué poner en el README
1. Qué hace el proyecto.
2. Por qué sirve.
3. Cómo empezar a usarlo.

## ¿Cuál elijo?
- **Monorepo**: si las piezas cambian juntas y comparten código. Al crecer, las automatizaciones pesan más.
- **Varios repos**: si cada pieza cambia y se publica por su lado.

## Los ejemplos del video
Necesitas Python 3 en Linux o macOS. Guarda esto como `crear.sh` en una carpeta vacía y corre `bash crear.sh`. Crea las dos estructuras con sus archivos.

### `crear.sh`
````bash
mkdir -p demo/ejemplos/monorepo demo/ejemplos/monorepo/.github/workflows demo/ejemplos/monorepo/apps/api demo/ejemplos/monorepo/apps/web demo/ejemplos/monorepo/packages/compartido demo/ejemplos/multi-repo/api demo/ejemplos/multi-repo/api/.github/workflows demo/ejemplos/multi-repo/api/src demo/ejemplos/multi-repo/compartido demo/ejemplos/multi-repo/compartido/.github/workflows demo/ejemplos/multi-repo/compartido/src demo/ejemplos/multi-repo/web demo/ejemplos/multi-repo/web/.github/workflows demo/ejemplos/multi-repo/web/src
cat > demo/ejemplos/monorepo/.github/workflows/ci.yml <<'FIN'
name: ci
on: [push]
jobs:
  echo:
    runs-on: ubuntu-latest
    steps:
      - run: echo "monorepo: 1 workflow para todo el repo"
FIN
cat > demo/ejemplos/monorepo/README.md <<'FIN'
# Demo: monorepo (1 repo)

Un solo repositorio con tres piezas:

- `apps/web/` — aplicación web de ejemplo
- `apps/api/` — API de ejemplo
- `packages/compartido/` — código compartido por ambas aplicaciones

Este README es el índice del proyecto. No hay un README por pieza.

## Cómo correrlo (desde esta carpeta)

```bash
python3 apps/web/main.py
python3 apps/api/main.py
```

Ambas aplicaciones importan el código de `packages/compartido/`.
FIN
cat > demo/ejemplos/monorepo/apps/api/main.py <<'FIN'
import sys
from pathlib import Path

# Agrega packages/ del monorepo para importar el código compartido local.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "packages"))

from compartido import saludo

print(saludo("api"))
FIN
cat > demo/ejemplos/monorepo/apps/web/main.py <<'FIN'
import sys
from pathlib import Path

# Agrega packages/ del monorepo para importar el código compartido local.
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "packages"))

from compartido import saludo

print(saludo("web"))
FIN
cat > demo/ejemplos/monorepo/packages/compartido/__init__.py <<'FIN'
from .saludo import saludo

__all__ = ["saludo"]
FIN
cat > demo/ejemplos/monorepo/packages/compartido/saludo.py <<'FIN'
def saludo(nombre: str) -> str:
    return f"Hola, {nombre}, desde compartido"
FIN
cat > demo/ejemplos/multi-repo/api/.github/workflows/ci.yml <<'FIN'
name: ci-api
on: [push]
jobs:
  echo:
    runs-on: ubuntu-latest
    steps:
      - run: echo "api: workflow propio de este repo"
FIN
cat > demo/ejemplos/multi-repo/api/README.md <<'FIN'
# Demo: repo api (1 de 3)

Repositorio independiente: solo la API.

## Cómo correrlo (desde esta carpeta)

```bash
python3 src/main.py
```
FIN
cat > demo/ejemplos/multi-repo/api/src/main.py <<'FIN'
print("api: repo independiente, sin import local compartido")
FIN
cat > demo/ejemplos/multi-repo/compartido/.github/workflows/ci.yml <<'FIN'
name: ci-compartido
on: [push]
jobs:
  echo:
    runs-on: ubuntu-latest
    steps:
      - run: echo "compartido: workflow propio de este repo"
FIN
cat > demo/ejemplos/multi-repo/compartido/README.md <<'FIN'
# Demo: repo compartido (1 de 3)

Repositorio independiente: solo el código compartido, versionado por su cuenta.

## Cómo correrlo (desde esta carpeta)

```bash
python3 src/main.py
```
FIN
cat > demo/ejemplos/multi-repo/compartido/src/main.py <<'FIN'
from saludo import saludo

print(saludo("compartido"))
FIN
cat > demo/ejemplos/multi-repo/compartido/src/saludo.py <<'FIN'
def saludo(nombre: str) -> str:
    return f"Hola, {nombre}, desde compartido"
FIN
cat > demo/ejemplos/multi-repo/web/.github/workflows/ci.yml <<'FIN'
name: ci-web
on: [push]
jobs:
  echo:
    runs-on: ubuntu-latest
    steps:
      - run: echo "web: workflow propio de este repo"
FIN
cat > demo/ejemplos/multi-repo/web/README.md <<'FIN'
# Demo: repo web (1 de 3)

Repositorio independiente: solo la web.

## Cómo correrlo (desde esta carpeta)

```bash
python3 src/main.py
```
FIN
cat > demo/ejemplos/multi-repo/web/src/main.py <<'FIN'
print("web: repo independiente, sin import local compartido")
FIN
````

Guarda también el script que dibuja el árbol y hace la cuenta, en `demo/arbol.py`. Si bajaste el repositorio, cópialo después de correr `crear.sh`: `cp arbol.py demo/`.

### `arbol.py`
```python
#!/usr/bin/env python3
"""Muestra el arbol de las dos estructuras y verifica los conteos.

Solo biblioteca estandar. No instala nada y no usa red.

Uso (desde la carpeta del corto):
    python3 demo/arbol.py
"""
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent / "ejemplos"
MONO = BASE / "monorepo"
MULTI = BASE / "multi-repo"
IGNORAR = {"__pycache__", ".git"}


def entradas(carpeta: Path):
    items = [p for p in carpeta.iterdir() if p.name not in IGNORAR]
    # Carpetas primero, luego archivos; alfabetico dentro de cada grupo.
    return sorted(items, key=lambda p: (not p.is_dir(), p.name.lower()))


def imprimir_arbol(carpeta: Path, prefijo=""):
    items = entradas(carpeta)
    for i, item in enumerate(items):
        ultimo = i == len(items) - 1
        rama = "└── " if ultimo else "├── "
        sufijo = "/" if item.is_dir() else ""
        print(f"{prefijo}{rama}{item.name}{sufijo}")
        if item.is_dir():
            extension = "    " if ultimo else "│   "
            imprimir_arbol(item, prefijo + extension)


def archivos(carpeta: Path):
    return [
        p for p in carpeta.rglob("*")
        if p.is_file() and not (IGNORAR & set(p.relative_to(carpeta).parts))
        and p.suffix != ".pyc"
    ]


def contar_workflows(raiz: Path):
    carpeta = raiz / ".github" / "workflows"
    if not carpeta.is_dir():
        return []
    return sorted(carpeta.glob("*.yml")) + sorted(carpeta.glob("*.yaml"))


def resumen(nombre, raiz, repos):
    workflows = contar_workflows(raiz) if repos == 1 else []
    if repos > 1:
        for sub in sorted(p for p in raiz.iterdir() if p.is_dir()):
            workflows += contar_workflows(sub)
    readmes = [p for p in archivos(raiz) if p.name == "README.md"]
    datos = {
        "repos": repos,
        "workflows": len(workflows),
        "readmes": len(readmes),
        "archivos": len(archivos(raiz)),
    }
    print(f"{nombre}: repos={datos['repos']} workflows={datos['workflows']} "
          f"README={datos['readmes']} archivos={datos['archivos']}")
    return datos


def workflow_valido(ruta: Path):
    texto = ruta.read_text(encoding="utf-8")
    return all(clave in texto for clave in ("on:", "jobs:", "runs-on:"))


def correr(ruta: Path):
    resultado = subprocess.run(
        [sys.executable, str(ruta)], capture_output=True, text=True, timeout=30,
    )
    salida = (resultado.stdout or resultado.stderr).strip()
    print(f"$ python3 {ruta.relative_to(BASE.parent.parent)} -> {salida}")
    return resultado.returncode == 0 and bool(salida)


def main():
    if not MONO.is_dir() or not MULTI.is_dir():
        print("Faltan las carpetas de ejemplo en demo/ejemplos/")
        return 1

    print("== MONOREPO (1 repo) ==")
    print("monorepo/")
    imprimir_arbol(MONO)
    print()
    print("== VARIOS REPOS (multi-repo) ==")
    print("multi-repo/")
    imprimir_arbol(MULTI)
    print()

    repos_multi = sorted(p for p in MULTI.iterdir() if p.is_dir())
    mono = resumen("monorepo", MONO, repos=1)
    multi = resumen("multi-repo", MULTI, repos=len(repos_multi))
    print()

    errores = []
    if mono != {"repos": 1, "workflows": 1, "readmes": 1, "archivos": 6}:
        errores.append(f"monorepo inesperado: {mono}")
    if multi["repos"] != 3 or multi["workflows"] != 3 or multi["readmes"] != 3:
        errores.append(f"multi-repo inesperado: {multi}")
    for ruta in contar_workflows(MONO):
        if not workflow_valido(ruta):
            errores.append(f"workflow invalido: {ruta}")
    for sub in repos_multi:
        for ruta in contar_workflows(sub):
            if not workflow_valido(ruta):
                errores.append(f"workflow invalido: {ruta}")

    print("== EJECUCION DE LOS EJEMPLOS ==")
    mains = [
        MONO / "apps" / "web" / "main.py",
        MONO / "apps" / "api" / "main.py",
        MULTI / "web" / "src" / "main.py",
        MULTI / "api" / "src" / "main.py",
        MULTI / "compartido" / "src" / "main.py",
    ]
    for ruta in mains:
        if not correr(ruta):
            errores.append(f"no corrio: {ruta}")
    print()

    if errores:
        for error in errores:
            print(f"ERROR: {error}")
        return 1
    print("RESULTADO: OK  monorepo=1 repo / multi-repo=3 repos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Los comandos del video, desde la carpeta donde corriste `crear.sh`:
```bash
python3 demo/arbol.py | sed -n 2,14p
python3 demo/arbol.py | sed -n 17,36p
python3 demo/arbol.py | grep repos=
find demo/ejemplos/monorepo -type f | sort
find demo/ejemplos/multi-repo -type f | sort
python3 demo/ejemplos/monorepo/apps/web/main.py
python3 demo/ejemplos/monorepo/apps/api/main.py
```
Desde `demo/ejemplos`:
```bash
ls multi-repo
find . -name README.md | sort
find . -name ci.yml | sort
```
Y desde `demo/ejemplos/monorepo`:
```bash
head -5 .github/workflows/ci.yml
grep -rh --include=main.py 'from comp' apps
```

Fuentes: docs.github.com (About READMEs, Quickstart for GitHub Actions) y learn.github.com (Monorepos).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
