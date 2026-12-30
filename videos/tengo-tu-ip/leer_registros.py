"""Lee el registro de la página: qué quedó anotado y qué no."""

import json
from collections import defaultdict

from pagina import REGISTRO

NO_ESTA = ["nombre", "calle", "teléfono", "correo"]


def leer():
    if not REGISTRO.exists():
        return []
    lineas = REGISTRO.read_text(encoding="utf-8").splitlines()
    return [json.loads(linea) for linea in lineas]


if __name__ == "__main__":
    visitas = leer()
    por_visitante = defaultdict(list)
    for v in visitas:
        por_visitante[v["visitante"]].append(v)

    print(f"{len(visitas)} visitas, {len(por_visitante)} navegadores\n")
    for quien, lista in por_visitante.items():
        print(f"navegador {quien}")
        for v in lista:
            print(f"  {v['hora']}  {v['ip']}:{v['puerto']}  {v['pagina']}")

    anotado = set().union(*visitas) if visitas else set()
    print("\nLa página anotó:", ", ".join(sorted(anotado)))
    print("No le llegó:", ", ".join(c for c in NO_ESTA if c not in anotado))
