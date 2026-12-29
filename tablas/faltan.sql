SELECT nombre
FROM clientes
LEFT JOIN pedidos ON cliente_id = id
WHERE total IS NULL;
