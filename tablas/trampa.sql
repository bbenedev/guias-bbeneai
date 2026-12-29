SELECT nombre, total
FROM clientes
LEFT JOIN pedidos ON cliente_id = id
WHERE total > 0;
