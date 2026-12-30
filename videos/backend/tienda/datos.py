"""La única capa que sabe SQL. Los valores siempre van aparte, con ?."""

import sqlite3
from contextlib import contextmanager
from pathlib import Path


class Datos:
    def __init__(self, archivo):
        self.archivo = Path(archivo)

    def abrir(self):
        db = sqlite3.connect(self.archivo, isolation_level=None, timeout=10)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        return db

    @contextmanager
    def todo_o_nada(self):
        db = self.abrir()
        try:
            db.execute("BEGIN IMMEDIATE")
            yield db
            db.execute("COMMIT")
        except BaseException:
            if db.in_transaction:
                db.execute("ROLLBACK")
            raise
        finally:
            db.close()

    def uno(self, sql, *valores):
        db = self.abrir()
        try:
            return db.execute(sql, valores).fetchone()
        finally:
            db.close()

    def usuario_por_correo(self, correo):
        return self.uno("SELECT * FROM usuarios WHERE correo = ?", correo)

    def pedido_de(self, pedido_id, usuario_id):
        return self.uno(
            "SELECT id, total, direccion FROM pedidos WHERE id = ? AND usuario_id = ?",
            pedido_id,
            usuario_id,
        )

    def usuario_de_sesion(self, huella, ahora):
        return self.uno(
            "SELECT u.id, u.correo, u.rol FROM sesiones s JOIN usuarios u ON u.id = s.usuario_id"
            " WHERE s.huella = ? AND s.vence > ?",
            huella,
            ahora,
        )
