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
