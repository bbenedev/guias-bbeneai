# EXPUESTA — revisa si tu contraseña se filtró, sin enviarla

Have I Been Pwned guarda contraseñas filtradas convertidas en huellas SHA-1. Tu computadora envía solo los primeros 5 caracteres de la huella, recibe todas las que empiezan igual y compara en tu equipo. La contraseña nunca sale.

## Sin instalar nada

Entra a `https://haveibeenpwned.com/Passwords`. Tu navegador usa el mismo método.

## Desde la terminal

Guarda esto como `revisar.py`. No muestra lo que escribes ni lo deja en el historial:

```python
"""Cuenta cuántas veces aparece una contraseña en filtraciones conocidas."""
import getpass, hashlib, urllib.request

clave = getpass.getpass("Contraseña (no se muestra): ")
huella = hashlib.sha1(clave.encode()).hexdigest().upper()
inicio, resto = huella[:5], huella[5:]
print("Se envía solo:", inicio)
pedido = urllib.request.Request(
    "https://api.pwnedpasswords.com/range/" + inicio,
    headers={"User-Agent": "revisar-clave", "Add-Padding": "true"},
)
texto = urllib.request.urlopen(pedido, timeout=20).read().decode()
veces = next((int(l.split(":")[1]) for l in texto.splitlines() if l.startswith(resto + ":")), 0)
print(f"Apareció {veces} veces" if veces else "No aparece en las filtraciones conocidas")
```

```bash
python3 revisar.py
```

Pruébalo primero con `messi10`: aparece cientos de miles de veces.

## Si aparece

1. Cámbiala en ese sitio por una larga y distinta.
2. Cámbiala también en todos los sitios donde la repetiste.
3. Usa un gestor de contraseñas para no repetir ninguna.
4. Activa la verificación en dos pasos, empezando por tu correo.

## Límite

Que no aparezca no la hace fuerte: solo significa que no está en las filtraciones conocidas.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
