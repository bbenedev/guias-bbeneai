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
