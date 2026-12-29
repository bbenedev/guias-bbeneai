CREATE TABLE clientes (id INTEGER, nombre TEXT);
CREATE TABLE pedidos (cliente_id INTEGER, total INTEGER);
INSERT INTO clientes VALUES (1, 'Ana'), (2, 'Leo'), (3, 'Sol');
INSERT INTO pedidos VALUES (1, 50), (2, 30);
