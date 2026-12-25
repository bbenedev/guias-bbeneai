"""La misma contraseña con sal aleatoria y una función lenta (scrypt): dos resultados distintos, y los dos se verifican."""
import hashlib, hmac, os
def guardar(clave):
    sal = os.urandom(16)
    return sal, hashlib.scrypt(clave.encode(), salt=sal, n=2**17, r=8, p=1, maxmem=2**28)
def verificar(clave, sal, guardado):
    return hmac.compare_digest(guardado, hashlib.scrypt(clave.encode(), salt=sal, n=2**17, r=8, p=1, maxmem=2**28))
ana, leo = guardar("gato123"), guardar("gato123")
print("Ana:", ana[1].hex()[:20] + "…")
print("Leo:", leo[1].hex()[:20] + "…")
print("¿iguales?", "sí" if ana[1] == leo[1] else "no")
print("¿entra Ana?", "sí" if verificar("gato123", *ana) else "no")
assert ana[1] != leo[1] and verificar("gato123", *leo) and not verificar("otra", *ana)
