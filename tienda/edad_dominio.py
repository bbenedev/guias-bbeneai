"""Muestra cuándo se registró un dominio (registro público RDAP)."""
import json, sys, urllib.error, urllib.request
from datetime import datetime, timezone

if len(sys.argv) != 2:
    sys.exit("Uso: python3 edad_dominio.py ejemplo.com")
dominio = sys.argv[1].strip().lower()
pedido = urllib.request.Request(f"https://rdap.org/domain/{dominio}", headers={"User-Agent": "edad-dominio"})
try:
    datos = json.load(urllib.request.urlopen(pedido, timeout=20))
except urllib.error.HTTPError as e:
    sys.exit(f"Sin datos para {dominio} (código {e.code}). No todas las terminaciones publican este registro.")
fechas = [e["eventDate"] for e in datos.get("events", []) if e.get("eventAction") == "registration"]
if not fechas:
    sys.exit("El registro no publica la fecha de creación.")
alta = datetime.fromisoformat(fechas[0].replace("Z", "+00:00"))
if alta.tzinfo is None:
    alta = alta.replace(tzinfo=timezone.utc)
print(f"{dominio}: registrado el {alta:%d/%m/%Y}, hace {(datetime.now(timezone.utc) - alta).days} días")
