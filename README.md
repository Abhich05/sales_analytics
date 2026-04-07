# Sales Analytics Dashboard

A comprehensive data analytics system that reads sales data from a SQL database and generates business insights through SQL queries, pandas analysis, and matplotlib visualizations.

## Project Structure

```
sales_analytics/
    database/
        schema.sql          # Database schema definition
        seed_data.sql       # Sample data insertion scripts
    analytics/
        queries.py          # SQL query definitions
        analysis.py         # Data analysis functions using pandas
    visuals/
        charts.py           # Visualization functions using matplotlib
    main.py                 # Main application entry point
    requirements.txt        # Python dependencies
    README.md               # This file
```

## Architecture Overview

The Sales Analytics Dashboard follows a modular architecture:

1. **Database Layer**: PostgreSQL/SQLite database with normalized schema
   - Customers table: Stores customer information
   - Products table: Product catalog with categories and pricing
   - Orders table: Customer orders with timestamps and status
   - Order_Items table: Junction table linking orders to products

2. **Analytics Layer**: Python modules for data processing
   - SQL queries defined in `analytics/queries.py`
   - Data analysis and insight generation in `analytics/analysis.py`
   - Uses pandas for data manipulation and SQLAlchemy for database connectivity

3. **Visualization Layer**: Chart generation using matplotlib
   - Multiple chart types for different insights
   - Saved as high-resolution PNG files
   - Located in `visuals/charts.py`

4. **Application Layer**: Main orchestration in `main.py`
   - Database setup and initialization
   - Analysis execution and insight display
   - Visualization generation

## Database Schema

The system uses a normalized relational database with four main tables:

### Customers
- customer_id (Primary Key)
- first_name, last_name
- email (Unique)
- phone, address, city, state, zip_code
- registration_date

### Products
- product_id (Primary Key)
- product_name
- category
- price
- description
- stock_quantity
- created_at

### Orders
- order_id (Primary Key)
- customer_id (Foreign Key)
- order_date
- status
- total_amount

### Order_Items
- order_item_id (Primary Key)
- order_id (Foreign Key)
- product_id (Foreign Key)
- quantity
- unit_price
- total_price (computed column)

## SQL Queries Used

The system executes the following key SQL queries:

### 1. Top Selling Products
```sql
SELECT 
    p.product_name,
    p.category,
    SUM(oi.quantity) as total_quantity_sold,
    SUM(oi.total_price) as total_revenue
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.product_id, p.product_name, p.category
ORDER BY total_quantity_sold DESC
LIMIT 10;
```

### 2. Monthly Revenue
```sql
SELECT 
    TO_CHAR(o.order_date, 'YYYY-MM') as month,
    SUM(o.total_amount) as monthly_revenue,
    COUNT(o.order_id) as order_count
FROM orders o
WHERE o.order_date >= CURRENT_DATE - INTERVAL '12 months'
GROUP BY TO_CHAR(o.order_date, 'YYYY-MM')
ORDER BY month;
```

### 3. Top Customers
```sql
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
LIMIT 10;
```

### 4. Category Performance
```sql
SELECT 
    p.category,
    COUNT(DISTINCT p.product_id) as product_count,
    SUM(oi.quantity) as total_quantity_sold,
    SUM(oi.total_price) as total_revenue,
    AVG(oi.unit_price) as avg_price
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;
```

### 5. Customer Distribution
```sql
SELECT 
    c.state,
    COUNT(c.customer_id) as customer_count,
    SUM(o.total_amount) as total_revenue
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.state
ORDER BY customer_count DESC;
```

## Key Insights Generated

The analytics module generates the following business insights:

1. **Top Performing Products**: Identifies best-selling products by quantity and revenue
2. **Revenue Trends**: Tracks monthly revenue patterns and growth rates
3. **Customer Value Analysis**: Ranks customers by total purchase amount
4. **Category Analysis**: Evaluates performance across product categories
5. **Geographic Distribution**: Shows customer concentration by state/region
6. **Recent Activity**: Displays latest orders for operational monitoring

## Setup and Installation

### Prerequisites
- Python 3.8+
- pip package manager
- For PostgreSQL: PostgreSQL server (optional, SQLite used by default)

### Installation Steps

1. Clone or download the repository
2. Navigate to the project directory:
   ```bash
   cd sales_analytics
   ```

3. Install required Python packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Initialize the database and run the analysis:
   ```bash
   python main.py
   ```

## Usage

### Running the Full Dashboard
```bash
python main.py
```
This will:
1. Create/set up the database
2. Insert sample data
3. Run all analyses and display insights
4. Generate visualization charts in the `charts/` directory

### Running Specific Components

#### Database Setup Only
```python
from main import setup_database
setup_database()
```

#### Analysis Only
```python
from analytics.analysis import generate_insights
insights = generate_insights()
print(insights)
```

#### Visualization Only
```python
from visuals.charts import create_dashboard
create_dashboard()  # Creates charts in charts/ directory
```

## Sample Data

The system automatically generates realistic sample data:
- 100 customers with diverse geographic distribution
- 50 products across multiple categories
- 1000 orders with varying statuses and amounts
- Approximately 3000 order items (3-5 items per order average)

## Customization

### Changing Database Type
By default, the system uses SQLite for simplicity. To use PostgreSQL:

1. Install PostgreSQL driver:
   ```bash
   pip install psycopg2-binary
   ```

2. Update the connection string in `analytics/analysis.py`:
   ```python
   # Uncomment and modify these lines
   db_user = os.getenv('DB_USER', 'postgres')
   db_password = os.getenv('DB_PASSWORD', 'password')
   db_host = os.getenv('DB_HOST', 'localhost')
   db_port = os.getenv('DB_PORT', '5432')
   db_name = os.getenv('DB_NAME', 'sales_analytics')
   engine = create_engine(f'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}')
   ```

3. Set environment variables or modify the default values

### Modifying Sample Data Volume
Adjust the `LIMIT` clauses in `database/seed_data.sql`:
- Customers: Change `LIMIT 100`
- Products: Change `LIMIT 50` in the `generate_series` function
- Orders: Change `LIMIT 1000` in the `generate_series` function

## Generated Outputs

After running `main.py`, you will find:

1. **Database File**: `database/sales.db` (SQLite) or your PostgreSQL database
2. **Visualization Charts**: PNG files in the `charts/` directory:
   - `monthly_revenue.png`: Revenue trend over time
   - `top_products.png`: Top selling products by revenue
   - `customer_distribution.png`: Customer geographic distribution
   - `category_performance.png`: Category-wise sales analysis
3. **Console Output**: Key business insights and sample query results

## Extending the System

### Adding New Metrics
1. Add new SQL query functions in `analytics/queries.py`
2. Create corresponding analysis functions in `analytics/analysis.py`
3. Update `generate_insights()` to include new metrics
4. Add visualization functions in `visuals/charts.py` if needed
5. Call new functions from `main.py`

### Custom Visualizations
1. Create new chart functions in `visuals/charts.py` following existing patterns
2. Use matplotlib or other plotting libraries as needed
3. Save charts with descriptive names in the desired format

## Dependencies

- pandas: Data manipulation and analysis
- matplotlib: Data visualization
- SQLAlchemy: Database ORM and connection pooling
- (Optional) psycopg2-binary: PostgreSQL adapter

## License

This project is open source and available under the MIT License.

## Contact

For questions or support, please open an issue in the repository.