BEGIN;
DELETE FROM clientes
WHERE id = 2;
SELECT 'Quedan:', COUNT(*)
FROM clientes;
COMMIT;
