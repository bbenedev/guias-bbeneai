# Servidor GraphQL mínimo, solo biblioteca estándar de Python (http.server).
# Es un recorte didáctico, NO una implementación completa de GraphQL:
# entiende una sola forma de consulta,
#
#   POST /graphql
#   {"query": "{ usuario(id: 1) { nombre posts { titulo } } }"}
#
# y devuelve únicamente los campos pedidos, en una sola petición.
# Sirve para medir bytes; para producción haría falta una librería real.
#
# Uso:  python3 server_graphql.py [puerto]     (por defecto 8002)

import json
import re
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from datos import USUARIOS, posts_de


def cuerpo_json(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def bloque_hasta_cierre(texto, apertura):
    """Dado el índice de un '{', devuelve (contenido, índice_tras_cierre)."""
    profundidad = 0
    for i in range(apertura, len(texto)):
        if texto[i] == "{":
            profundidad += 1
        elif texto[i] == "}":
            profundidad -= 1
            if profundidad == 0:
                return texto[apertura + 1:i], i + 1
    return None, None


def resolver_usuario(consulta):
    """Resuelve { usuario(id: N) { campos... posts { campos... } } }.

    Devuelve (datos, errores). errores es lista de mensajes o None.
    """
    m = re.search(r"usuario\s*\(\s*id\s*:\s*(\d+)\s*\)\s*\{", consulta)
    if not m:
        return None, ["consulta no soportada: se espera usuario(id: N) { ... }"]

    uid = int(m.group(1))
    if uid not in USUARIOS:
        return {"usuario": None}, None

    bloque, _ = bloque_hasta_cierre(consulta, m.end() - 1)
    if bloque is None:
        return None, ["llaves desbalanceadas en la consulta"]

    # Separar la selección anidada "posts { ... }" del resto de campos.
    campos_posts = None
    resto = bloque
    mp = re.search(r"posts\s*\{", bloque)
    if mp:
        adentro, fin = bloque_hasta_cierre(bloque, mp.end() - 1)
        if adentro is None:
            return None, ["llaves desbalanceadas en posts { ... }"]
        campos_posts = re.findall(r"[A-Za-z_][A-Za-z0-9_]*", adentro)
        resto = bloque[:mp.start()] + bloque[fin:]

    campos_usuario = re.findall(r"[A-Za-z_][A-Za-z0-9_]*", resto)
    usuario = USUARIOS[uid]

    for campo in campos_usuario:
        if campo not in usuario:
            return None, [f"campo de usuario desconocido: {campo}"]

    resultado = {campo: usuario[campo] for campo in campos_usuario}

    if campos_posts is not None:
        posts = posts_de(uid)
        for campo in campos_posts:
            if posts and campo not in posts[0]:
                return None, [f"campo de posts desconocido: {campo}"]
        resultado["posts"] = [
            {campo: post[campo] for campo in campos_posts} for post in posts
        ]

    return {"usuario": resultado}, None


class ManejadorGraphQL(BaseHTTPRequestHandler):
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
        if self.path.split("?")[0] == "/health":
            return self.enviar_json(200, {"ok": True})
        return self.enviar_json(404, {"error": "ruta no encontrada"})

    def do_POST(self):
        if self.path.split("?")[0] != "/graphql":
            return self.enviar_json(404, {"error": "ruta no encontrada"})

        try:
            largo = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            return self.enviar_json(
                400, {"errors": [{"message": "Content-Length inválido"}]})
        try:
            peticion = json.loads(self.rfile.read(largo) or b"{}")
        except (ValueError, UnicodeDecodeError):
            return self.enviar_json(400, {"errors": [{"message": "JSON inválido"}]})

        consulta = peticion.get("query") or ""
        datos, errores = resolver_usuario(consulta)
        if errores:
            return self.enviar_json(
                400, {"errors": [{"message": e} for e in errores]})

        return self.enviar_json(200, {"data": datos})


def main():
    puerto = int(sys.argv[1]) if len(sys.argv) > 1 else 8002
    servidor = ThreadingHTTPServer(("127.0.0.1", puerto), ManejadorGraphQL)
    print(f"GraphQL escuchando en http://127.0.0.1:{puerto}/graphql  (Ctrl+C para parar)")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
