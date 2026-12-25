"""¿Cuántas contraseñas por segundo se pueden probar? Un solo núcleo, en esta computadora."""
import hashlib, time
def por_segundo(f, seg=1.0):
    n, t = 0, time.perf_counter()
    while time.perf_counter() - t < seg: f(str(n).encode()); n += 1
    return n / (time.perf_counter() - t)
rapido = por_segundo(lambda c: hashlib.sha256(c).digest())
lento = por_segundo(lambda c: hashlib.scrypt(c, salt=b"sal-de-prueba-16", n=2**17, r=8, p=1, maxmem=2**28))
print("pruebas por segundo")
print(f"SHA-256: {rapido:,.0f}".replace(",", "."))
print(f"scrypt:  {lento:.1f}".replace(".", ","))
