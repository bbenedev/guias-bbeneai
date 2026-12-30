BEGIN;
DELETE FROM clientes;
SELECT 'Quedan:', COUNT(*)
FROM clientes;
ROLLBACK;
