from datetime import datetime, timedelta

DIFERENCIA = 0  # la miré en enero

ny = datetime(2027, 3, 15, 10)
bogota = ny + timedelta(
    hours=DIFERENCIA)
print("Bogotá:", bogota.strftime("%H:%M"))
