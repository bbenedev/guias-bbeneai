# Laboratorio: un backend, dos tiendas

La misma tienda programada dos veces: una mala y una que aguanta los mismos ataques. Todo corre en tu propia
computadora (`127.0.0.1`), con personas, claves y productos inventados. No hay que instalar nada: solo Python 3.10 o más nuevo.

| Programa | Qué hace |
|---|---|
| `python3 servir.py` | prende la mala (8001), la buena (8002) y la pantalla (`http://127.0.0.1:5173`) |
| `python3 atacar.py` | los nueve ataques contra las dos tiendas |
| `python3 archivos.py` | tres ataques más, con archivos y enlaces |
| `python3 -m unittest pruebas` | las pruebas automáticas |
| `python3 medir.py` | índice, consultas de más y clave lenta |
| `python3 crecer.py` | caché, cola y dos copias del servidor |
| `python3 rastro.py` | 200 pedidos, uno falla; después `python3 rastro.py CÓDIGO` busca su historia |

**Dónde mirar:** `mala.py` es la tienda con los agujeros. En `tienda/`, `api.py` recibe, `servicios.py` decide,
`datos.py` consulta y `seguridad.py` cuida claves y sesiones.

**Reglas**
1. Los ataques apuntan solo a los servidores que abren estos mismos programas. No los uses contra sitios de otras personas.
2. Es un laboratorio, no una base para producción: no cobra, no manda correos y usa el servidor simple de Python.
3. Los tiempos y la cantidad de entradas vendidas de más cambian en cada corrida.
