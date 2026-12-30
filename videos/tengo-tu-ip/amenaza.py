"""Lee una amenaza con calma: qué demuestra el número y qué no salió de ahí."""

import re

from clasificar import clasificar

MENSAJES = [
    "Tengo tu IP: 192.168.1.35. Sé dónde vives.",
    "Tu IP es 203.0.113.24. Estás en Ciudad Ejemplo.",
    "Lucía, sé que vives en la calle Falsa 123.",
]


def revisar(mensaje):
    ips = re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", mensaje)
    if not ips:
        return "Aquí no hay ninguna IP. Ese dato salió de otro lado: tómalo en serio."
    try:
        tipo = clasificar(ips[0])
    except ValueError:
        return "Ese número ni siquiera es una IP válida."
    if tipo.startswith("privada"):
        return "Es privada. Millones de casas pueden tener la misma."
    return "Puede ser tu conexión. Da una zona y un proveedor, no tu puerta."


if __name__ == "__main__":
    for m in MENSAJES:
        print("«" + m + "»")
        print("  ", revisar(m), "\n")
