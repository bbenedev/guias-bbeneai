# RETENIDO — el SMS del paquete que no puedes tocar

Dice que tu paquete está retenido y que pagues un monto chico. Lo que buscan suele ser tu tarjeta.

## Lo más seguro

1. No toques el enlace.
2. Entra a la app o al sitio oficial del correo, escribiendo tú la dirección.
3. Busca ahí tu número de seguimiento. Si el aviso es real, aparece.

## Si quieres revisar el dominio

Mira la parte entre `https://` y la primera `/`, y quédate solo con el nombre y la terminación: de `www.correo.ejemplo.com` usa `ejemplo.com`. En `.com.ar` o `.com.mx` cuenta una parte más. Luego guarda esto como `edad_dominio.py`:

```python
"""Muestra cuándo se registró un dominio (registro público RDAP)."""
import json, sys, urllib.error, urllib.request
from datetime import datetime, timezone

if len(sys.argv) != 2:
    sys.exit("Uso: python3 edad_dominio.py ejemplo.com")
dominio = sys.argv[1].strip().lower().split("://")[-1].split("/")[0].removeprefix("www.")
pedido = urllib.request.Request(f"https://rdap.org/domain/{dominio}", headers={"User-Agent": "edad-dominio"})
try:
    datos = json.load(urllib.request.urlopen(pedido, timeout=20))
except urllib.error.HTTPError as e:
    sys.exit(f"Sin datos para {dominio} (código {e.code}). Prueba solo con el nombre y la terminación: ejemplo.com. Algunas terminaciones no publican este registro. Si el código es 429, espera unos minutos.")
except (urllib.error.URLError, TimeoutError):
    sys.exit("El registro no respondió. Prueba más tarde o usa https://lookup.icann.org")
fechas = [e["eventDate"] for e in datos.get("events", []) if e.get("eventAction") == "registration"]
if not fechas:
    sys.exit("El registro no publica la fecha de creación.")
alta = datetime.fromisoformat(fechas[0].replace("Z", "+00:00"))
if alta.tzinfo is None:
    alta = alta.replace(tzinfo=timezone.utc)
print(f"{dominio}: registrado el {alta:%d/%m/%Y}, hace {(datetime.now(timezone.utc) - alta).days} días")
```

```bash
python3 edad_dominio.py python.org
```

Si se registró hace pocos días, no es la empresa de siempre. El del video tenía 3 días.

Sin instalar nada, puedes buscar el dominio en `https://lookup.icann.org`.

## Límite

Un dominio viejo tampoco lo confirma: también usan sitios robados y enlaces acortados. La respuesta está en la app oficial.

## Si ya pusiste tu tarjeta

1. Llama al banco, bloquéala y desconoce los cargos.
2. Si escribiste una clave, cámbiala en todos los sitios donde la uses.
3. Marca el SMS como spam y bloquea el número.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
