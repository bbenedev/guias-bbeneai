"""Un router de juguete: traduce direcciones privadas a una sola pública (NAT)."""


class Router:
    def __init__(self, publica):
        self.publica = publica
        self.tabla = {}  # puerto de afuera -> (IP privada, puerto de adentro)
        self.proximo = 40001

    def sale(self, privada, puerto):
        """Un aparato de la casa abre una conexión hacia internet."""
        afuera = self.proximo
        self.proximo += 1
        self.tabla[afuera] = (privada, puerto)
        return self.publica, afuera

    def entra(self, puerto):
        """Llega algo desde internet. ¿A qué aparato le toca?"""
        return self.tabla.get(puerto)


if __name__ == "__main__":
    router = Router("203.0.113.24")
    aparatos = {
        "computadora": "192.168.1.35",
        "teléfono": "192.168.1.36",
        "televisor": "192.168.1.37",
    }
    for nombre, privada in aparatos.items():
        ip, puerto = router.sale(privada, 50000)
        print(f"{nombre:<12} {privada}:50000  ->  {ip}:{puerto}")

    print()
    print("Respuesta al puerto 40002:", router.entra(40002))
    print("Algo que nadie pidió, puerto 45000:", router.entra(45000))
