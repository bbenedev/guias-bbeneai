# HUELLA — Hash y cifrado, probados en tu computadora

## La diferencia
| | Hash | Cifrado |
|---|---|---|
| ¿Vuelve al original? | No | Sí, con la clave |
| Sirve para | comprobar un dato sin guardarlo | recuperar un dato |
| Ejemplo | contraseñas | mensajes, archivos |

## 1. Un carácter cambia todo
```bash
printf gato123 | sha256sum
printf gato124 | sha256sum
```

## 2. Lo cifrado vuelve
```bash
echo 'Nos vemos a las 8' | openssl enc -aes-256-cbc -pbkdf2 -a -pass pass:clave-demo > secreto.txt
cat secreto.txt
openssl enc -aes-256-cbc -pbkdf2 -a -pass pass:clave-demo -d < secreto.txt
```
Escribir la clave en el comando es solo para la prueba: queda en el historial de la terminal.

## 3. Una contraseña común se adivina · `adivinar.py`
```python
"""Un hash no se descifra, pero una contraseña común se adivina: se prueba una lista y se comparan los hashes."""
import hashlib
COMUNES = ["123456", "password", "qwerty", "hola123", "futbol", "gato123", "admin"]
filtrado = hashlib.sha256(b"gato123").hexdigest()
print("hash filtrado:", filtrado[:16] + "…")
for n, p in enumerate(COMUNES, 1):
    igual = hashlib.sha256(p.encode()).hexdigest() == filtrado
    print(f"{n}. {p:<9}", "<- ES ESTA" if igual else "no")
    if igual: break
```

## 4. Con sal y una función lenta · `con_sal.py`
```python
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
```
La misma contraseña da dos resultados, y los dos se pueden comprobar.

## 5. Mide cuánto frena · `medir.py`
```python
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
```
Tu resultado depende de tu computadora. Lo que importa es la diferencia entre los dos.

## Los comandos del video
Con los tres archivos en la misma carpeta:
```bash
printf a | sha256sum | cut -c1-64
cat adivinar.py | sha256sum | cut -c1-64
python3 adivinar.py
python3 con_sal.py
sed -n 3,8p con_sal.py
python3 medir.py
```

## Para tu proyecto
- No guardes contraseñas en texto, cifradas ni con SHA-256 solo: es demasiado rápido.
- Usa la función de tu framework. OWASP recomienda Argon2id y, si no está disponible, scrypt.
- La sal no es secreta: se guarda junto al resultado.

Fuente: OWASP, Password Storage Cheat Sheet.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
