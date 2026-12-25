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
