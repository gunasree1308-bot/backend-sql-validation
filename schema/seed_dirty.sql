INSERT INTO customers (id, email, full_name) VALUES
    (1, 'anita@example.com', 'Anita Rao'),
    (2, 'vikram@example.com', 'Vikram Nair'),
    (3, 'Anita@example.com', 'Anita Duplicate'),
    (4, '', '');

INSERT INTO products (id, sku, price_cents) VALUES
    (1, 'PACK-1', 1000),
    (2, 'NOTE-1', 500);

INSERT INTO orders (id, customer_id, total_cents, status) VALUES
    (100, 1, 1500, 'placed'),
    (200, 999, 1000, 'placed'),
    (201, 2, 999, 'placed');

INSERT INTO order_items (id, order_id, product_id, qty, line_cents) VALUES
    (1, 100, 1, 1, 1000),
    (2, 100, 2, 1, 500),
    (3, 201, 2, 1, 500),
    (4, 201, 1, -2, 0),
    (5, 100, 404, 1, 0);
