// La pantalla solo pide y muestra. Las reglas viven en el backend.
const API = "http://127.0.0.1:8002";
const estado = document.querySelector("#estado");

async function pedir(ruta, cuerpo) {
  const r = await fetch(API + ruta, {
    method: cuerpo ? "POST" : "GET",
    credentials: "include", // manda la cookie de sesión
    headers: cuerpo ? { "Content-Type": "application/json" } : {},
    body: cuerpo && JSON.stringify(cuerpo),
  });
  const datos = await r.json();
  if (!r.ok) throw new Error(datos.error);
  return datos;
}

async function mostrar(tarea, armar) {
  estado.textContent = "Cargando…"; // 1. cargando
  try {
    const datos = await tarea();
    estado.textContent = datos ? armar(datos) : "No hay nada"; // 2. listo, 3. vacío
  } catch (e) {
    estado.textContent = e.message || "Sin conexión"; // 4. error
  }
}

const compra = { producto: 1, direccion: "Avenida Inventada 456", llave: crypto.randomUUID() };
const al = (id, f) => (document.querySelector(id).onclick = f);
al("#entrar", () =>
  mostrar(() => pedir("/login", { correo: "marcos@tienda.example", clave: "luna-verde-47-tren" }), () => "Hola, Marcos"));
al("#comprar", () => mostrar(() => pedir("/pedidos", compra), (d) => `Pedido ${d.pedido}` + (d.repetido ? " (ya estaba)" : "")));
al("#ajeno", () => mostrar(() => pedir("/pedidos/1"), (d) => d.direccion));
