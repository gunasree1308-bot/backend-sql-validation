SELECT LOWER(email) AS email, COUNT(*) AS copies
FROM customers
WHERE email IS NOT NULL AND TRIM(email) != ''
GROUP BY LOWER(email)
HAVING COUNT(*) > 1;
