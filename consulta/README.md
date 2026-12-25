# CONSULTA — La misma pantalla con REST y con GraphQL

La pantalla necesita el nombre de una usuaria y los títulos de sus tres publicaciones.

## REST: dos pedidos
```http
GET /usuarios/1
GET /usuarios/1/posts
```
Cada recurso llega completo: también email, dirección, biografía y el texto de cada publicación.

## GraphQL: un pedido
```graphql
{
  usuario(id: 1) {
    nombre
    posts { titulo }
  }
}
```
Con curl, cambiando la dirección por la de tu API:
```bash
curl -s http://127.0.0.1:8002/graphql \
  -H 'Content-Type: application/json' \
  -d '{"query": "{ usuario(id: 1) { nombre posts { titulo } } }"}'
```
Respuesta:
```json
{
  "data": {
    "usuario": {
      "nombre": "Ana García",
      "posts": [
        {
          "titulo": "Streams en Python sin bloqueos"
        },
        {
          "titulo": "JSON compacto contra JSON legible"
        },
        {
          "titulo": "Dos pedidos o un solo pedido"
        }
      ]
    }
  }
}
```

Para contar los bytes de cada respuesta de tu API, agrega `| wc -c` al final del `curl`. En el video la cuenta la hace un script propio con los mismos tres pedidos.

## Lo medido en esta demo
| | Pedidos | Bytes de respuesta |
|---|---|---|
| REST | 2 | 1587 |
| GraphQL | 1 | 188 |

Ojo: se compara el recurso REST completo. REST también puede recortar campos si la API lo ofrece, por ejemplo `/usuarios/1?fields=nombre`.

## ¿Cuál elijo?
- **REST**: recursos simples y estables.
- **GraphQL**: muchas pantallas que piden mezclas distintas de datos.

## Repite la prueba
Necesitas Python 3 y, para algunos comandos, `jq`. Guarda los cuatro archivos de abajo en la misma carpeta. Los datos son inventados.

La comparación completa, con un solo comando:
```bash
python3 comparar.py | grep -E 'GET|POST|Total'
```

Para ver cada respuesta, deja un servidor en cada terminal:
```bash
python3 server_rest.py
python3 server_graphql.py
```
Y en otra terminal, los comandos del video:
```bash
curl -s http://127.0.0.1:8001/ | jq .rutas
curl -s http://127.0.0.1:8001/usuarios/1
curl -s http://127.0.0.1:8001/usuarios/1/posts
curl -s http://127.0.0.1:8001/usuarios/1 | jq -r 'keys[]'
curl -s http://127.0.0.1:8001/usuarios/1/posts | jq -r '.[0] | keys[]'
curl -s http://127.0.0.1:8002/graphql -H 'Content-Type: application/json' -d '{"query":"{ usuario(id: 1) { nombre posts { titulo } } }"}'
curl -s http://127.0.0.1:8002/graphql -d '{"query":"{ usuario(id: 1) { nombre posts { titulo } } }"}' | jq .data
curl -s http://127.0.0.1:8001/usuarios/1 | wc -c
curl -s http://127.0.0.1:8001/usuarios/1/posts | wc -c
curl -s http://127.0.0.1:8002/graphql -d '{"query":"{ usuario(id: 1) { nombre posts { titulo } } }"}' | wc -c
```
El servidor GraphQL es un recorte para aprender: entiende solo esta forma de consulta.

## Los archivos
### `datos.py`
```python
# Datos de ejemplo para la demo. Son inventados a propósito: solo sirven
# para medir cuántos bytes viajan en cada respuesta. No son datos reales.

USUARIOS = {
    1: {
        "id": 1,
        "nombre": "Ana García",
        "email": "ana@ejemplo.local",
        "telefono": "+34 600 000 001",
        "direccion": "Calle Ejemplo 12, 3.º B",
        "ciudad": "Madrid",
        "pais": "España",
        "fecha_registro": "2024-01-15",
        "bio": (
            "Desarrolladora y docente. Escribe sobre Python, redes y herramientas "
            "para automatizar tareas repetitivas. Le gusta medir antes de opinar: "
            "cuenta bytes, peticiones y tiempos en cada experimento que publica."
        ),
        "avatar_url": "avatar/ana.png",
        "nivel": "avanzado",
        "puntos": 1840,
        "activo": True,
    }
}

POSTS = [
    {
        "id": 101,
        "titulo": "Streams en Python sin bloqueos",
        "cuerpo": (
            "Un socket que se lee de a poco evita bloquear el programa entero. "
            "La idea es pedir datos por partes, procesar cada parte apenas llega "
            "y no esperar a tener el mensaje completo para empezar a trabajar."
        ),
        "fecha": "2026-11-02",
        "autor_id": 1,
        "etiquetas": ["python", "redes"],
        "likes": 42,
        "comentarios": 7,
        "publicado": True,
    },
    {
        "id": 102,
        "titulo": "JSON compacto contra JSON legible",
        "cuerpo": (
            "Los espacios y saltos de línea no cambian el significado del JSON, "
            "pero sí suman bytes en cada respuesta. Para una máquina da igual; "
            "para una conexión lenta, cada byte cuenta dos veces."
        ),
        "fecha": "2026-11-20",
        "autor_id": 1,
        "etiquetas": ["json", "http"],
        "likes": 31,
        "comentarios": 5,
        "publicado": True,
    },
    {
        "id": 103,
        "titulo": "Dos pedidos o un solo pedido",
        "cuerpo": (
            "Cuando la pantalla necesita datos de dos recursos distintos, el "
            "cliente hace dos pedidos y espera dos respuestas. Si pudiera pedir "
            "todo en una sola consulta, haría un solo viaje de ida y vuelta."
        ),
        "fecha": "2026-12-01",
        "autor_id": 1,
        "etiquetas": ["apis", "graphql"],
        "likes": 27,
        "comentarios": 9,
        "publicado": True,
    },
]


def posts_de(usuario_id):
    return [p for p in POSTS if p["autor_id"] == usuario_id]
```

### `server_rest.py`
```python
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
```

### `server_graphql.py`
```python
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
```

### `comparar.py`
```python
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
```

Fuente: graphql.org/learn.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
