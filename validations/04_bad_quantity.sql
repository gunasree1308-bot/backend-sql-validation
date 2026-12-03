SELECT id AS item_id, order_id, qty
FROM order_items
WHERE qty <= 0;
