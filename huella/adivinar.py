"""Un hash no se descifra, pero una contraseña común se adivina: se prueba una lista y se comparan los hashes."""
import hashlib
COMUNES = ["123456", "password", "qwerty", "hola123", "futbol", "gato123", "admin"]
filtrado = hashlib.sha256(b"gato123").hexdigest()
print("hash filtrado:", filtrado[:16] + "…")
for n, p in enumerate(COMUNES, 1):
    igual = hashlib.sha256(p.encode()).hexdigest() == filtrado
    print(f"{n}. {p:<9}", "<- ES ESTA" if igual else "no")
    if igual: break
