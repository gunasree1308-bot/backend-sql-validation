SELECT o.id AS order_id,
       o.total_cents,
       COALESCE(SUM(i.line_cents), 0) AS items_cents
FROM orders o
LEFT JOIN order_items i ON i.order_id = o.id
GROUP BY o.id, o.total_cents
HAVING o.total_cents != COALESCE(SUM(i.line_cents), 0);
