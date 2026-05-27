# ============================================================
# Sales Data Analysis - Project
# ============================================================
# Step 1: Import required library
import pandas as pd

# ============================================================
# Day 1: Load Data
# ============================================================
# Load the CSV file into a DataFrame
df = pd.read_csv('sales_data.csv')

print("=" * 55)
print("        SALES DATA ANALYSIS REPORT")
print("=" * 55)

# ============================================================
# Day 2: Explore Data - Check shape, columns, data types
# ============================================================
print("\n📋 DATASET OVERVIEW")
print(f"  Rows      : {df.shape[0]}")
print(f"  Columns   : {df.shape[1]}")
print(f"  Column Names: {', '.join(df.columns.tolist())}")
print("\n  Data Types:")
for col, dtype in df.dtypes.items():
    print(f"    {col:<15}: {dtype}")

print("\n  First 5 Rows:")
print(df.head().to_string(index=False))

# ============================================================
# Day 3: Clean Data - Handle missing values, duplicates
# ============================================================
print("\n\n🧹 DATA CLEANING")

# Check for missing values
missing = df.isnull().sum()
total_missing = missing.sum()
print(f"  Missing Values   : {total_missing} (Dataset is clean!)" if total_missing == 0 else f"  Missing Values: {missing[missing > 0].to_dict()}")

# Check and remove duplicates
duplicates = df.duplicated().sum()
df = df.drop_duplicates()
print(f"  Duplicate Rows   : {duplicates} (removed)" if duplicates > 0 else f"  Duplicate Rows   : {duplicates} (none found)")

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])
print(f"  Date Range       : {df['Date'].min().date()} to {df['Date'].max().date()}")

# ============================================================
# Day 4: Analyze Sales - Calculate metrics, find best product
# ============================================================
print("\n\n📊 SALES METRICS")

# Metric 1: Total Revenue
total_revenue = df['Total_Sales'].sum()
print(f"  Total Revenue    : ₹{total_revenue:,.2f}")

# Metric 2: Average Sale per Transaction
avg_sales = df['Total_Sales'].mean()
print(f"  Avg Sale Value   : ₹{avg_sales:,.2f}")

# Metric 3: Highest & Lowest Single Transaction
max_sale = df['Total_Sales'].max()
min_sale = df['Total_Sales'].min()
print(f"  Highest Sale     : ₹{max_sale:,.2f}")
print(f"  Lowest Sale      : ₹{min_sale:,.2f}")

# Metric 4: Total Units Sold
total_units = df['Quantity'].sum()
print(f"  Total Units Sold : {total_units}")

# Best-selling product by Revenue
print("\n\n🏆 PRODUCT PERFORMANCE")
product_revenue = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False)
product_qty = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
best_product = product_revenue.idxmax()

print(f"  Best-Selling Product (by Revenue): {best_product}")
print(f"\n  {'Product':<15} {'Revenue (₹)':>15} {'Units Sold':>12}")
print(f"  {'-'*45}")
for product in product_revenue.index:
    rev = product_revenue[product]
    qty = product_qty[product]
    tag = " ⭐" if product == best_product else ""
    print(f"  {product:<15} {rev:>15,.0f} {qty:>12}{tag}")

# Region-wise Performance
print("\n\n🌍 REGION-WISE SALES")
region_sales = df.groupby('Region')['Total_Sales'].sum().sort_values(ascending=False)
print(f"  {'Region':<10} {'Revenue (₹)':>15} {'Share %':>10}")
print(f"  {'-'*38}")
for region, rev in region_sales.items():
    share = (rev / total_revenue) * 100
    print(f"  {region:<10} {rev:>15,.0f} {share:>9.1f}%")

# Monthly Trend
print("\n\n📅 MONTHLY REVENUE TREND")
df['Month'] = df['Date'].dt.to_period('M')
monthly = df.groupby('Month')['Total_Sales'].sum()
print(f"  {'Month':<12} {'Revenue (₹)':>15}")
print(f"  {'-'*30}")
for month, rev in monthly.items():
    print(f"  {str(month):<12} {rev:>15,.0f}")

# ============================================================
# Day 5: Final Summary / Insights
# ============================================================
print("\n\n💡 KEY INSIGHTS")
top_region = region_sales.idxmax()
print(f"  1. Total revenue generated: ₹{total_revenue:,.2f}")
print(f"  2. Best-selling product  : {best_product} (₹{product_revenue[best_product]:,.0f})")
print(f"  3. Top performing region : {top_region} (₹{region_sales[top_region]:,.0f})")
print(f"  4. Average transaction   : ₹{avg_sales:,.2f}")
print(f"  5. {product_qty.idxmax()} had the most units sold: {product_qty.max()} units")

print("\n" + "=" * 55)
print("        END OF REPORT")
print("=" * 55)
