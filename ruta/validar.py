"""¿Qué pasa si el id no es un número? Pydantic lo rechaza con el mismo modelo que usa la API."""
from pydantic import ValidationError
from main import Tarea
try: Tarea(id="uno", titulo="Leer")
except ValidationError as e: print("id='uno'\nrechazado:", e.errors()[0]["type"])
