SELECT SUM(pago) FROM (
  SELECT * FROM enero
  UNION
  SELECT * FROM febrero);
