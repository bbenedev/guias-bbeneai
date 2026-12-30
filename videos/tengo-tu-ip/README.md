# Laboratorio: ¿qué se sabe con tu IP?

Todo corre en tu propia computadora. No hace falta instalar nada: solo Python 3.10 o más nuevo.

**Reglas**
1. No se consulta la IP de nadie. Ninguno de estos programas sale a internet.
2. Las direcciones son de ejemplo o de tu propia computadora (`127.x.x.x`).
3. Los clientes, ciudades y mensajes son inventados.

| Orden | Programa | Qué muestra |
|---|---|---|
| 1 | `pagina.py` | lo que recibe una página cuando entras |
| 2 | `leer_registros.py` | lo que quedó anotado, y lo que no llegó |
| 3 | `clasificar.py` | IP privada, compartida o pública |
| 4 | `casa.py` | cómo el router junta tu casa en una sola IP |
| 5 | `mapa.py` | por qué el mapa da una zona |
| 6 | `cgnat.py` | por qué el proveedor necesita IP, hora y puerto |
| 7 | `proveedor_ve.py` | qué se lee en el camino con HTTP y HTTPS |
| 8 | `vpn.py` | qué cambia con un intermediario, y qué no |
| 9 | `amenaza.py` | cómo leer un mensaje que te asusta |

Se corre así: `python3 clasificar.py`. Las pruebas: `python3 -m unittest pruebas`.

En macOS, `vpn.py` necesita antes `sudo ifconfig lo0 alias 127.0.0.10 up` y lo mismo con `127.0.0.20`
(no lo probamos en macOS). Para borrar lo anotado, elimina la carpeta `registros/`.
