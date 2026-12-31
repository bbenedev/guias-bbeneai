from datetime import datetime
from zoneinfo import ZoneInfo

for mes in (1, 3):
    ny = datetime(2027, mes, 15, 10, tzinfo=ZoneInfo("America/New_York"))
    b = ny.astimezone(ZoneInfo("America/Bogota"))
    print(f"15/{mes}  NY {ny:%H:%M}  Bogotá {b:%H:%M}")
