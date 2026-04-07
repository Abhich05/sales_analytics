-- Sample Data for Sales Analytics Dashboard (SQLite Compatible)
-- Inserts sample data for customers, products, orders, and order_items

-- Delete existing data
DELETE FROM order_items;
DELETE FROM orders;
DELETE FROM products;
DELETE FROM customers;

-- Insert sample customers (100 records)
WITH first_names AS (
    SELECT 'John' as name UNION ALL
    SELECT 'Jane' UNION ALL
    SELECT 'Michael' UNION ALL
    SELECT 'Emily' UNION ALL
    SELECT 'David' UNION ALL
    SELECT 'Sarah' UNION ALL
    SELECT 'Robert' UNION ALL
    SELECT 'Laura' UNION ALL
    SELECT 'James' UNION ALL
    SELECT 'Linda'
),
last_names AS (
    SELECT 'Smith' as name UNION ALL
    SELECT 'Johnson' UNION ALL
    SELECT 'Williams' UNION ALL
    SELECT 'Brown' UNION ALL
    SELECT 'Jones' UNION ALL
    SELECT 'Garcia' UNION ALL
    SELECT 'Miller' UNION ALL
    SELECT 'Davis' UNION ALL
    SELECT 'Rodriguez' UNION ALL
    SELECT 'Martinez'
),
cities AS (
    SELECT 'New York' as name, 'NY' as state UNION ALL
    SELECT 'Los Angeles', 'CA' UNION ALL
    SELECT 'Chicago', 'IL' UNION ALL
    SELECT 'Houston', 'TX' UNION ALL
    SELECT 'Phoenix', 'AZ' UNION ALL
    SELECT 'Philadelphia', 'PA' UNION ALL
    SELECT 'San Antonio', 'TX' UNION ALL
    SELECT 'San Diego', 'CA' UNION ALL
    SELECT 'Dallas', 'TX' UNION ALL
    SELECT 'San Jose', 'CA'
),
streets AS (
    SELECT 'Main St' as name UNION ALL
    SELECT 'Oak Ave' UNION ALL
    SELECT 'Pine Rd' UNION ALL
    SELECT 'Elm St' UNION ALL
    SELECT 'Maple Dr' UNION ALL
    SELECT 'Cedar Ln' UNION ALL
    SELECT 'Washington Blvd' UNION ALL
    SELECT 'Lincoln Way'
)
INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code, registration_date)
SELECT 
    fn.name,
    ln.name,
    LOWER(fn.name || '.' || ln.name || '@example.com'),
    '(555) ' || printf('%03d', ABS(RANDOM()) % 900 + 100) || '-' || printf('%04d', ABS(RANDOM()) % 9000 + 1000),
    printf('%d', ABS(RANDOM()) % 10000 + 1) || ' ' ||
    (SELECT name FROM streets ORDER BY RANDOM() LIMIT 1),
    (SELECT name FROM cities ORDER BY RANDOM() LIMIT 1),
    (SELECT state FROM cities ORDER BY RANDOM() LIMIT 1),
    printf('%05d', ABS(RANDOM()) % 90000 + 10000),
    DATE('now', '-' || (ABS(RANDOM()) % 365) || ' days')
FROM first_names fn, last_names ln
LIMIT 100;

-- Insert sample products (50 records)
WITH product_types AS (
    SELECT 'Laptop' as type UNION ALL
    SELECT 'Mouse' UNION ALL
    SELECT 'Keyboard' UNION ALL
    SELECT 'Monitor' UNION ALL
    SELECT 'Headphones' UNION ALL
    SELECT 'Speaker' UNION ALL
    SELECT 'Webcam' UNION ALL
    SELECT 'USB Drive' UNION ALL
    SELECT 'External SSD' UNION ALL
    SELECT 'Router'
),
variants AS (
    SELECT 'Pro' as variant UNION ALL
    SELECT 'Basic' UNION ALL
    SELECT 'Wireless' UNION ALL
    SELECT 'Gaming' UNION ALL
    SELECT 'Professional' UNION ALL
    SELECT 'Mini' UNION ALL
    SELECT 'Max' UNION ALL
    SELECT 'Plus' UNION ALL
    SELECT 'Lite' UNION ALL
    SELECT 'Ultra'
),
categories AS (
    SELECT 'Electronics' as cat UNION ALL
    SELECT 'Accessories' UNION ALL
    SELECT 'Computers' UNION ALL
    SELECT 'Peripherals' UNION ALL
    SELECT 'Audio' UNION ALL
    SELECT 'Video' UNION ALL
    SELECT 'Storage' UNION ALL
    SELECT 'Networking'
)
INSERT INTO products (product_name, category, price, description, stock_quantity)
SELECT 
    pt.type || ' ' || v.variant,
    c.cat,
    ROUND((RANDOM() * 500) + 20, 2),
    'High-quality ' || pt.type || ' for daily use',
    ABS(RANDOM()) % 100
FROM product_types pt, variants v, categories c
LIMIT 50;

-- Insert sample orders (1000 records)
-- Using CASE statement to randomly assign status
INSERT INTO orders (customer_id, order_date, status, total_amount)
SELECT 
    ABS(RANDOM()) % 100 + 1,
    DATE('now', '-' || (ABS(RANDOM()) % 365) || ' days'),
    CASE (ABS(RANDOM()) % 5)
        WHEN 0 THEN 'pending'
        WHEN 1 THEN 'processing'
        WHEN 2 THEN 'shipped'
        WHEN 3 THEN 'delivered'
        ELSE 'cancelled'
    END,
    0.00  -- Will be updated later
FROM (
    SELECT 1 as n FROM (
        SELECT 1 UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4
    ) a, (
        SELECT 1 UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4
    ) b, (
        SELECT 1 UNION ALL SELECT 2 UNION ALL SELECT 3 UNION ALL SELECT 4
    ) c
    LIMIT 1000
);

-- Insert sample order_items (approximately 3-5 items per order)
-- Note: total_price will be calculated in the application layer
INSERT INTO order_items (order_id, product_id, quantity, unit_price)
SELECT 
    o.order_id,
    ABS(RANDOM()) % 50 + 1,
    ABS(RANDOM()) % 5 + 1,
    p.price
FROM orders o
JOIN products p ON p.product_id = ABS(RANDOM()) % 50 + 1
WHERE o.order_id BETWEEN 1 AND 1000
AND RANDOM() < 0.8  -- About 80% of orders will have items
ORDER BY o.order_id, RANDOM()
LIMIT 3000;  -- Aim for ~3 items per order on average

-- Update order totals based on order_items using a subquery
UPDATE orders
SET total_amount = (
    SELECT COALESCE(SUM(oi.quantity * oi.unit_price), 0)
    FROM order_items oi
    WHERE oi.order_id = orders.order_id
)
WHERE order_id BETWEEN 1 AND 1000;

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_orders_customer_id ON orders(customer_id);
CREATE INDEX IF NOT EXISTS idx_orders_order_date ON orders(order_date);
CREATE INDEX IF NOT EXISTS idx_order_items_order_id ON order_items(order_id);
CREATE INDEX IF NOT EXISTS idx_order_items_product_id ON order_items(product_id);
CREATE INDEX IF NOT EXISTS idx_products_category ON products(category);