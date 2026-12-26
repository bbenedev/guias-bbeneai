# RUTA — El mismo endpoint en FastAPI y en Express

## Qué es cada uno
- **FastAPI**: framework web para crear APIs con Python, apoyado en los tipos del lenguaje.
- **Express**: framework web minimalista para Node.js.

## FastAPI · `main.py`
```python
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
```
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn httpx
python main.py
```
Abre `http://127.0.0.1:8000/docs`: la documentación ya está ahí y puedes probar la ruta.

## Express · `index.js`
```js
const express = require("express");

const app = express();
const PORT = 3001;
const HOST = "127.0.0.1";

// Mismos datos que demo/fastapi/main.py: la respuesta JSON debe ser idéntica.
const tareas = [
  { id: 1, titulo: "Estudiar el endpoint /tareas", hecha: false },
  { id: 2, titulo: "Grabar el corto 25", hecha: true },
  { id: 3, titulo: "Revisar fuentes.md", hecha: false },
];

// Misma respuesta JSON que el endpoint de FastAPI GET /tareas
app.get("/tareas", (req, res) => {
  res.json(tareas);
});

app.listen(PORT, HOST, () => {
  console.log(`Express escuchando en http://${HOST}:${PORT}/tareas`);
});
```
```bash
npm init -y
npm install express
node index.js
```
La ruta queda en `http://127.0.0.1:3001/tareas`. En esta demo `/docs` da 404: en Express la documentación la agregas tú.

## Mide tú mismo · `medir.py`
```python
"""Medición de un endpoint GET con httpx (asyncio para concurrencia).

No requiere oha ni wrk; usa httpx (https://www.python-httpx.org/).

Uso (con el servidor corriendo):
    python medir.py http://127.0.0.1:8000/tareas
    python medir.py http://127.0.0.1:3001/tareas --concurrencia 20 --peticiones 200

Advertencia: úsalo solo contra servidores propios o locales (localhost).
Si la URL apunta a otro host, imprime una advertencia antes de medir.

Salida: peticiones completadas/errores, tiempo total de pared,
peticiones por segundo (completadas / tiempo total) y latencia promedio
y p95 solo de las peticiones exitosas. Si hay errores, sale con código 1.
"""

import argparse
import asyncio
import math
import sys
import time
from urllib.parse import urlparse

import httpx

HOSTS_LOCALES = {"localhost", "127.0.0.1", "::1"}


async def medir(url: str, peticiones: int, concurrencia: int) -> dict:
    semaforo = asyncio.Semaphore(concurrencia)
    latencias: list[float] = []  # solo peticiones exitosas
    errores = 0
    completadas = 0

    async def una_peticion(cliente: httpx.AsyncClient) -> None:
        nonlocal completadas, errores
        async with semaforo:
            inicio = time.perf_counter()
            try:
                respuesta = await cliente.get(url, timeout=10.0)
                respuesta.raise_for_status()
            except Exception:
                errores += 1
            else:
                completadas += 1
                latencias.append(time.perf_counter() - inicio)

    async with httpx.AsyncClient() as cliente:
        inicio_total = time.perf_counter()
        await asyncio.gather(*(una_peticion(cliente) for _ in range(peticiones)))
        tiempo_total = time.perf_counter() - inicio_total

    latencias.sort()
    if latencias:
        promedio = sum(latencias) / len(latencias)
        indice_p95 = max(0, math.ceil(0.95 * len(latencias)) - 1)
        p95 = latencias[indice_p95]
    else:
        promedio = 0.0
        p95 = 0.0
    rps = completadas / tiempo_total if tiempo_total > 0 else 0.0

    return {
        "url": url,
        "peticiones": peticiones,
        "completadas": completadas,
        "errores": errores,
        "concurrencia": concurrencia,
        "tiempo_total_s": round(tiempo_total, 4),
        "peticiones_por_segundo": round(rps, 2),
        "latencia_promedio_ms": round(promedio * 1000, 2) if latencias else None,
        "latencia_p95_ms": round(p95 * 1000, 2) if latencias else None,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Mide un endpoint GET con httpx")
    parser.add_argument("url", help="URL del endpoint, ej. http://127.0.0.1:8000/tareas")
    parser.add_argument("--peticiones", type=int, default=1000, help="Total de peticiones")
    parser.add_argument("--concurrencia", type=int, default=50, help="Peticiones concurrentes")
    args = parser.parse_args()

    if args.peticiones < 1 or args.concurrencia < 1:
        parser.error("--peticiones y --concurrencia deben ser mayores que 0")

    host = urlparse(args.url).hostname or ""
    if host not in HOSTS_LOCALES:
        print(
            f"ADVERTENCIA: '{host}' no es un host local. "
            "Usa este script solo contra tus propios servidores.",
            file=sys.stderr,
        )

    resultado = asyncio.run(medir(args.url, args.peticiones, args.concurrencia))

    print(f"\nMedición para {resultado['url']}")
    print(f"  Peticiones:       {resultado['completadas']}/{resultado['peticiones']} (errores: {resultado['errores']})")
    print(f"  Concurrencia:     {resultado['concurrencia']}")
    print(f"  Tiempo total:     {resultado['tiempo_total_s']} s")
    print(f"  Peticiones/s:     {resultado['peticiones_por_segundo']}")
    if resultado["latencia_promedio_ms"] is None:
        print("  Latencia promedio: n/a (sin peticiones exitosas)")
        print("  Latencia p95:     n/a (sin peticiones exitosas)\n")
    else:
        print(f"  Latencia promedio:{resultado['latencia_promedio_ms']} ms")
        print(f"  Latencia p95:     {resultado['latencia_p95_ms']} ms\n")

    if resultado["errores"] > 0:
        print(
            f"ERROR: {resultado['errores']} peticiones fallaron. "
            "Revisa que el servidor esté levantado y la URL sea correcta.",
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
```
Con los dos servidores corriendo, uno por terminal, abre otra y activa el entorno:
```bash
source .venv/bin/activate
python medir.py http://127.0.0.1:8000/tareas
python medir.py http://127.0.0.1:3001/tareas
```
Son 1.000 peticiones, 50 a la vez. Tu resultado va a ser distinto al del video: depende de tu computadora y de lo que tengas abierto.

## La validación · `validar.py`
Guárdalo junto a `main.py`. Muestra qué pasa si el id no es un número:
```python
"""¿Qué pasa si el id no es un número? Pydantic lo rechaza con el mismo modelo que usa la API."""
from pydantic import ValidationError
from main import Tarea
try: Tarea(id="uno", titulo="Leer")
except ValidationError as e: print("id='uno'\nrechazado:", e.errors()[0]["type"])
```

## Los comandos del video
En el video, `main.py` y `validar.py` están en la carpeta `fastapi`, `index.js` en la carpeta `express` y `medir.py` afuera. Desde esa carpeta de afuera:
```bash
sed -n '21,22p;24p' fastapi/main.py
sed -n 7,10p fastapi/main.py
sed -n '1p;3p' express/index.js
sed -n 15,17p express/index.js
grep -o 'app.get("[^"]*"' express/index.js
python fastapi/validar.py
grep -o '"--.*default=[0-9]*' medir.py
```

## ¿Cuál elijo?
- **FastAPI**: si tu proyecto ya usa Python y quieres validación y documentación desde el inicio.
- **Express**: si ya trabajas con Node.js y prefieres empezar con lo mínimo.

Fuentes: fastapi.tiangolo.com y expressjs.com.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
