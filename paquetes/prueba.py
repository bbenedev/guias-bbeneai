"""Manda 100 mensajes numerados por UDP y por TCP sobre la misma red y cuenta cuáles llegan."""
import socket, threading, time
N, H = 100, "127.0.0.1"
def udp():
    r = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); r.bind((H, 0)); r.settimeout(1.5); got = []
    def lee():
        try:
            while True: got.append(int(r.recv(64)))
        except TimeoutError: pass
    h = threading.Thread(target=lee); h.start(); s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    for i in range(1, N + 1): s.sendto(str(i).encode(), r.getsockname()); time.sleep(.005)
    h.join(); return got
def tcp():
    l = socket.create_server((H, 0)); got = []
    def lee():
        c, _ = l.accept()
        with c, c.makefile() as f: got.extend(int(x) for x in f)
    h = threading.Thread(target=lee); h.start(); s = socket.create_connection(l.getsockname()); s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    for i in range(1, N + 1): s.sendall(f"{i}\n".encode()); time.sleep(.005)
    s.close(); h.join(); return got
for nombre, f in (("UDP", udp), ("TCP", tcp)):
    g = f(); faltan = [i for i in range(1, N + 1) if i not in g]
    print(f"{nombre}: llegaron {len(g)} de {N}")
    print("  faltan:", ", ".join(map(str, faltan[:6])) + "…" if faltan else "ninguno", flush=True)
    if nombre == "TCP": print("  en orden:", "sí" if g == sorted(g) else "no")
