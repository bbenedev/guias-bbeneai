"""El cuaderno del proveedor: varias casas salen con la misma IP pública (CGNAT)."""

from dataclasses import dataclass

PUBLICA = "198.51.100.20"


@dataclass
class Anotacion:
    cliente: str
    interna: str  # la que el proveedor le da al router de esa casa
    puertos: range  # los puertos de la IP pública que le tocan
    desde: str
    hasta: str


# Clientes inventados. El texto "20:00" se compara bien porque siempre tiene 5 letras.
CUADERNO = [
    Anotacion("Casa A", "100.64.0.11", range(10000, 20000), "18:00", "22:00"),
    Anotacion("Casa B", "100.64.0.12", range(20000, 30000), "18:00", "22:00"),
    Anotacion("Casa C", "100.64.0.13", range(30000, 40000), "18:00", "22:00"),
    Anotacion("Casa D", "100.64.0.14", range(20000, 30000), "22:00", "23:59"),
]


def quien(ip, hora=None, puerto=None):
    """Cada dato que falta deja más casas posibles."""
    if ip != PUBLICA:
        return []
    return [
        a.cliente
        for a in CUADERNO
        if (hora is None or a.desde <= hora < a.hasta)
        and (puerto is None or puerto in a.puertos)
    ]


if __name__ == "__main__":
    print("Solo la IP:          ", quien(PUBLICA))
    print("IP + hora:           ", quien(PUBLICA, "21:15"))
    print("IP + hora + puerto:  ", quien(PUBLICA, "21:15", 24810))
    print("Una hora más tarde:  ", quien(PUBLICA, "22:15", 24810))
