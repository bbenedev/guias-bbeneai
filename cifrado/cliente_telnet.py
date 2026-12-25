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
