# HORARIO — que tu programa no te haga llegar una hora tarde

Nueva York adelanta el reloj en marzo y Bogotá no. Si guardas «la diferencia es 0» en enero, en marzo ya está mal.

## `mal.py`

```python
from datetime import datetime, timedelta

DIFERENCIA = 0  # la miré en enero

ny = datetime(2027, 3, 15, 10)
bogota = ny + timedelta(
    hours=DIFERENCIA)
print("Bogotá:", bogota.strftime("%H:%M"))
```

## `bien.py`

```python
from datetime import datetime
from zoneinfo import ZoneInfo

ny = datetime(2027, 3, 15, 10,
    tzinfo=ZoneInfo("America/New_York"))
bogota = ny.astimezone(
    ZoneInfo("America/Bogota"))
print("Bogotá:", bogota.strftime("%H:%M"))
```

## `meses.py`

```python
from datetime import datetime
from zoneinfo import ZoneInfo

for mes in (1, 3):
    ny = datetime(2027, mes, 15, 10, tzinfo=ZoneInfo("America/New_York"))
    b = ny.astimezone(ZoneInfo("America/Bogota"))
    print(f"15/{mes}  NY {ny:%H:%M}  Bogotá {b:%H:%M}")
```

## Pruébalo

```bash
python3 mal.py
python3 bien.py
python3 meses.py
```

- `mal.py` dice 10:00. `bien.py` dice 09:00, que es la hora correcta.
- `meses.py` compara el 15 de enero con el 15 de marzo de 2027.

## Úsalo con tu ciudad

Cambia los nombres por los tuyos: `America/Mexico_City`, `America/Argentina/Buenos_Aires`, `Europe/Madrid`. Para ver la lista:

```bash
python3 -c "import zoneinfo; print(*sorted(zoneinfo.available_timezones()), sep='\n')"
```

## Límites

- Necesitas Python 3.9 o posterior. En Windows instala también los datos: `pip install tzdata`
- Si un país cambia sus reglas, actualiza el sistema o el paquete `tzdata`.
- Si no programas, pide siempre la hora con la ciudad («10:00 de Nueva York») y agrégala así en tu calendario.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
