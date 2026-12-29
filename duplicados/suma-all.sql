SELECT SUM(pago) FROM (
  SELECT * FROM enero
  UNION ALL
  SELECT * FROM febrero);
