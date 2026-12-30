"""Un mapa de IP de juguete. Lugares y radios inventados: solo muestra cómo funciona."""

from ipaddress import ip_address, ip_network
from math import pi

# La base guarda REDES enteras, no casas. El radio dice cuánto puede fallar.
BASE = {
    "203.0.113.0/24": ("Ciudad Ejemplo", 20),
    "198.51.100.0/24": ("Región Ejemplo (red móvil)", 200),
    "192.0.2.0/24": ("centro del país (sin más datos)", 1000),
}


def buscar(ip):
    for red, (lugar, radio) in BASE.items():
        if ip_address(ip) in ip_network(red):
            return lugar, radio
    return None


if __name__ == "__main__":
    for ip in ["203.0.113.24", "198.51.100.20", "192.0.2.8"]:
        lugar, radio = buscar(ip)
        area = pi * radio**2
        print(f"{ip:<15} {lugar}")
        print(f"{'':<15} radio {radio} km = {area:,.0f} km² posibles\n")

    red = ip_network("203.0.113.0/24")
    respuestas = {buscar(str(ip)) for ip in red}
    print(f"{red.num_addresses} direcciones de la misma red")
    print(f"{len(respuestas)} sola respuesta en el mapa")
