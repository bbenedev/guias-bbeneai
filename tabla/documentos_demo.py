"""La misma consulta, en un almacen de documentos JSON (sin MongoDB).

Esto imita la idea de un documento por tarea: cada documento es un
objeto JSON con sus campos. No es MongoDB: es una lista de dicts
cargada desde tareas.json con el modulo json de Python.
"""
import json
from pathlib import Path

AQUI = Path(__file__).parent


def cargar_documentos() -> list[dict]:
    with open(AQUI / "tareas.json", encoding="utf-8") as f:
        return json.load(f)


def consultar(documentos: list[dict]) -> list[dict]:
    resultado = [
        d
        for d in documentos
        if d.get("estado") == "pendiente" and d.get("prioridad", 0) >= 2
    ]
    return sorted(resultado, key=lambda d: (-d["prioridad"], d["id"]))


if __name__ == "__main__":
    resultado = consultar(cargar_documentos())
    print("documentos con estado == 'pendiente' y prioridad >= 2")
    print("orden: prioridad desc., id asc.")
    print(f"Documentos: {len(resultado)}")
    for doc in resultado:
        print(doc)
