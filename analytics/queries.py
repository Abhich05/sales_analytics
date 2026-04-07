"""
SQL Queries for Sales Analytics Dashboard
Contains all SQL queries used for data analysis
"""

def get_top_selling_products(limit=10):
    """
    Query to get top selling products by quantity sold
    """
    return f"""
    SELECT 
        p.product_name,
        p.category,
        SUM(oi.quantity) as total_quantity_sold,
        SUM(oi.quantity * oi.unit_price) as total_revenue
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.product_id, p.product_name, p.category
    ORDER BY total_quantity_sold DESC
    LIMIT {limit};
    """

def get_monthly_revenue():
    """
    Query to get monthly revenue for the past year
    """
    return """
    SELECT 
        strftime('%Y-%m', o.order_date) as month,
        SUM(o.total_amount) as monthly_revenue,
        COUNT(o.order_id) as order_count
    FROM orders o
    WHERE o.order_date >= DATE('now', '-12 months')
    GROUP BY strftime('%Y-%m', o.order_date)
    ORDER BY month;
    """

def get_top_customers(limit=10):
    """
    Query to get top customers by total purchase amount
    """
    return f"""
    SELECT 
        c.customer_id,
        c.first_name,
        c.last_name,
        c.email,
        SUM(o.total_amount) as total_spent,
        COUNT(o.order_id) as order_count
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    GROUP BY c.customer_id, c.first_name, c.last_name, c.email
    ORDER BY total_spent DESC
    LIMIT {limit};
    """

def get_category_performance():
    """
    Query to get product category performance
    """
    return """
    SELECT 
        p.category,
        COUNT(DISTINCT p.product_id) as product_count,
        SUM(oi.quantity) as total_quantity_sold,
        SUM(oi.quantity * oi.unit_price) as total_revenue,
        AVG(oi.unit_price) as avg_price
    FROM order_items oi
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY p.category
    ORDER BY total_revenue DESC;
    """

def get_customer_distribution():
    """
    Query to get customer distribution by state
    """
    return """
    SELECT 
        c.state,
        COUNT(c.customer_id) as customer_count,
        SUM(o.total_amount) as total_revenue
    FROM customers c
    LEFT JOIN orders o ON c.customer_id = o.customer_id
    GROUP BY c.state
    ORDER BY customer_count DESC;
    """

def get_recent_orders(limit=10):
    """
    Query to get recent orders
    """
    return f"""
    SELECT 
        o.order_id,
        o.order_date,
        c.first_name || ' ' || c.last_name as customer_name,
        o.total_amount,
        o.status
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    ORDER BY o.order_date DESC
    LIMIT {limit};
    """