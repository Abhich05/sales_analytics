"""
Main Entry Point for Sales Analytics Dashboard
Orchestrates database setup, data analysis, and visualization generation
"""

import os
import subprocess
import sys
from pathlib import Path

def setup_database():
    """
    Set up the database by executing schema and seed data scripts
    """
    print("Setting up database...")
    
    # Import here to avoid circular imports
    from sqlalchemy import create_engine, text
    from analytics.analysis import get_database_connection
    
    # Get database connection
    engine = get_database_connection()
    
    try:
        # Read and execute schema
        schema_path = os.path.join('database', 'schema.sql')
        with open(schema_path, 'r') as f:
            schema_sql = f.read()
        
        with engine.connect() as conn:
            # Execute each statement separately
            statements = [stmt.strip() for stmt in schema_sql.split(';') if stmt.strip()]
            for statement in statements:
                if statement:
                    conn.execute(text(statement))
            conn.commit()
        
        print("Database schema created successfully.")
        
        # Read and execute seed data
        seed_path = os.path.join('database', 'seed_data.sql')
        with open(seed_path, 'r') as f:
            seed_sql = f.read()
        
        with engine.connect() as conn:
            # Execute each statement separately
            statements = [stmt.strip() for stmt in seed_sql.split(';') if stmt.strip()]
            for statement in statements:
                if statement:
                    conn.execute(text(statement))
            conn.commit()
        
        print("Sample data inserted successfully.")
        
    except Exception as e:
        print(f"Error setting up database: {e}")
        return False
    finally:
        engine.dispose()
    
    return True

def run_analysis():
    """
    Run the analysis and display insights
    """
    print("\nRunning sales analytics...")
    
    from analytics.analysis import generate_insights, get_top_selling_products, get_monthly_revenue, get_top_customers
    
    # Display key insights
    insights = generate_insights()
    
    print("\n=== KEY BUSINESS INSIGHTS ===")
    for key, value in insights.items():
        print(f"{key.replace('_', ' ').title()}: {value}")
    
    # Show sample data
    print("\n=== TOP 5 SELLING PRODUCTS ===")
    print(get_top_selling_products(5).to_string(index=False))
    
    print("\n=== MONTHLY REVENUE (LAST 6 MONTHS) ===")
    monthly_data = get_monthly_revenue()
    print(monthly_data.tail(6).to_string(index=False))
    
    print("\n=== TOP 5 CUSTOMERS ===")
    print(get_top_customers(5).to_string(index=False))

def generate_visualizations():
    """
    Generate and save all visualizations
    """
    print("\nGenerating visualizations...")
    
    from visuals.charts import create_dashboard
    create_dashboard()

def main():
    """
    Main function to run the sales analytics dashboard
    """
    print("=" * 50)
    print("SALES ANALYTICS DASHBOARD")
    print("=" * 50)
    
    # Setup database
    if not setup_database():
        print("Failed to set up database. Exiting.")
        sys.exit(1)
    
    # Run analysis
    run_analysis()
    
    # Generate visualizations
    generate_visualizations()
    
    print("\n" + "=" * 50)
    print("SALES ANALYTICS DASHBOARD COMPLETED SUCCESSFULLY!")
    print("=" * 50)
    print("\nGenerated files:")
    print("- Database: sales.db (in database/ directory)")
    print("- Charts: charts/ directory")
    print("- Check the charts/ directory for PNG visualizations")

if __name__ == "__main__":
    main()