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
