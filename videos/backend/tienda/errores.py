"""Un error de la tienda sabe qué número HTTP le toca y qué se le puede contar al cliente."""


class Error(Exception):
    def __init__(self, codigo, mensaje):
        super().__init__(mensaje)
        self.codigo = codigo
        self.mensaje = mensaje
