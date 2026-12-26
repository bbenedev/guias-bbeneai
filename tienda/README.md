# TIENDA — revisa la edad de una tienda antes de pagar

Muchas tiendas falsas de temporada usan un dominio registrado hace pocos días. Esa fecha es pública.

## En 30 segundos, sin instalar nada

1. Copia el dominio del anuncio sin `www.`, por ejemplo `example.com`.
2. Abre `https://lookup.icann.org` y búscalo.
3. Mira la fecha de creación. Si tiene días o pocas semanas y dice ser una marca conocida, no compres.

## Desde la terminal

Guarda esto como `edad_dominio.py`:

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

## Otras señales

- Descuentos enormes en marcas caras y una cuenta regresiva que nunca termina.
- Solo acepta transferencia a una persona, criptomonedas o tarjetas de regalo.
- No tiene dirección, teléfono ni datos de la empresa que puedas verificar.
- El dominio imita a una marca con guiones, números o una terminación distinta.

## Para comprar con menos riesgo

- Escribe tú la dirección oficial de la tienda. No entres desde el anuncio.
- Paga con tarjeta de crédito: suele permitir desconocer el cargo.

## Límite

Un dominio viejo no garantiza que la tienda sea real, y una tienda nueva puede ser honesta. La fecha es una señal más, no una prueba.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
