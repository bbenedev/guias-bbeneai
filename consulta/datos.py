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
