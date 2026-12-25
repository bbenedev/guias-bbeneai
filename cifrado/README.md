# CIFRADO — Telnet contra SSH: mira tu clave viajar por la red

Cualquier equipo en el medio del camino (un WiFi abierto, un proxy) ve cada byte que pasa. Con Telnet, esos bytes son tu usuario y tu clave en texto plano. Con SSH, después de la presentación inicial, todo va cifrado.

La demo corre entera en tu computadora (127.0.0.1). No toca ningún servidor real y la clave es inventada.

## Los tres archivos

El servidor de juguete, `telnet_demo.py`:

```python
"""Servidor de login de juguete estilo Telnet (texto plano): pide usuario y clave por socket."""
import socket

srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind(("127.0.0.1", 19024)); srv.listen(1)
print("TELNET_DEMO_PRENDIDO :19024", flush=True)
conn, _ = srv.accept()
f = conn.makefile("rwb", buffering=0)
f.write(b"ServidorDemo login: "); f.flush()
user = f.readline().strip()
f.write(b"Password: "); f.flush()
clave = f.readline().strip()
f.write(b"\r\nBienvenido\r\n"); f.flush()
print(f"LOGIN_RECIBIDO user={user!r} clave={clave!r}", flush=True)
conn.close()
```

El relay que imprime lo que pasa, `relay_demo.py`:

```python
"""Relay TCP de demostracion: reenvia entre cliente y servidor e IMPRIME cada byte que pasa."""
import socket, sys, threading

escucha = int(sys.argv[1]); destino = int(sys.argv[2])

def bombear(src, dst, etiqueta):
    try:
        while True:
            datos = src.recv(4096)
            if not datos:
                break
            print(f"{etiqueta} ({len(datos)} bytes): {datos[:220]!r}", flush=True)
            dst.sendall(datos)
    except OSError:
        pass
    finally:
        try: dst.shutdown(socket.SHUT_WR)
        except OSError: pass

srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
srv.bind(("127.0.0.1", escucha)); srv.listen(1)
print(f"RELAY_PRENDIDO {escucha} -> {destino}", flush=True)
cli, _ = srv.accept()
up = socket.create_connection(("127.0.0.1", destino))
t1 = threading.Thread(target=bombear, args=(cli, up, ">>>"), daemon=True)
t2 = threading.Thread(target=bombear, args=(up, cli, "<<<"), daemon=True)
t1.start(); t2.start()
t1.join(); t2.join()
print("RELAY_CERRADO", flush=True)
```

El cliente, `cliente_telnet.py`:

```python
"""Cliente minimo que habla Telnet (lineas por socket) contra el relay de demostracion."""
import socket, time

s = socket.create_connection(("127.0.0.1", 19023))
f = s.makefile("rwb", buffering=0)
time.sleep(0.5)
f.write(b"mateo\r\n")
time.sleep(0.5)
f.write(b"ClaveFalsa123\r\n")
time.sleep(0.5)
print(f.readline())
s.close()
print("CLIENTE_TERMINO")
```

## Pruébalo

Abre tres terminales en la misma carpeta y ejecuta una línea en cada una, en este orden:

```bash
python3 telnet_demo.py
python3 relay_demo.py 19023 19024
python3 cliente_telnet.py
```

En la terminal del relay vas a leer `ClaveFalsa123` completa.

## Ahora con SSH

Si tienes un servidor SSH en tu propia computadora (puerto 22), pasa por el mismo relay:

```bash
python3 relay_demo.py 19023 22
ssh -p 19023 tu-usuario@127.0.0.1
```

Solo se lee la presentación (`SSH-2.0...`) y los nombres de los algoritmos. Tu clave no aparece.

## Conclusión

- No escribas una clave real en un servicio Telnet (puerto 23).
- SSH cifra la sesión completa. Por eso es el estándar para administrar servidores.
- La primera vez que te conectas, SSH te muestra la huella del servidor. Compárala con la que te dio quien lo administra.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
