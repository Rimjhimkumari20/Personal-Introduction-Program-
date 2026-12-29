import pandas as pd

# Day 1: Setup & Load Data
# Read the CSV file using pandas
df = pd.read_csv("sales_data.csv")

print("--- First 5 Rows of Data ---")
print(df.head())

# Day 2: Explore Data
# Check shape, columns, data types, and missing values
print("\n--- Dataset Shape (Rows, Columns) ---")
print(df.shape)

print("\n--- Column Names ---")
print(list(df.columns))

print("\n--- Dataset Info ---")
df.info()

print("\n--- Missing Values Before Cleaning ---")
print(df.isnull().sum())

print("\n--- Duplicate Rows Before Cleaning ---")
print(df.duplicated().sum())

# Day 3: Clean Data
# Fill missing number values with median
for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

# Fill missing text values with mode (most common value)
for col in df.select_dtypes(include="object").columns:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].mode()[0])

# Remove duplicate rows
df = df.drop_duplicates()

# Save the cleaned dataset to a new CSV file
df.to_csv("cleaned_sales_data.csv", index=False)

print("\n--- Missing Values After Cleaning ---")
print(df.isnull().sum().sum())

# Day 4: Analyze Sales
# Calculate basic sales metrics
total_revenue = df["Total_Sales"].sum()
average_sales = df["Total_Sales"].mean()
highest_sale = df["Total_Sales"].max()
lowest_sale = df["Total_Sales"].min()
total_units = df["Quantity"].sum()

print("\n--- Sales Analysis ---")
print(f"Total Revenue : Rs. {total_revenue:,.2f}")
print(f"Average Sales : Rs. {average_sales:,.2f}")
print(f"Highest Sale  : Rs. {highest_sale:,.2f}")
print(f"Lowest Sale   : Rs. {lowest_sale:,.2f}")
print(f"Total Units   : {total_units}")

# Find product-wise sales and best-selling product
product_sales = df.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Total_Sales", "sum")
).sort_values("Total_Revenue", ascending=False)

best_product = product_sales["Total_Revenue"].idxmax()

print("\n--- Product-wise Sales ---")
print(product_sales)
print("\nBest-Selling Product:", best_product)

# Find region-wise sales
region_sales = df.groupby("Region").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Total_Sales", "sum")
).sort_values("Total_Revenue", ascending=False)

top_region = region_sales["Total_Revenue"].idxmax()

print("\n--- Region-wise Sales ---")
print(region_sales)
print("\nTop Region:", top_region)

# Basic check to make sure Quantity * Price equals Total_Sales
check_totals = (df["Quantity"] * df["Price"] == df["Total_Sales"]).all()
print("\nTotal_Sales calculation check passed:", check_totals)

# Day 5: Create Report
# Save the formatted analysis report to a markdown file
with open("analysis_report.md", "w", encoding="utf-8") as file:
    file.write("# Sales Data Analysis Report\n\n")
    file.write("## 1. Project Overview\n")
    file.write("This project analyzes sales data from `sales_data.csv` using Python and pandas ")
    file.write("to find total revenue, average sales, best-selling product, and region-wise performance.\n\n")

    file.write("## 2. Setup Instructions\n")
    file.write("1. Open terminal inside the `Week-3` folder.\n")
    file.write("2. Install required libraries: `pip install -r requirements.txt`\n")
    file.write("3. Run the script: `python sales_analysis.py`\n\n")

    file.write("## 3. Key Sales Metrics\n")
    file.write(f"- **Total Revenue:** Rs. {total_revenue:,.2f}\n")
    file.write(f"- **Average Sales:** Rs. {average_sales:,.2f}\n")
    file.write(f"- **Highest Sale:** Rs. {highest_sale:,.2f}\n")
    file.write(f"- **Lowest Sale:** Rs. {lowest_sale:,.2f}\n")
    file.write(f"- **Total Units Sold:** {total_units}\n")
    file.write(f"- **Best-Selling Product:** {best_product}\n")
    file.write(f"- **Top Region:** {top_region}\n\n")

    file.write("## 4. Product-wise Analysis\n\n")
    file.write(product_sales.to_markdown())
    file.write("\n\n")

    file.write("## 5. Region-wise Analysis\n\n")
    file.write(region_sales.to_markdown())
    file.write("\n\n")

    file.write("## 6. Key Insights\n")
    file.write(f"- **{best_product}** is the best-selling product by total revenue and units sold.\n")
    file.write(f"- **{top_region}** is the top-performing region.\n")
    file.write("- No missing values or duplicate rows remained after cleaning.\n\n")

    file.write("## 7. Visual Documentation\n\n")
    file.write("![Sales Data Analysis Dashboard](images/sales_dashboard.png)\n\n")

    file.write("## 8. Validation Check\n")
    file.write(f"- Dataset rows after cleaning: {len(df)}\n")
    file.write(f"- Missing values after cleaning: {df.isnull().sum().sum()}\n")
    file.write(f"- Duplicate rows after cleaning: {df.duplicated().sum()}\n")
    file.write(f"- `Quantity * Price == Total_Sales` for all rows: **{check_totals}**\n")

print("\nAnalysis completed successfully!")
print("Report saved as analysis_report.md")
