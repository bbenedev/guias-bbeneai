# Tu código 2FA está bien y no entra

El código se calcula con una clave (la del QR) y la hora, en pasos de 30 segundos. Si tu reloj está corrido, el servidor calcula otro.

## En tu teléfono
1. Ajustes → Fecha y hora → activa la hora automática.
2. Espera a que salga un código nuevo y prueba ese.
3. No borres la cuenta de la app sin tener los códigos de respaldo.

## En un servidor Linux
```bash
timedatectl
sudo timedatectl set-ntp true
```
Tiene que decir `System clock synchronized: yes` y `NTP service: active`.

## Si programas el 2FA
Acepta como mucho un paso de diferencia, como recomienda el RFC 6238, y no dejes usar dos veces el mismo código.

## La cuenta, en Python
```python
import hmac, struct, time
def codigo(clave, t):
    h = hmac.digest(clave, struct.pack(">Q", int(t) // 30), "sha1")
    i = h[-1] & 15
    return f"{(int.from_bytes(h[i:i+4], 'big') & 0x7fffffff) % 10**6:06d}"
clave = b"12345678901234567890"  # ejemplo público del RFC, nunca la tuya
for atraso in (0, 30, 60, 90):
    print(atraso, codigo(clave, 1797901200 - atraso))
```

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
