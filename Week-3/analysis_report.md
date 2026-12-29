# Sales Data Analysis Report

## 1. Project Overview
This project analyzes sales data from `sales_data.csv` using Python and pandas to find total revenue, average sales, best-selling product, and region-wise performance.

## 2. Setup Instructions
1. Open terminal inside the `Week-3` folder.
2. Install required libraries: `pip install -r requirements.txt`
3. Run the script: `python sales_analysis.py`

## 3. Key Sales Metrics
- **Total Revenue:** Rs. 12,365,048.00
- **Average Sales:** Rs. 123,650.48
- **Highest Sale:** Rs. 373,932.00
- **Lowest Sale:** Rs. 6,540.00
- **Total Units Sold:** 478
- **Best-Selling Product:** Laptop
- **Top Region:** North

## 4. Product-wise Analysis

| Product    |   Total_Quantity |   Total_Revenue |
|:-----------|-----------------:|----------------:|
| Laptop     |              136 |         3889210 |
| Tablet     |              127 |         2884340 |
| Phone      |              101 |         2859394 |
| Headphones |               48 |         1384033 |
| Monitor    |               66 |         1348071 |

## 5. Region-wise Analysis

| Region   |   Total_Quantity |   Total_Revenue |
|:---------|-----------------:|----------------:|
| North    |              147 |         3983635 |
| South    |              143 |         3737852 |
| East     |               94 |         2519639 |
| West     |               94 |         2123922 |

## 6. Key Insights
- **Laptop** is the best-selling product by total revenue and units sold.
- **North** is the top-performing region.
- No missing values or duplicate rows remained after cleaning.

## 7. Visual Documentation

![Sales Data Analysis Dashboard](images/sales_dashboard.png)

## 8. Validation Check
- Dataset rows after cleaning: 100
- Missing values after cleaning: 0
- Duplicate rows after cleaning: 0
- `Quantity * Price == Total_Sales` for all rows: **True**
