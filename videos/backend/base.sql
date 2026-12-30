CREATE TABLE usuarios (
    id INTEGER PRIMARY KEY,
    correo TEXT NOT NULL UNIQUE,
    clave TEXT NOT NULL,
    rol TEXT NOT NULL DEFAULT 'cliente' CHECK (rol IN ('cliente', 'admin'))
);
CREATE TABLE productos (
    id INTEGER PRIMARY KEY,
    nombre TEXT NOT NULL,
    precio INTEGER NOT NULL CHECK (precio > 0), -- en centavos
    stock INTEGER NOT NULL CHECK (stock >= 0)
);
CREATE TABLE pedidos (
    id INTEGER PRIMARY KEY,
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id),
    producto_id INTEGER NOT NULL REFERENCES productos(id),
    total INTEGER NOT NULL,
    direccion TEXT NOT NULL,
    llave TEXT NOT NULL,
    UNIQUE (usuario_id, llave) -- la misma compra no entra dos veces
);
CREATE TABLE sesiones (
    huella TEXT PRIMARY KEY, -- nunca el código original
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id),
    vence REAL NOT NULL
);
CREATE TABLE cambios_de_clave (
    huella TEXT PRIMARY KEY, -- sirve una sola vez
    usuario_id INTEGER NOT NULL REFERENCES usuarios(id),
    vence REAL NOT NULL
);
CREATE TABLE intentos (
    quien TEXT NOT NULL,
    cuando REAL NOT NULL
);
CREATE INDEX intentos_por_quien ON intentos (quien, cuando);
CREATE TABLE tareas (
    id INTEGER PRIMARY KEY,
    tipo TEXT NOT NULL,
    dato TEXT NOT NULL,
    hecha INTEGER NOT NULL DEFAULT 0
);
