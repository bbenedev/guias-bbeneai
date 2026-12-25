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
