# Servidor REST mínimo, solo biblioteca estándar de Python (http.server).
# Cada recurso tiene su propia URL y se devuelve completo, con todos sus campos.
#
#   GET /usuarios/1          -> usuario completo (todos los campos)
#   GET /usuarios/1/posts    -> publicaciones completas (con el cuerpo largo)
#
# Uso:  python3 server_rest.py [puerto]     (por defecto 8001)

import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from datos import USUARIOS, posts_de


def cuerpo_json(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


class ManejadorREST(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass  # sin ruido en la terminal durante la grabación

    def enviar_json(self, codigo, obj):
        cuerpo = cuerpo_json(obj)
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        ruta = self.path.split("?")[0]

        if ruta == "/":
            return self.enviar_json(200, {
                "servicio": "REST demo",
                "rutas": ["GET /usuarios/1", "GET /usuarios/1/posts"],
            })

        partes = [p for p in ruta.split("/") if p]

        # GET /usuarios/1
        if len(partes) == 2 and partes[0] == "usuarios" and partes[1].isdigit():
            usuario = USUARIOS.get(int(partes[1]))
            if usuario is None:
                return self.enviar_json(404, {"error": "usuario no encontrado"})
            return self.enviar_json(200, usuario)

        # GET /usuarios/1/posts
        if (len(partes) == 3 and partes[0] == "usuarios"
                and partes[1].isdigit() and partes[2] == "posts"):
            uid = int(partes[1])
            if uid not in USUARIOS:
                return self.enviar_json(404, {"error": "usuario no encontrado"})
            return self.enviar_json(200, posts_de(uid))

        return self.enviar_json(404, {"error": "ruta no encontrada"})


def main():
    puerto = int(sys.argv[1]) if len(sys.argv) > 1 else 8001
    servidor = ThreadingHTTPServer(("127.0.0.1", puerto), ManejadorREST)
    print(f"REST escuchando en http://127.0.0.1:{puerto}  (Ctrl+C para parar)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
