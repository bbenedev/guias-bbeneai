"""Dice de qué tipo es una dirección IP. No consulta internet: lee el número."""

from ipaddress import ip_address, ip_network

# Cada rango está publicado en los registros de IANA. El orden no importa: no se pisan.
RANGOS = [
    ("127.0.0.0/8", "tu propia computadora"),
    ("10.0.0.0/8", "privada"),
    ("172.16.0.0/12", "privada"),
    ("192.168.0.0/16", "privada"),
    ("100.64.0.0/10", "compartida del proveedor (CGNAT)"),
    ("192.0.2.0/24", "de ejemplo"),
    ("198.51.100.0/24", "de ejemplo"),
    ("203.0.113.0/24", "de ejemplo"),
    ("fc00::/7", "privada (IPv6)"),
    ("fe80::/10", "solo de tu red (IPv6)"),
    ("2001:db8::/32", "de ejemplo (IPv6)"),
]


def clasificar(texto):
    ip = ip_address(texto)
    for rango, nombre in RANGOS:
        if ip in ip_network(rango):
            return nombre
    # Lista corta: IANA reserva algunos rangos más que aquí no aparecen.
    return "pública"


if __name__ == "__main__":
    for ip in [
        "192.168.1.35",
        "172.20.0.4",
        "100.64.0.12",
        "203.0.113.24",
        "127.0.0.1",
        "2001:db8::35",
    ]:
        print(f"{ip:<16} {clasificar(ip)}")
