from datetime import datetime
from zoneinfo import ZoneInfo

ny = datetime(2027, 3, 15, 10,
    tzinfo=ZoneInfo("America/New_York"))
bogota = ny.astimezone(
    ZoneInfo("America/Bogota"))
print("Bogotá:", bogota.strftime("%H:%M"))
