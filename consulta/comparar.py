# Compara REST contra GraphQL pidiendo exactamente lo mismo:
#   el nombre del usuario 1 y los títulos de sus 3 publicaciones.
#
# REST:     2 peticiones GET (usuario completo + posts completos)
# GraphQL:  1 petición POST (solo los campos pedidos)
#
# Mide solo los bytes del cuerpo de cada respuesta (sin encabezados, sin
# comprimir y sin contar el cuerpo del pedido).
# Levanta ambos servidores en puertos efímeros, mide, guarda resultados.txt
# y apaga todo. No instala nada: solo biblioteca estándar.
#
# Uso:  python3 comparar.py

import json
import threading
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

from server_graphql import ManejadorGraphQL
from server_rest import ManejadorREST

CONSULTA_GQL = "{ usuario(id: 1) { nombre posts { titulo } } }"


def levantar(manejador):
    servidor = ThreadingHTTPServer(("127.0.0.1", 0), manejador)
    puerto = servidor.server_address[1]
    hilo = threading.Thread(target=servidor.serve_forever, daemon=True)
    hilo.start()
    return servidor, puerto


def pedir_get(puerto, ruta):
    with urllib.request.urlopen(f"http://127.0.0.1:{puerto}{ruta}") as resp:
        return resp.read(), resp.status


def pedir_graphql(puerto, consulta):
    cuerpo = json.dumps({"query": consulta}).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{puerto}/graphql",
        data=cuerpo,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return resp.read(), resp.status


def principal():
    srv_rest, puerto_rest = levantar(ManejadorREST)
    srv_gql, puerto_gql = levantar(ManejadorGraphQL)
    try:
        # --- REST: lo mismo, pero en dos pedidos y con los recursos completos
        cuerpo_usuario, st1 = pedir_get(puerto_rest, "/usuarios/1")
        cuerpo_posts, st2 = pedir_get(puerto_rest, "/usuarios/1/posts")
        usuario_rest = json.loads(cuerpo_usuario)
        posts_rest = json.loads(cuerpo_posts)

        # --- GraphQL: lo mismo, en un solo pedido y solo con lo pedido
        cuerpo_gql, st3 = pedir_graphql(puerto_gql, CONSULTA_GQL)
        datos_gql = json.loads(cuerpo_gql)["data"]["usuario"]

        # Verificación: ambos caminos entregan el mismo dato lógico.
        assert datos_gql["nombre"] == usuario_rest["nombre"], "nombre distinto"
        titulos_rest = [p["titulo"] for p in posts_rest]
        titulos_gql = [p["titulo"] for p in datos_gql["posts"]]
        assert titulos_gql == titulos_rest, "títulos distintos"

        b_rest = len(cuerpo_usuario) + len(cuerpo_posts)
        b_gql = len(cuerpo_gql)
        veces = b_rest / b_gql
        menos = (1 - b_gql / b_rest) * 100

        lineas = [
            "REST vs GraphQL - mismo pedido, bytes medidos en esta máquina",
            "=" * 64,
            "Pedido lógico: nombre del usuario 1 + títulos de sus 3 posts.",
            "Medición: solo bytes del cuerpo de la respuesta (sin encabezados",
            "HTTP, sin compresión y sin contar el cuerpo del pedido).",
            "JSON compacto en ambos servidores. Alcance de esta demo, con",
            "estos datos de ejemplo; no es una regla universal.",
            "Datos: demo/datos.py (ejemplo didáctico, no datos reales).",
            "",
            "REST (servidor server_rest.py)",
            f"  GET /usuarios/1       -> HTTP {st1}  {len(cuerpo_usuario)} bytes",
            f"  GET /usuarios/1/posts -> HTTP {st2}  {len(cuerpo_posts)} bytes",
            f"  Total REST: 2 peticiones, {b_rest} bytes",
            "",
            "GraphQL (servidor server_graphql.py)",
            f"  POST /graphql         -> HTTP {st3}  {b_gql} bytes",
            f"  Consulta: {CONSULTA_GQL}",
            f"  Total GraphQL: 1 petición, {b_gql} bytes",
            "",
            "Resultado (solo cuerpo de la respuesta)",
            f"  REST envió {b_rest} bytes; GraphQL envió {b_gql} bytes.",
            f"  REST envió {veces:.1f}".replace(".", ",") + " veces los bytes que envió GraphQL",
            f"  (GraphQL: {menos:.0f} % menos, en esta misma medición).",
            "  El dato lógico comprobado es el mismo: nombre y 3 títulos.",
            "",
            "Respuesta GraphQL recibida:",
            json.dumps({"data": {"usuario": datos_gql}},
                       ensure_ascii=False, indent=2),
            "",
            "Campos que REST envió y la pantalla no usa (se ven en /usuarios/1",
            "y en cada post completo): email, telefono, direccion, bio,",
            "cuerpo, etiquetas, likes, comentarios, etc. Ver demo/datos.py.",
        ]
        texto = "\n".join(lineas) + "\n"
        print(texto)

        destino = Path(__file__).with_name("resultados.txt")
        destino.write_text(texto, encoding="utf-8")
        print(f"(guardado en {destino.name})")
    finally:
        srv_rest.shutdown()
        srv_gql.shutdown()


if __name__ == "__main__":
    principal()
