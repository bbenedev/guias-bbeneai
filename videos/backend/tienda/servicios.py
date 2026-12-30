"""Las reglas del negocio. No sabe qué es HTTP."""

import sqlite3
import time

from . import seguridad
from .errores import Error

UNA_SEMANA = 7 * 24 * 3600
QUINCE_MINUTOS = 15 * 60
CLAVE_FALSA = seguridad.guardar_clave("nadie usa esta clave")


class Servicios:
    def __init__(self, datos, freno=None):
        self.datos = datos
        self.freno = freno or seguridad.Freno(maximo=5, segundos=60)

    def registrar(self, correo, clave):
        if len(clave) < 15:
            raise Error(422, "La clave necesita 15 letras o más")
        try:
            with self.datos.todo_o_nada() as db:
                db.execute(
                    "INSERT INTO usuarios (correo, clave) VALUES (?, ?)",
                    (correo, seguridad.guardar_clave(clave)),
                )
        except sqlite3.IntegrityError:
            raise Error(409, "No se pudo crear la cuenta") from None

    def entrar(self, correo, clave):
        if not self.freno.permite(correo):
            raise Error(429, "Demasiados intentos. Espera un minuto")
        u = self.datos.usuario_por_correo(correo)
        bien = seguridad.clave_correcta(clave, u["clave"] if u else CLAVE_FALSA)
        if not (u and bien):
            raise Error(401, "Correo o clave incorrectos")
        codigo = seguridad.codigo_nuevo()
        with self.datos.todo_o_nada() as db:
            db.execute(
                "INSERT INTO sesiones VALUES (?, ?, ?)",
                (seguridad.huella(codigo), u["id"], time.time() + UNA_SEMANA),
            )
        return codigo

    def quien_es(self, codigo):
        u = self.datos.usuario_de_sesion(seguridad.huella(codigo), time.time())
        if not u:
            raise Error(401, "Inicia sesión")
        return u

    def salir(self, codigo):
        with self.datos.todo_o_nada() as db:
            db.execute("DELETE FROM sesiones WHERE huella = ?", (seguridad.huella(codigo),))

    def pedir_cambio(self, correo):
        """Devuelve el código para mandarlo por correo. La API responde lo mismo exista o no la cuenta."""
        u = self.datos.usuario_por_correo(correo)
        if not u:
            return None
        codigo = seguridad.codigo_nuevo()
        with self.datos.todo_o_nada() as db:
            db.execute("DELETE FROM cambios_de_clave WHERE usuario_id = ?", (u["id"],))
            db.execute(
                "INSERT INTO cambios_de_clave VALUES (?, ?, ?)",
                (seguridad.huella(codigo), u["id"], time.time() + QUINCE_MINUTOS),
            )
        return codigo

    def cambiar_clave(self, codigo, nueva):
        if len(nueva) < 15:
            raise Error(422, "La clave necesita 15 letras o más")
        clave = seguridad.guardar_clave(nueva)
        with self.datos.todo_o_nada() as db:
            fila = db.execute(
                "DELETE FROM cambios_de_clave WHERE huella = ? AND vence > ? RETURNING usuario_id",
                (seguridad.huella(codigo), time.time()),
            ).fetchone()
            if not fila:
                raise Error(400, "Ese enlace ya no sirve")
            db.execute("UPDATE usuarios SET clave = ? WHERE id = ?", (clave, fila["usuario_id"]))
            db.execute("DELETE FROM sesiones WHERE usuario_id = ?", (fila["usuario_id"],))

    def ver_pedido(self, usuario, pedido_id):
        p = self.datos.pedido_de(pedido_id, usuario["id"])
        if not p:
            raise Error(404, "Ese pedido no existe")
        return dict(p)

    def comprar(self, usuario, producto_id, direccion, llave):
        with self.datos.todo_o_nada() as db:
            ya = db.execute(
                "SELECT id, total FROM pedidos WHERE usuario_id = ? AND llave = ?",
                (usuario["id"], llave),
            ).fetchone()
            if ya:
                return {"pedido": ya["id"], "total": ya["total"], "repetido": True}
            queda = db.execute(
                "UPDATE productos SET stock = stock - 1 WHERE id = ? AND stock > 0 RETURNING precio",
                (producto_id,),
            ).fetchone()
            if not queda:
                raise Error(409, "Sin stock")
            c = db.execute(
                "INSERT INTO pedidos (usuario_id, producto_id, total, direccion, llave)"
                " VALUES (?, ?, ?, ?, ?)",
                (usuario["id"], producto_id, queda["precio"], direccion, llave),
            )
            return {"pedido": c.lastrowid, "total": queda["precio"], "repetido": False}
