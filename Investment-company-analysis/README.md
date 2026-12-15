Financial Data Analysis is an Investment Company.

1. Project Overview

The goal of the project is to analyse financial transaction data from a fictional investment company to uncover business trends, assess investment performance and provide insights for data-driven decision making.

The project covers an end to end data analysis process: Data Inspection, Data Cleaning, Exploratory Data Analysis (EDA), Statistical Analysis, Data Visualization, and Interactive Business Intelligence Reporting.

Data preparation and analysis were performed using Python, and the interactive dashboard was created with Power BI to gain insights into financial performance and business trends.

Note: Data used in this project is synthetic and for educational and portfolio development purposes only. It is not a real investment firm or real financial transactions.

2. Project Objectives

The objective of this project was to analyse investment transaction data to evaluate financial performance, identify trends, and uncover potential data-quality issues.

The analysis focused on:
- Evaluating sales and profitability across investment products.
- Comparing financial performance across countries and marketing campaigns.
- Examining relationships between transaction variables.
- Identifying potential outliers and inconsistencies in recorded sales.

3. Business Questions

The project answered the following questions:

1. Which investment products generate the highest and lowest profits?
2. Which products have the most loss-making transactions?
3. Which countries perform best in terms of average sales?
4. Which investment products perform best in different countries?
5. Which marketing campaigns generate the highest sales?
6. How are price, quantity, and sales related?
7. How different are recorded sales from calculated sales?
8. Are there any potential outliers in transaction sales?

4. Tools & Technologies

- Python: Data cleaning, analysis, and calculations.
- Pandas: Data manipulation and exploration.
- Matplotlib: Data visualization.
- Power BI: Interactive dashboards and reporting.
- Visual Studio Code: Python development environment.

5. Dataset Description

The project uses a fictional investment company transaction dataset containing information about investment products, transactions, customers, countries, currencies, sales, and profits.

- Original dataset: 1,845 rows and 29 columns.
- Duplicate records removed: 45.
- Final dataset: 1,800 rows and 31 columns.

Note: The dataset is synthetic and does not represent actual financial transactions or a real investment company.

6. Data Cleaning & Preparation

Data cleaning and preparation were performed using Python and Pandas.

Main steps included:

- Inspected the dataset's structure, data types, and missing values.
- Removed 45 duplicate records.
- Removed two unnecessary columns: `unused_export_field` and `internal_notes`.
- Standardized categorical values and removed unnecessary whitespace.
- Retained missing values rather than introducing assumptions through imputation.
- Created calculated columns to compare recorded sales with price multiplied by quantity.
- Identified potential sales outliers using the IQR method separately for each currency.

The final dataset had 1,800 records and 31 columns, including a `Sales_Outlier` flag.

7. Exploratory Data Analysis (EDA)

7.1 Investment Product Profitability
- Gold Exposure Fund generated the highest total profit in the analyzed currency.
- Sector Rotation ETF generated the lowest total profit.

7.2 Loss-Making Transactions
- 533 transactions (29.61%) recorded negative profit.
- Growth Equity Partnership had the highest number of loss-making transactions.
- Large-Cap Equity Fund had the highest percentage of loss-making transactions relative to its own records.

7.3 Country Sales Performance
Using USD transactions for comparison:
- The United States generated the highest total sales by country.
- Singapore recorded the highest average sales per transactions.
- The United States had the highest number of campaign transactions.

7.4 Investment Product Performance by Country
United States – USD Transactions
- Digital Infrastructure Fund generated the highest total sales at approximately $901,724, with 9 transactions.
- Global Index ETF recorded the highest average sales per transaction at approximately $137,142, based on 3 transactions.
- Venture Capital Allocation generated the lowest total sales at approximately $8,558, with 1 transaction.

7.5 Marketing Campaign Performance by Country
United States – USD Transactions
- ESG Insights generated the highest total sales at approximately $1.58 million.
- Retirement Planning 2025 recorded the highest average sales per transaction at approximately $94,047.
- Global Markets Webinar had the highest transaction count with 21 records.

7.6 Correlation Analysis

United States – USD Transactions

- Price and Quantity: -0.1110 (very weak negative correlation).
- Price and Sales: 0.6758 (moderately strong positive correlation).
- Quantity and Sales: 0.5494 (moderate positive correlation).

Price and Sales showed the strongest positive relationship, followed by Quantity and Sales. Correlation does not imply causation. 

7.7 Recorded Sales vs. Calculated Sales
Comparing recorded sales with price multiplied by quantity showed:

- 915 records had recorded sales higher than calculated sales.
- 885 records had recorded sales lower than calculated sales.
- No records had equal values.
- The average absolute percentage difference was approximately 4.07%.

The dataset does not establish the reasons behind these differences.

7.8 Potential Outlier Analysis
Using the IQR method separately for each currency, 20 potential outliers were identified.

| Currency | Potential Outliers |
|---|---:|
| GBP | 8 |
| AED | 5 |
| CAD | 3 |
| EUR | 2 |
| AUD | 1 |
| USD | 1 |
| SGD | 0 |

All identified potential outliers were above their respective upper IQR boundaries. These records are not necessarily errors and may require further investigation.

8. Key Takeaways

The analysis highlighted differences in investment product profitability, country performance, and marketing campaign results.

It also identified a significant number of loss-making transactions, differences between recorded and calculated sales, and 20 potential outliers.

These findings demonstrate how data analysis can help organizations better understand financial performance and identify areas requiring further investigation.

9. Power BI Dashboard

An interactive Power BI dashboard was developed across three report pages.

Page 1 – Financial Performance
- Total Sales, Total Profit, and Transaction Count.
- Profitability by investment product.
- Loss-making transaction counts and percentages.

Page 2 – Country & Marketing Performance
- Sales and average sales by country.
- Marketing campaign sales and transaction counts.

Page 3 – Transaction Analysis
- Price vs. Sales scatter plot.
- Quantity vs. Sales scatter plot.
- Recorded Sales vs. Calculated Sales comparison.
- Potential outliers by currency.

A currency slicer allows users to filter the report and analyze currencies and countries separately.

Dashboard Screenshots

Page 1 – Financial Performance

![Financial Performance Dashboard](Investment-company-analysis/Visualizations/01-Financial_Performance.png)

Page 2 - Country Marketing Performance 

![Country Marketing Performance Dashboard](Investment-company-analysis/Visualizations/02_Country_Marketing_Performances.png)

Page 3 - Transaction Analysis

![Transaction Analysis Dashboard](Investment-company-analysis/Visualizations/03_Transaction_Analysis.png)


10. Project Structure


Investment-company-analysis/
│
├── Data/
│   ├── Raw/
│   │   └── investment_company_transactions.csv
│   │
│   └── Processed/
│       └── cleaned_transactions.csv
│
├── Visualizations/
│
├── investment_analysis.py
├── Investment_Company_Dashboard.pbix
└── README.md

Adjust the filenames and folders above if your actual project structure is different.*

11. Conclusion

This project provided practical experience in data cleaning, exploratory analysis, identifying potential data-quality issues, and building interactive Power BI dashboards.

By combining Python, Pandas, and Power BI, I transformed raw transaction data into structured analysis and business insights.
