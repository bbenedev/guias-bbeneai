from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Tareas API", version="1.0.0")


class Tarea(BaseModel):
    id: int
    titulo: str
    hecha: bool = False


# Mismos datos que demo/express/index.js: la respuesta JSON debe ser idéntica.
TAREAS: list[Tarea] = [
    Tarea(id=1, titulo="Estudiar el endpoint /tareas", hecha=False),
    Tarea(id=2, titulo="Grabar el corto 25", hecha=True),
    Tarea(id=3, titulo="Revisar fuentes.md", hecha=False),
]


@app.get("/tareas", response_model=list[Tarea])
async def listar_tareas() -> list[Tarea]:
    """Devuelve la lista de tareas. Misma respuesta que el endpoint de Express."""
    return TAREAS


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
