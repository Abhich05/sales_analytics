"""
Visualization Module for Sales Analytics Dashboard
Generates charts and graphs using matplotlib
"""

import matplotlib.pyplot as plt
import pandas as pd
import os
import sys

# Add the project root to the path so we can import from analytics
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from analytics import analysis

# Set style for better looking charts
plt.style.use('seaborn-v0_8')
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

def create_revenue_chart(save_path=None):
    """
    Create a line chart showing monthly revenue trend
    """
    df = analysis.get_monthly_revenue()
    
    if df.empty:
        print("No data available for revenue chart")
        return None
    
    # Convert month to datetime for proper sorting
    df['month_dt'] = pd.to_datetime(df['month'] + '-01')
    df = df.sort_values('month_dt')
    
    fig, ax = plt.subplots(figsize=(14, 7))
    ax.plot(df['month'], df['monthly_revenue'], marker='o', linewidth=2, markersize=8)
    ax.set_title('Monthly Revenue Trend', fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Month', fontsize=12)
    ax.set_ylabel('Revenue ($)', fontsize=12)
    ax.grid(True, alpha=0.3)
    
    # Rotate x-axis labels for better readability
    plt.xticks(rotation=45)
    
    # Format y-axis as currency
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Revenue chart saved to {save_path}")
    
    return fig

def create_top_products_chart(save_path=None, top_n=10):
    """
    Create a horizontal bar chart showing top selling products
    """
    df = analysis.get_top_selling_products(top_n)
    
    if df.empty:
        print("No data available for top products chart")
        return None
    
    fig, ax = plt.subplots(figsize=(12, 8))
    bars = ax.barh(range(len(df)), df['total_revenue'], color='skyblue', edgecolor='navy')
    ax.set_yticks(range(len(df)))
    ax.set_yticklabels(df['product_name'])
    ax.set_xlabel('Total Revenue ($)', fontsize=12)
    ax.set_title(f'Top {top_n} Selling Products by Revenue', fontsize=16, fontweight='bold', pad=20)
    ax.grid(True, alpha=0.3, axis='x')
    
    # Add value labels on bars
    for i, bar in enumerate(bars):
        width = bar.get_width()
        ax.text(width, bar.get_y() + bar.get_height()/2, 
                f'${width:,.0f}', ha='left', va='center', fontweight='bold')
    
    # Invert y-axis to have highest value at top
    ax.invert_yaxis()
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Top products chart saved to {save_path}")
    
    return fig

def create_customer_distribution_chart(save_path=None):
    """
    Create a pie chart showing customer distribution by state
    """
    df = analysis.get_customer_distribution()
    
    if df.empty:
        print("No data available for customer distribution chart")
        return None
    
    # Filter out states with zero customers for cleaner visualization
    df = df[df['customer_count'] > 0]
    
    fig, ax = plt.subplots(figsize=(10, 8))
    wedges, texts, autotexts = ax.pie(df['customer_count'], 
                                      labels=df['state'],
                                      autopct='%1.1f%%',
                                      startangle=90,
                                      colors=plt.cm.Set3(range(len(df))))
    
    ax.set_title('Customer Distribution by State', fontsize=16, fontweight='bold', pad=20)
    
    # Improve text visibility
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Customer distribution chart saved to {save_path}")
    
    return fig

def create_category_performance_chart(save_path=None):
    """
    Create a grouped bar chart showing category performance
    """
    df = analysis.get_category_performance()
    
    if df.empty:
        print("No data available for category performance chart")
        return None
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Revenue by category
    bars1 = ax1.bar(df['category'], df['total_revenue'], color='lightcoral', edgecolor='darkred')
    ax1.set_title('Revenue by Product Category', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Revenue ($)', fontsize=12)
    ax1.tick_params(axis='x', rotation=45)
    ax1.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for bar in bars1:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'${height:,.0f}', ha='center', va='bottom', fontweight='bold')
    
    # Quantity sold by category
    bars2 = ax2.bar(df['category'], df['total_quantity_sold'], color='lightgreen', edgecolor='darkgreen')
    ax2.set_title('Quantity Sold by Product Category', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Quantity Sold', fontsize=12)
    ax2.tick_params(axis='x', rotation=45)
    ax2.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for bar in bars2:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height):,}', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Category performance chart saved to {save_path}")
    
    return fig

def create_dashboard(save_dir='charts'):
    """
    Create all charts and save them to the specified directory
    """
    # Create directory if it doesn't exist
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)
    
    print("Generating sales analytics dashboard...")
    
    # Create all charts
    create_revenue_chart(os.path.join(save_dir, 'monthly_revenue.png'))
    create_top_products_chart(os.path.join(save_dir, 'top_products.png'))
    create_customer_distribution_chart(os.path.join(save_dir, 'customer_distribution.png'))
    create_category_performance_chart(os.path.join(save_dir, 'category_performance.png'))
    
    print(f"All charts saved to {save_dir}/ directory")

if __name__ == "__main__":
    # Test the visualization functions
    print("Testing visualization module...")
    create_dashboard()