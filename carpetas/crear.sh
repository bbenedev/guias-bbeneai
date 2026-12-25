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
