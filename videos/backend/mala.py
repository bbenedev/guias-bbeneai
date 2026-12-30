"""Tienda MAL hecha a propósito. Solo para el laboratorio: nunca la publiques."""

import json
import sqlite3
import time
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).parent / "datos" / "mala.db"


def abrir():
    db = sqlite3.connect(BASE, isolation_level=None)
    db.row_factory = sqlite3.Row
    return db


class Tienda(BaseHTTPRequestHandler):
    def do_POST(self):
        self.atender()

    def do_GET(self):
        self.atender()

    def atender(self):
        try:
            largo = int(self.headers.get("Content-Length", 0))
            datos = json.loads(self.rfile.read(largo) or "{}")
            self.responder(200, self.ruta(datos))
        except Exception:
            self.responder(500, {"error": traceback.format_exc()})

    def ruta(self, d):
        db = abrir()
        partes = self.path.strip("/").split("/")
        if self.path == "/registro":
            d.setdefault("rol", "cliente")
            db.execute(
                "INSERT INTO usuarios (correo, clave, rol) VALUES (:correo, :clave, :rol)", d
            )
            return {"ok": True}
        if self.path == "/login":
            sql = f"SELECT * FROM usuarios WHERE correo = '{d['correo']}' AND clave = '{d['clave']}'"
            u = db.execute(sql).fetchone()
            return dict(u) if u else {"error": "Clave incorrecta"}
        if partes[0] == "pedidos" and len(partes) == 2:
            p = db.execute("SELECT * FROM pedidos WHERE id = ?", (partes[1],)).fetchone()
            return dict(p) if p else {"error": "No existe"}
        if self.path == "/comprar":
            p = db.execute("SELECT * FROM productos WHERE id = ?", (d["producto"],)).fetchone()
            if p["stock"] < 1:
                return {"error": "Sin stock"}
            time.sleep(0.02)  # aquí un backend real habla con el sistema de pagos
            db.execute("UPDATE productos SET stock = ? WHERE id = ?", (p["stock"] - 1, p["id"]))
            c = db.execute(
                "INSERT INTO pedidos (usuario_id, producto_id, total, direccion, llave)"
                " VALUES (?, ?, ?, ?, hex(randomblob(8)))",
                (d["usuario"], p["id"], d["total"], d["direccion"]),
            )
            return {"pedido": c.lastrowid, "total": d["total"]}
        return {"error": "Ruta desconocida"}

    def responder(self, codigo, cuerpo):
        b = json.dumps(cuerpo, ensure_ascii=False).encode()
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def log_message(self, *a):
        pass


def servidor(puerto=8001):
    return ThreadingHTTPServer(("127.0.0.1", puerto), Tienda)
