"""Qué se lee en el camino con HTTP y con HTTPS. No se envía nada: solo miramos los bytes."""

import ssl

SITIO = "clinica.example"
RUTA = "/turnos/resultado-de-lucia"


def pedido_http():
    """Así sale un pedido sin cifrar, letra por letra."""
    return f"GET {RUTA} HTTP/1.1\r\nHost: {SITIO}\r\n\r\n".encode()


def primer_mensaje_https():
    """El saludo real que arma Python antes de cifrar (ClientHello)."""
    entrada, salida = ssl.MemoryBIO(), ssl.MemoryBIO()  # memoria, no internet
    conexion = ssl.create_default_context().wrap_bio(
        entrada, salida, server_hostname=SITIO
    )
    try:
        conexion.do_handshake()
    except ssl.SSLWantReadError:
        pass  # normal: espera una respuesta que nunca va a llegar
    return salida.read()


def se_lee(texto, datos):
    return "SÍ se lee" if texto.encode() in datos else "no aparece"


if __name__ == "__main__":
    for nombre, datos in [
        ("HTTP", pedido_http()),
        ("HTTPS, primer mensaje", primer_mensaje_https()),
    ]:
        print(nombre)
        print(f"  sitio  {SITIO:<28} {se_lee(SITIO, datos)}")
        print(f"  página {RUTA:<28} {se_lee(RUTA, datos)}")
