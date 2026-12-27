"""Muestra lo que viaja por la red, sin HTTPS. Recibe un solo pedido en tu propia computadora."""
import socket
with socket.create_server(("127.0.0.1", 8143)) as s:
    c, _ = s.accept()
    with c:
        d = b""
        while b"\r\n\r\n" not in d: d += c.recv(4096)
        cab, cuerpo = d.split(b"\r\n\r\n", 1)
        largo = next(int(l.split(b":")[1]) for l in cab.split(b"\r\n") if l.lower().startswith(b"content-length"))
        while len(cuerpo) < largo: cuerpo += c.recv(4096)
        c.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 0\r\nConnection: close\r\n\r\n")
open("viaje.txt", "w").write(f"{cab.decode().splitlines()[0]}\n{cuerpo.decode()}\n")
