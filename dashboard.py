Interactive Sales Dashboard

# ================================
# 1. Import Required Libraries
# ================================
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

import plotly.express as px
from plotly.subplots import make_subplots


# ================================
# 2. Load and Prepare Data
# ================================
def load_data(filepath):
    """Load and preprocess sales data"""
    df = pd.read_csv(filepath)

    # Convert Date column
    df['Date'] = pd.to_datetime(df['Date'])

    # Create Month-Year column
    df['Month_Year'] = df['Date'].dt.to_period('M').astype(str)

    return df


# ================================
# 3. Seaborn Visualizations
# ================================
def create_seaborn_plots(df):
    """Create and save seaborn plots"""
    sns.set_style("whitegrid")

    # 1. Box Plot – Price Distribution by Product
    plt.figure(figsize=(8, 5))
    sns.boxplot(x='Product', y='Price', data=df)
    plt.title("Price Distribution by Product")
    plt.tight_layout()
    plt.savefig("visualizations/price_distribution.png")
    plt.close()

    # 2. Bar Plot – Total Sales by Product
    product_sales = df.groupby('Product')['Total_Sales'].sum().reset_index()
    plt.figure(figsize=(8, 5))
    sns.barplot(x='Product', y='Total_Sales', data=product_sales)
    plt.title("Total Sales by Product")
    plt.tight_layout()
    plt.savefig("visualizations/product_sales.png")
    plt.close()

    # 3. Line Plot – Monthly Sales Trend
    monthly_sales = df.groupby('Month_Year')['Total_Sales'].sum().reset_index()
    plt.figure(figsize=(10, 5))
    sns.lineplot(x='Month_Year', y='Total_Sales', data=monthly_sales, marker='o')
    plt.xticks(rotation=45)
    plt.title("Monthly Sales Trend")
    plt.tight_layout()
    plt.savefig("visualizations/sales_trend.png")
    plt.close()

    # 4. Bar Plot – Sales by Region
    region_sales = df.groupby('Region')['Total_Sales'].sum().reset_index()
    plt.figure(figsize=(6, 4))
    sns.barplot(x='Region', y='Total_Sales', data=region_sales)
    plt.title("Sales by Region")
    plt.tight_layout()
    plt.savefig("visualizations/region_sales.png")
    plt.close()

    # 5. Heatmap – Correlation Analysis
    plt.figure(figsize=(6, 4))
    sns.heatmap(
        df[['Quantity', 'Price', 'Total_Sales']].corr(),
        annot=True,
        cmap='coolwarm'
    )
    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig("visualizations/correlation_heatmap.png")
    plt.close()

    return product_sales, monthly_sales, region_sales


# ================================
# 4. Plotly Interactive Dashboard
# ================================
def create_dashboard(df, product_sales, monthly_sales, region_sales):
    """Create interactive Plotly dashboard"""

    fig_line = px.line(
        monthly_sales,
        x='Month_Year',
        y='Total_Sales',
        title="Monthly Sales Trend",
        markers=True
    )

    fig_product = px.bar(
        product_sales,
        x='Product',
        y='Total_Sales',
        title="Product-wise Sales"
    )

    fig_region = px.bar(
        region_sales,
        x='Region',
        y='Total_Sales',
        title="Region-wise Sales"
    )

    fig_scatter = px.scatter(
        df,
        x='Price',
        y='Total_Sales',
        color='Product',
        hover_data=['Region'],
        title="Price vs Total Sales"
    )

    dashboard = make_subplots(
        rows=2, cols=2,
        subplot_titles=[
            "Monthly Sales Trend",
            "Product-wise Sales",
            "Region-wise Sales",
            "Price vs Sales"
        ]
    )

    dashboard.add_trace(fig_line.data[0], row=1, col=1)
    dashboard.add_trace(fig_product.data[0], row=1, col=2)
    dashboard.add_trace(fig_region.data[0], row=2, col=1)
    dashboard.add_trace(fig_scatter.data[0], row=2, col=2)

    dashboard.update_layout(
        title_text="Interactive Sales Dashboard",
        height=850,
        showlegend=True,
        template="plotly_dark"
    )

    dashboard.show()


# ================================
# 5. Main Execution
# ================================
if __name__ == "__main__":
    # Load data
    df = load_data("data/sales_data.csv")

    # Create seaborn plots
    product_sales, monthly_sales, region_sales = create_seaborn_plots(df)

    # Create interactive dashboard
    create_dashboard(df, product_sales, monthly_sales, region_sales)
