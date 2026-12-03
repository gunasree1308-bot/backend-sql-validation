SELECT id AS customer_id, email, full_name
FROM customers
WHERE email IS NULL OR TRIM(email) = ''
   OR full_name IS NULL OR TRIM(full_name) = '';
