"""
Sales Data Analysis Module
Handles database connection and data analysis using pandas
"""

import pandas as pd
import sqlalchemy
from sqlalchemy import create_engine
import os
from . import queries

def get_database_connection():
    """
    Create a database connection using SQLAlchemy
    Uses SQLite for simplicity, but can be easily changed to PostgreSQL
    """
    # For SQLite (default)
    db_path = os.path.join(os.path.dirname(__file__), '..', 'database', 'sales.db')
    engine = create_engine(f'sqlite:///{db_path}')
    
    # For PostgreSQL (uncomment and modify as needed)
    # db_user = os.getenv('DB_USER', 'postgres')
    # db_password = os.getenv('DB_PASSWORD', 'password')
    # db_host = os.getenv('DB_HOST', 'localhost')
    # db_port = os.getenv('DB_PORT', '5432')
    # db_name = os.getenv('DB_NAME', 'sales_analytics')
    # engine = create_engine(f'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}')
    
    return engine

def execute_query(query):
    """
    Execute a SQL query and return results as a pandas DataFrame
    """
    engine = get_database_connection()
    try:
        df = pd.read_sql(query, engine)
        return df
    except Exception as e:
        print(f"Error executing query: {e}")
        return pd.DataFrame()
    finally:
        engine.dispose()

def get_top_selling_products(limit=10):
    """Get top selling products"""
    query = queries.get_top_selling_products(limit)
    return execute_query(query)

def get_monthly_revenue():
    """Get monthly revenue data"""
    query = queries.get_monthly_revenue()
    return execute_query(query)

def get_top_customers(limit=10):
    """Get top customers"""
    query = queries.get_top_customers(limit)
    return execute_query(query)

def get_category_performance():
    """Get product category performance"""
    query = queries.get_category_performance()
    return execute_query(query)

def get_customer_distribution():
    """Get customer distribution by state"""
    query = queries.get_customer_distribution()
    return execute_query(query)

def get_recent_orders(limit=10):
    """Get recent orders"""
    query = queries.get_recent_orders(limit)
    return execute_query(query)

def generate_insights():
    """
    Generate business insights from the data
    Returns a dictionary of key metrics and insights
    """
    insights = {}
    
    # Get top selling products
    top_products = get_top_selling_products(5)
    if not top_products.empty:
        insights['top_product'] = top_products.iloc[0]['product_name']
        insights['top_product_revenue'] = top_products.iloc[0]['total_revenue']
    
    # Get monthly revenue trend
    monthly_revenue = get_monthly_revenue()
    if not monthly_revenue.empty:
        # Calculate month-over-month growth
        monthly_revenue['monthly_revenue'] = pd.to_numeric(monthly_revenue['monthly_revenue'])
        if len(monthly_revenue) >= 2:
            latest_month = monthly_revenue.iloc[-1]['monthly_revenue']
            previous_month = monthly_revenue.iloc[-2]['monthly_revenue']
            if previous_month > 0:
                mom_growth = ((latest_month - previous_month) / previous_month) * 100
                insights['mom_revenue_growth'] = round(mom_growth, 2)
        
        # Total revenue for period
        insights['total_revenue'] = monthly_revenue['monthly_revenue'].sum()
        insights['avg_monthly_revenue'] = monthly_revenue['monthly_revenue'].mean()
    
    # Get top customer
    top_customers = get_top_customers(1)
    if not top_customers.empty:
        insights['top_customer'] = f"{top_customers.iloc[0]['first_name']} {top_customers.iloc[0]['last_name']}"
        insights['top_customer_spent'] = top_customers.iloc[0]['total_spent']
    
    # Get category insights
    category_perf = get_category_performance()
    if not category_perf.empty:
        insights['top_category'] = category_perf.iloc[0]['category']
        insights['top_category_revenue'] = category_perf.iloc[0]['total_revenue']
    
    # Customer distribution
    customer_dist = get_customer_distribution()
    if not customer_dist.empty:
        insights['total_customers'] = customer_dist['customer_count'].sum()
        insights['customers_with_orders'] = customer_dist[customer_dist['total_revenue'] > 0]['customer_count'].sum()
    
    return insights

if __name__ == "__main__":
    # Test the analysis functions
    print("Testing analysis module...")
    
    print("\nTop Selling Products:")
    print(get_top_selling_products())
    
    print("\nMonthly Revenue:")
    print(get_monthly_revenue())
    
    print("\nTop Customers:")
    print(get_top_customers())
    
    print("\nCategory Performance:")
    print(get_category_performance())
    
    print("\nCustomer Distribution:")
    print(get_customer_distribution())
    
    print("\nBusiness Insights:")
    insights = generate_insights()
    for key, value in insights.items():
        print(f"{key}: {value}")