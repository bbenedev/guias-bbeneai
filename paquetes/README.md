# PAQUETES — TCP y UDP en una red que falla

Necesitas Linux con Python 3 y `tc` (paquete iproute2). La prueba corre en una red aislada dentro de tu computadora: no cambia tu conexión.

## `prueba.py`
```python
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
```

## `red_mala.sh`
```bash
#!/bin/bash
# Red aislada de prueba (no toca la red de la PC): pierde 20 de cada 100 paquetes al azar.
exec unshare -rn bash -c 'ip link set lo up; tc qdisc add dev lo root netem loss 20% seed 7; python3 prueba.py'
```

## Córrelo
```bash
python3 prueba.py      # red normal
bash red_mala.sh       # pierde el 20 % de los paquetes
```
En mi computadora, con pérdida: UDP entregó 81 de 100 y TCP 100 de 100, en orden. Cambia `seed 7` por otro número y la cuenta de UDP cambia.

Si `unshare` responde «Operation not permitted», tu sistema no permite crear redes aisladas sin permisos de administrador.

## Los comandos del video
Con los dos archivos en la misma carpeta:
```bash
tail -n 1 red_mala.sh
bash red_mala.sh | grep -A1 UDP
bash red_mala.sh | grep -A2 TCP
grep -o 's.sendto(' prueba.py
grep -o 'socket.create_connection(' prueba.py
```

## ¿Cuál se usa?
| | TCP | UDP |
|---|---|---|
| ¿Reenvía lo perdido? | Sí | No |
| ¿Respeta el orden? | Sí | No lo garantiza |
| Suele usarse en | archivos, correo, bases de datos | videollamadas, juegos |

HTTP/3 va sobre UDP, pero usa QUIC, que agrega la entrega confiable.

Fuentes: RFC 9293 (TCP), RFC 768 (UDP), RFC 9000 (QUIC) y RFC 9114 (HTTP/3).

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
