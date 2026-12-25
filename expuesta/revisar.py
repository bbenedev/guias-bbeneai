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
