SELECT nombre, total
FROM clientes
INNER JOIN pedidos ON cliente_id = id;
