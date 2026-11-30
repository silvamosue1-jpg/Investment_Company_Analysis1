import os
import pandas as pd
import matplotlib.pyplot as plt
print("Python is running this file from:")
print(os.path.abspath(__file__))

print("\nCurrent working directory:")
print(os.getcwd())

csv_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "Data",
    "Raw",
    "investment_company_transactions.csv"
)

print("\nLooking for CSV at:")
print(csv_path)

df = pd.read_csv(csv_path)

print("\nCSV loaded successfully!")
print(df.head())
print("Dataset shape:", df.shape)

print("Dataset dimensions:", df.shape)

print("\nColumn names")
print(df.columns.tolist())

print("\nMissing values per column:")
print(df.isna().sum())

print("\nExact duplicate rows:")
print(df.duplicated().sum())

print(df.info())

duplicates = df.duplicated().sum()
print("Number of Duplicates:", duplicates)

missing_values = df.isnull().sum()
print(missing_values.sort_values(ascending=False))

print(df.shape)

print("\nMissing-value percentages")
print((df.isna().mean() * 100). round(2).sort_values(ascending=False))


print(df.isna().sum()[df.isna().sum() > 0].sort_values(ascending=False))


missing_summary = pd.DataFrame({
    "missing_count": df.isna().sum(),
    "missing_percentage": (df.isna().mean() * 100).round(2),
    "non_missing_count": df.notna().sum()
})

print(
    missing_summary[missing_summary["missing_count"] > 0]
    .sort_values("missing_percentage", ascending=False)
)

print((df.isna().mean() * 100).round(2).sort_values(ascending=False))

no_value = df.isna().sum()
print("No values:", no_value)


missing_values_1 = df.isnull().sum()
print("NULLS:", missing_values_1)

dupli = df.duplicated().sum()
print("Copies:", dupli)

print(df.info())
print(df.head())
print(df.tail())
print(df.describe())

print(df.info())
print(df['customer_segment'].unique())

# segment_sales = (
#     df.groupby('customer_segment')['sales'].sum()
#     .sort_values(ascending=False)
#     .head(3)
# )
# print(segment_sales)
# segment_sales.plot(kind='bar')
# plt.title('Segment Sales')
# plt.xlabel('Customer Segment')
# plt.ylabel('Sales')
# plt.savefig('segment_sales.png')
# plt.show()

df = df.rename(columns={
    'investment_product': 'Product'
})

print(df.info())

print(df['Product'].nunique())
print(df['Product'].unique())

# product_sales = (
#     df.groupby('Product')['sales'].sum()
#     .sort_values(ascending=False)
#     .head(10)
# )
# print(product_sales)
# product_sales.plot(kind='bar')
# plt.title('Top 10 Product')
# plt.xlabel('Product')
# plt.ylabel('Sales')
# plt.savefig('product_sales.png')
# plt.show()

sales_products = (
    df.groupby('Product').agg(
        total_sales=('sales', 'sum'),
        highest_sales=('sales', 'max'),
        lowest_sales=('sales', 'min'),
        average_sales=('sales', 'mean')
    )
)
print(sales_products)

q1 = df[
    (df['transaction_date'] >= '2025-01-01') &
    (df['transaction_date'] <= '2025-04-01')
]
print(q1)

q2 = df[
    (df['transaction_date'] >= '2025-04-01') &
    (df['transaction_date'] <= '2025-07-01')
]
print(q2)

q3 = df[
    (df['transaction_date'] >= '2025-07-01') &
    (df['transaction_date'] <= '2025-10-01')
]
print(q3)

q4 = df[
    (df['transaction_date'] >= '2025-10-01') &
    (df['transaction_date'] <= '2026-01-01')
]
print(q4)

q1_2026 = df[
    (df['transaction_date'] >= '2026-01-01') &
    (df['transaction_date'] <= '2026-04-01')
]
print(q1)

q2_2026 = df[
    (df['transaction_date'] >= '2026-04-01') &
    (df['transaction_date'] <= '2026-07-01')
]
print(q2_2026)


print("\nMissing values per column:")
print(df.isna().sum())

print(df.info())

print("unused export field:")
print(df['unused_export_field'].value_counts(dropna=False).head(10))

print("\nInternal Notes:")
print(df['internal_notes'].value_counts(dropna=False).head(10))

df = df.drop(columns=['unused_export_field', 'internal_notes'])

print(df.info())


print(df.duplicated().sum())

df = df.drop_duplicates()

print(df.info())

print(df.duplicated().sum())

print("\nMissing values per column:")
print(df.isna().sum().sort_values(ascending=False))

print(df['marketing_campaign'].value_counts(dropna=False))

# print(df['marketing_campaign'].nunique())

print(df['country'].value_counts())
print(df['state'].value_counts())
print(df['city'].value_counts())
print(df['category'].value_counts())


df['category'] = df['category'].str.strip()
df['category'] = df['category'].str.title()

print(df['category'].value_counts())


print(df.info())
print(df['country'].value_counts())
print(df['country'].nunique())

df['state'] = df['state'].str.strip()
print(df['state'].value_counts())

df['investment_horizon'] = df['investment_horizon'].str.strip()
print(df['investment_horizon'].value_counts())

df['asset_class'] = df['asset_class'].str.strip()
df['asset_class'] = df['asset_class'].str.title()
print(df['asset_class'].value_counts())

# asset_class_sales = (
#     df.groupby('asset_class')['sales'].sum()
#     .sort_values(ascending=False)
# )
# print(asset_class_sales)
# asset_class_sales.plot(kind='bar')
# plt.title('Asset Class Sales')
# plt.xlabel('Asset Class')
# plt.ylabel('Sales')
# plt.savefig('asset_class_sales.png')
# plt.show()

df['risk_profile'] = df['risk_profile'].str.strip()


df['city'] = df['city'].str.strip()
df['city'] = df['city'].str.title()

print(df['city'].value_counts())

# city_sales = (
#     df.groupby('city')['sales'].sum()
#     .sort_values(ascending=False)
# )
# print(city_sales)
# city_sales.plot(kind='bar')
# plt.title('City Sales')
# plt.xlabel('City')
# plt.ylabel('Sales')
# plt.savefig('city_sales.png')
# plt.show()


df['transaction_status'] = df['transaction_status'].str.strip()
df['transaction_status'] = df['transaction_status'].str.title()
print(df['transaction_status'].value_counts())

df['customer_segment'] = df['customer_segment'].str.strip()
df['customer_segment'] = df['customer_segment'].str.title()
print(df['customer_segment'].value_counts())

# customer_segment_sales = (
#     df.groupby('customer_segment')['sales'].sum()
#     .sort_values(ascending=False)
# )
# print(customer_segment_sales)
# customer_segment_sales.plot(kind='bar')
# plt.title('Customer Segment Sales')
# plt.xlabel('Customer Segment')
# plt.ylabel('Sales')
# plt.savefig('customer_segment_sales.png')
# plt.show()

text_columns = ['city', 'state', 'Product', 'asset_class', 'investment_horizon',
                'risk_profile', 'sales_channel', 'transaction_status', 'customer_segment']
for column in text_columns:
    print(column)
    print(df[column].value_counts())

text_columns1 = ['city', 'state', 'Product', 'asset_class', 'investment_horizon',
                 'risk_profile', 'sales_channel', 'transaction_status', 'customer_segment']
for colum in text_columns1:
    print(colum)
    print(df[colum].str.strip().str.title())

print(df.info())

columns_text = ['record_source', 'temporary_flag', 'marketing_campaign']
# for col in coulmns_text:
#     print(col)
#     print(df[col].value_counts())

for col in columns_text:
    df[col] = df[col].str.strip().str.title()


df = df.rename(columns={
    'Name': 'Customer_Name'
})

print(df.info())


print(df.info())

df.columns = df.columns.str.capitalize()
print(df.info())


df.columns = df.columns.str.title()
print(df.info())

print(df['Transaction_Id'].duplicated(keep=False).sum())

duplicate_ids = df[df['Transaction_Id'].duplicated(keep=False)]
print(duplicate_ids.sort_values('Transaction_Id'))


# (df['Country'].duplicated(keep=False).sum())

# print(df.info())

# print(df['Customer_Name'].duplicated().sum())
# print(df['Customer_Name'].value_counts())
# print(df['Customer_Name'].nunique())
# print(df['Customer_Name'].unique())

columns_to_check = [
    'Transaction_Id',
    'Customer_Name',
    'Transaction_Date',
    'Price',
    'Quantity',
    'Profit',
    'Sales',
    'Currency'
]
print(duplicate_ids[columns_to_check].sort_values('Transaction_Id'))

# print(df.columns.to_list())

#

transaction_count = df['Transaction_Id'].value_counts()
print(transaction_count)
print(transaction_count.value_counts())

print(df[['Price', 'Quantity', 'Profit', 'Sales']].describe())

negative_profits = df[df['Profit'] < 0]
print(negative_profits)

# pd.set_option('display.max_rows', None)
# pd.set_option('display.max_columns', None)
# pd.set_option('display.width', None)

print(negative_profits
      [[
          'Customer_Name', 'Product', 'Category', 'Price', 'Quantity', 'Profit', 'Sales'
      ]])

print(negative_profits['Product'].value_counts())

print(df['Product'].str.strip().str.capitalize())


df['Product'] = df['Product'].str.strip().str.title()

negative_profits = (
    df.groupby('Product')['Profit'].agg(['count', 'sum', 'max', 'min', 'mean'])
).sort_values('sum')
print(negative_profits)

# Count all transaction per product
total_transactions = df.groupby('Product').size()

# Count negative-profit transactions per product
loss_transactions = negative_profits.groupby('Product').size()

# Calculate percentage  of loss making transactions
loss_percentage = (loss_transactions/total_transactions) * 100

# Summary Table
loss_analysis = pd.DataFrame({
    'Total_Transactions': total_transactions,
    'Loss_Transactions': loss_transactions,
    'Loss_Percentage': loss_percentage
})


# Sort hihgest to lowest percentage
loss_analysis = loss_analysis.sort_values('Loss_Percentage', ascending=False)

print(loss_analysis.round(2))


print(df['Product'].nunique())

# loss_analysis['Loss_Percentage'].plot(
#     kind='bar',
#     figsize=(10, 6),
#     title='Percentage of Loss-Making Transactions by Products'
# )
# plt.xlabel('Investment Product')
# plt.ylabel('Loss Percentage (%)')
# plt.xticks(rotation=45, ha='right')
# plt.tight_layout()
# plt.show()


sum_product = df.groupby('Product')['Profit'].agg([
    'sum', 'min', 'mean'
])
print(sum_product)
sum_product = sum_product.sort_values('sum', ascending=False)
print(sum_product.round(2))

print(df['Currency'].value_counts())

# Filter transactions using EUR
eur_df = df[df['Currency'] == 'EUR']

# Calculate Profitability by products
eur_profit = eur_df.groupby('Product')['Profit'].agg(['sum', 'count', 'mean'])

# Sort hihgest to lowest total profit
eur_profit = eur_profit.sort_values('sum', ascending=False)

print(eur_profit.round(2))

print(eur_profit.sort_values('mean', ascending=False).round(2))


lijst = [
    'Country',
    'State',
    'City',
    'Category'
]
for l in lijst:
    print(l)
    print(df[l].value_counts())

# Filter transactions using USD
usd_df = df[df['Currency'] == 'USD']

# Calculate Profitability by products
usd_profit = usd_df.groupby('Product')['Profit'].agg(['sum', 'count', 'mean'])

# Sort hihgest to lowest total profit
usd_profit = usd_profit.sort_values('sum', ascending=False)

print(usd_profit.round(2))


# Filter transactions by products
aud_df = df[df['Currency'] == 'EUR']

# Calculate sales by products
eur_sales = df.groupby('Product')['Sales'].agg(['sum', 'count', 'mean'])

# Sort Highest to lowest total profit
eur_sales = eur_sales.sort_values('sum', ascending=False)
print(eur_sales.round(2))


# sales_country = (
#     df.groupby('Country')['Sales'].sum()
#     .sort_values(ascending=False)
# )
# print(sales_country)
# sales_country.plot(kind='bar')
# plt.title('Sales per Country')
# plt.xlabel('Country')
# plt.ylabel('Sales')
# plt.savefig('sales_country.png')
# plt.xticks(rotation=45, ha='right')
# plt.tight_layout()
# plt.show()


# city_sales = (
#     df.groupby('City')['Sales'].sum()
#     .sort_values(ascending=False)
# )
# print(city_sales)
# city_sales.plot(kind='bar')
# plt.title('Sales per City')
# plt.xlabel('City')
# plt.ylabel('Sales')
# plt.savefig('city_sales.png')
# plt.xticks(rotation=45, ha='right')
# plt.tight_layout()
# plt.show()


# eur_df1 = df[df['Currency'] == 'EUR']

# eur_sales1 = df.groupby('City')['Sales'].agg(['sum', 'count', 'mean'])

# eur_sales1 = eur_sales1.sort_values('sum', ascending=False)

# print(eur_sales1.round(2))

# aud1_df = df[df['Currency'] == 'AUD']

# aud1_df = df.groupby('Country')['Sales'].agg(['sum', 'count', 'mean'])

# aud1_df = aud1_df.sort_values('mean', ascending=False)

# print(aud1_df.round(2))

country_analysis = df.groupby('Country').agg(
    transaction_count=('Sales', 'count'),
    Average_price=('Price', 'mean'),
    Average_sales=('Sales', 'mean'),
    Total_sales=('Sales', 'count'),
)
country_analysis = country_analysis.sort_values(
    'Average_sales', ascending=False)

print(country_analysis.round(2))

quantity_country = (
    df.groupby('Country')['Quantity'].agg([
        'sum', 'count', 'mean']
    )
)
quantity_country = quantity_country.sort_values('mean', ascending=False)
print(quantity_country)


country_df = df[df['Country'] == 'Belgium']

belgium_sales = country_df.groupby(
    'Country')['Sales'].agg(['sum', 'count', 'mean'])
belgium_sales = belgium_sales.sort_values('mean', ascending=False)
belgium_sales = country_df.groupby(
    'Product')['Sales'].agg(['sum', 'count', 'mean'])
belgium_sales = belgium_sales.sort_values('mean', ascending=False)
print(belgium_sales.round(2))


eur_df = df[df['Currency'] == 'EUR']

# Calculate Profitability by products
eur_profit = eur_df.groupby('Product')['Profit'].agg(['sum', 'count', 'mean'])

# Sort hihgest to lowest total profit
eur_profit = eur_profit.sort_values('sum', ascending=False)

print(eur_profit.round(2))

print(eur_profit.sort_values('mean', ascending=False).round(2))

print(df['Product'].value_counts())

print(df.info())


# eur1_df = df[df['Currency'] == 'USD']
print(df['Currency'].unique())

usd1_df = df[df['Currency'] == 'USD']

usd_sales = usd1_df.groupby('Country')['Sales'].agg(['sum', 'count', 'mean'])

usd_sales = usd_sales.sort_values('sum', ascending=False)

print(usd_sales.round(2))


country1_df = df[df['Country'] == 'Netherlands']
currency_df = df[df['Currency'] == 'EUR']

netherlands_sales = country1_df.groupby(
    'Country')['Sales'].agg(['sum', 'mean', 'count'])
netherlands_sales = country1_df.groupby(
    'Product')['Sales'].agg(['sum', 'mean', 'count'])

netherlands_sales = netherlands_sales.sort_values('sum', ascending=False)
print(netherlands_sales.round(2))

euro_df = df[df['Currency'] == 'USD']

city_sales = euro_df.groupby('Product')['Sales'].agg(['sum', 'count', 'mean'])
city_sales = city_sales.sort_values('sum', ascending=False)
print(city_sales.round(2))

df = df.drop_duplicates()

# category_sales = (
#     df.groupby('Category')['Sales'].sum()
#     .sort_values(ascending=False)
# )
# print(category_sales)
# category_sales.plot(kind='bar')
# plt.title('Category Sales')
# plt.xlabel('Category')
# plt.ylabel('Sales')
# plt.savefig('category_sales.png')
# plt.xticks(rotation=45, ha='right')
# plt.tight_layout()
# plt.show()

print(df.info())

# print(df['Marketing_Campaign'].unique())
# print(df['Marketing_Campaign'].nunique())

# marketing_campaign_sales = (
#     df.groupby('Marketing_Campaign')['Sales'].sum()
#     .sort_values(ascending=False)
# )
# print(marketing_campaign_sales)
# marketing_campaign_sales.plot(kind='bar')
# plt.title('Marketing Campaign Sales')
# plt.xlabel('Marketing Campaign')
# plt.ylabel('Sales')
# plt.savefig('marketing_campaign_sales.png')
# plt.xticks(rotation=45, ha='right')
# plt.tight_layout()
# plt.show()


# europesales_df = df[df['Currency'] == 'EUR']
# countrysales_df = df[df['Country'] == 'Belgium']

# belgiumsales1 = countrysales_df.groupby(
#     'Country')['Sales'].agg(['sum', 'mean', 'count'])
# belgiumsales1 = countrysales_df.groupby(
#     'Product')['Sales'].agg(['sum', 'mean', 'count'])
# belgiumsales1 = belgiumsales1.sort_values('mean', ascending=False)
# print(belgiumsales1.round(2))


country = df[df['Country'] == 'Belgium']
print(df[df['Product'] == 'Agriculture Futures Strategy'])


country_currency_df = df
[df['Currency'] == 'EUR']

# market_campagin_sales1 = (
#     df.groupby('Market_Campaign')['Sales'].sum()
#     .sort_values(ascending=False)
# )
# print(market_campagin_sales1)
# market_campagin_sales1.plot(kind='bar')
# plt.title('Campaign Market Sales')
# plt.xlabel('Campaign Market 2')
# plt.ylabel('Sales')
# plt.savefig('market_campaign_sales1.png')
# plt.xticks(rotation=45, ha='right')
# plt.tight_layout()
# plt.show()

print(df['Country'].unique())
print(df['Currency'].unique())

aus_df = df[
    (df['Currency'] == 'AED') &
    (df['Country'] == 'Australia')
]

australia_sales = (
    aus_df.groupby('Country')['Sales'].sum()
    .sort_values(ascending=False)
)
print(australia_sales)


sgd_df = df[
    (df['Country'] == 'Singapore') &
    (df['Currency'] == 'SGD')
]
singapore_sales = (
    sgd_df.groupby('Country')['Sales'].sum()
    .sort_values(ascending=False)
)
print(singapore_sales)

sales_df = df[df['Currency'] == 'AUD']

sales = (
    sales_df.groupby('Country')['Sales'].sum()
    .sort_values(ascending=False)
)
print(sales)

cur_df = df[
    (df['Country'] == 'United Kingdom') &
    (df['Currency'] == 'AED')
]
product_sales = (
    cur_df.groupby('Product')['Sales'].sum()
    .sort_values(ascending=False)
)
print(product_sales)

eau_df = df[df['Currency'] == 'EUR']
sales = (
    eau_df.groupby('Country')['Sales'].sum()
    .sort_values(ascending=False)
)
print(sales)

curr_df = df[df['Currency'] == 'EUR']

# campaign_analysis = (
#     curr_df.groupby('Marketing_Campaign')['Sales'].sum()
#     .sort_values(ascending=False)
# )
# print(campaign_analysis)

# market_campaign = (
#     curr_df.groupby('Marketing_Campaign')['Transaction_Id'].count()
#     .sort_values(ascending=False)
# )
# print(market_campaign)

# market_analysis = (
#     curr_df.groupby('Marketing_Campaign')['Sales'].mean()
#     .sort_values(ascending=False)
# )
# print(market_analysis)

campaign_analysis = curr_df.groupby('Marketing_Campaign').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Count=('Transaction_Id', 'count'),
    Average_Sales=('Sales', 'mean')
)
campaign_analysis = campaign_analysis.sort_values(
    'Total_Sales', ascending=False)
print(campaign_analysis)


curusd_df = df[df['Currency'] == 'USD']

countries_analysis = curusd_df.groupby('Country').agg(
    Total_Sales=('Sales', 'sum'),
    Transaction_Count=('Transaction_Id', 'count'),
    Average_Sales=('Sales', 'mean')
)
countries_analysis = countries_analysis.sort_values(
    'Total_Sales', ascending=False)
print(countries_analysis)


waarde_df = df[
    (df['Currency'] == 'EUR') &
    (df['Country'] == 'Belgium')
]
product_analysis = waarde_df.groupby('Product').agg(
    Highest_Sales=('Sales', 'sum'),
    Transaction_Total=('Transaction_Id', 'count'),
    Average_Sales=('Sales', 'mean')
)
product_analysis = product_analysis.sort_values(
    'Highest_Sales', ascending=False)
print(product_analysis)

print(df.info())
print(df['Customer_Segment'].unique())


valeur_df = df[
    (df['Currency'] == 'USD') &
    (df['Country'] == 'United States')
    # (df['Country'] == 'Belgium')
]
segment_analysis = valeur_df.groupby('Customer_Segment').agg(
    Total_Rev=('Sales', 'sum'),
    Transaction_Total=('Transaction_Id', 'count'),
    Average_Sales=('Sales', 'mean')
)
segment_analysis = segment_analysis.sort_values('Total_Rev', ascending=False)
print(segment_analysis)

print(df['Asset_Class'].unique())

valuta_df = df[df['Currency'] == 'AED']

asset_analysis = valuta_df.groupby('Asset_Class').agg(
    Total_Sales=('Sales', 'sum'),
    Transaction_Number=('Transaction_Id', 'count'),
    Average_Sales=('Sales', 'mean')
)
asset_analysis = asset_analysis.sort_values('Total_Sales', ascending=False)
print(asset_analysis)

price_quantity_sales = df[['Price', 'Quantity', 'Sales']]

correlation = price_quantity_sales.corr()
print(correlation)

# eur1_df = df[df['Currency'] == 'EUR']
# price_quantity_sales1 = eur1_df[['Price', 'Quantity', 'Sales']]
# correlation1 = price_quantity_sales1.corr()
# print(correlation1)
# plt.scatter(eur1_df['Price'], eur1_df['Sales'])
# plt.title('Relationship between Price and Sales')
# plt.ylabel('Price (€)')
# plt.xlabel('Sales (€)')
# plt.tight_layout()
# plt.show()

# plt.scatter(eur1_df['Quantity'], eur1_df['Sales'])
# plt.title('Relationship between Quantity and Sales')
# plt.ylabel('Quantity')
# plt.xlabel('Sales (€)')
# plt.tight_layout()
# plt.show()

df['Calculated_Sales'] = df['Quantity'] * df['Price']

print(df[['Price', 'Quantity', 'Sales', 'Calculated_Sales']].head(10))

df['Sales_difference'] = df['Sales'] - df['Calculated_Sales']

df['Difference_percentage'] = (
    df['Sales_difference'] / df['Calculated_Sales']) * 100

print(df[[
    'Price',
    'Quantity',
    'Sales',
    'Calculated_Sales',
    'Sales_difference',
    'Difference_percentage'
]].head(15))

print(df['Difference_percentage'].describe().round(2))

print(df['Sales_difference'].apply(
    lambda x: 'Positive' if x > 0 else 'Negative' if x < 0 else 'Zero'
).value_counts())

print(df.nlargest(5, 'Difference_percentage')
      [['Price', 'Quantity', 'Sales', 'Sales_difference', 'Calculated_Sales', 'Difference_percentage']])

print(df.nsmallest(5, 'Difference_percentage')
      [['Price', 'Quantity', 'Sales', 'Sales_difference', 'Calculated_Sales', 'Difference_percentage']])

pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)

print(df['Difference_percentage'].describe().round(2))

print(df['Sales_difference'].apply(
    lambda x: 'Positive' if x > 0 else 'Negative' if x < 0 else 'Zero'
).value_counts())

print(df.nlargest(5, 'Difference_percentage')
      [['Price', 'Quantity', 'Sales', 'Sales_difference', 'Calculated_Sales', 'Difference_percentage']])

print(df.nsmallest(5, 'Difference_percentage')
      [['Price', 'Quantity', 'Sales', 'Sales_difference', 'Calculated_Sales', 'Difference_percentage']])

print(df['Difference_percentage'].describe().round(2))

print((df['Difference_percentage'] > 0).sum())
print((df['Difference_percentage'] == 0).sum())
print((df['Difference_percentage'] < 0).sum())

difference_by_products = df.groupby('Product')['Difference_percentage'].agg([
    'mean', 'max', 'min', 'count'])
print(difference_by_products.sort_values('mean').round(2))

print(df['Difference_percentage'].round(0).sort_values().sort_index())

difference_counts = (
    df['Difference_percentage']
    .round(0)
    .value_counts()
    .sort_index()
)

print(difference_counts.to_string())

print(df['Difference_percentage'].abs().mean().round(2))

# print(df['Sales'].apply(
#     lambda x: 'positive' if x > 0 else 'Negative' if x < 0 else 'Zero'
# ).value_counts())

# print(df['Sales_difference'].apply(
#     lambda x: 'Positive' if x > 0 else 'Negative' if x < 0 else 'Zero'
# ).value_counts())

print(df['Sales'].describe())


currencies = df['Currency'].dropna().unique()
for currency in currencies:
    currency1_df = df[df['Currency'] == currency]
    print(f"\nCurrency: {currency}")
    print(currency1_df['Sales'].describe())

for currency in currencies:
    currency1_df = df[df['Currency'] == currency]

    q1 = currency1_df['Sales'].quantile(0.25)
    q3 = currency1_df['Sales'].quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    print(f"\nCurrency: {currency}")
    print(f"Lower Bound: {lower_bound:.2f}")
    print(f"Upper Bound: {upper_bound:.2f}")

for currency in currencies:
    currency1_df = df[df['Currency'] == currency]
    q1 = currency1_df['Sales'].quantile(0.25)
    q3 = currency1_df['Sales'].quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    sales_outliers = currency1_df[
        (currency1_df['Sales'] < lower_bound) &
        (currency1_df['Sales'] > upper_bound)
    ]

    print(f"\nCurrency: {currency}")
    print(f"Lower Bound: {lower_bound:.2f}")
    print(f"Upper Bound: {upper_bound:.2f}")

for currency in currencies:
    currency1_df = df[df["Currency"] == currency]

    q1 = currency1_df["Sales"].quantile(0.25)
    q3 = currency1_df["Sales"].quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    sales_outliers = currency1_df[
        (currency1_df["Sales"] < lower_bound) &
        (currency1_df["Sales"] > upper_bound)
    ]
    print(f"\nCurrency: {currency}")
    print(f"Potential Outliers: {len(sales_outliers)}")

print(df.info())
print(df.describe())
print(df.duplicated().sum())


cleaned_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "Data", "Processed", "cleaned_transactions.csv"
)

df.to_csv(cleaned_path, index=False)

cleaned_df = pd.read_csv(cleaned_path)
print(cleaned_path)
print(cleaned_df.shape)
print(cleaned_df.columns.to_list())
print(cleaned_df.head(5).to_string())
# print(cleaned_df.isnull().sum().sum())

print(cleaned_df.isnull().sum()[cleaned_df.isnull().sum() > 0])

print(cleaned_df[['Gender', 'Risk_Profile', 'Advisor_Name',
      'Marketing_Campaign']].isnull().sum())

# missing_val = [
#     'Gender', 'Risk_Profile','Advisor_Name','Marketing_Campaign'
# ]
# for mis in missing_val:
#     df[mis] = df[mis].fillna('Unknown')


curcur_df = df[df['Currency'] == "AUD"]
profit_sales = curcur_df.groupby('Country')['Sales'].mean()
profit_sales = profit_sales.sort_values(ascending=False)
print(profit_sales.round(2))

for metric in ['Total_Sales', 'Average_Sales', 'Total_Count']:
    print(f"\nHighest {metric}")
    print(campaign_analysis[metric].idxmax())
    print(campaign_analysis[metric].max())

# sles_df = df[
#     (df["Currency"] == "EUR") &
#     (df["Country"] == "Belgium")
# ]
# sles_analysis = sles_df.groupby('Marketing_Campaign')["Transaction_Id"].count()
# sles_analysis = sles_analysis.sort_values(ascending=False)
# print(sles_analysis.round(2))


# for currency in currencies:
#     currency1_df = df[df["Currency"] == currency]

#     q1 = currency1_df["Sales"].quantile(0.25)
#     q3 = currency1_df["Sales"].quantile(0.75)

#     iqr = q3 - q1

#     lower_bound = q1 - (1.5 * iqr)
#     upper_bound = q3 + (1.5 * iqr)

#     sales_outliers = currency1_df[
#         (currency1_df["Sales"] < lower_bound) |
#         (currency1_df["Sales"] > upper_bound)
#     ]

#     print(f"\nCurrency: {currency}")
#     # print(f"Lower Bound: {lower_bound:.2f}")
#     # print(f"Upper Bound: {upper_bound:.2f}")
#     print(f"\nPotential Outliers: {len(sales_outliers)}")
for currency in currencies:
    currency1_df = df[df['Currency'] == currency]

    q1 = currency1_df["Sales"].quantile(0.25)
    q3 = currency1_df["Sales"].quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    sales_outliers = currency1_df[
        (currency1_df['Sales'] < lower_bound) &
        (currency1_df['Sales'] > upper_bound)
    ]

    print(f"\nCurrency: {currency}")
    # print(f"Lower Bound: {lower_bound:.2f}")
    # print(f"Upper Bound: {upper_bound:.2f}")
    print(f"\nPotential Outliers: {len(sales_outliers)}")

for currency in currencies:
    currency1_df = df[df["Currency"] == currency]

    q1 = currency1_df["Sales"].quantile(0.25)
    q3 = currency1_df["Sales"].quantile(0.75)

    iqr = q3 - q1

    lower_bound1 = q1 - (1.5 * iqr)
    upper_bound1 = q3 + (1.5 * iqr)

    sales_outliers1 = currency1_df[
        (currency1_df["Sales"] < lower_bound1) |
        (currency1_df["Sales"] > upper_bound1)
    ]
    print(f"\nCurrency: {currency}")
    print(f"Potential Outliers: {len(sales_outliers1)}")

print(sales_outliers1[
    ['Transaction_Id', 'Sales', 'Currency']
])


outliers_list = []

for currency in currencies:
    currency1_df = df[df['Currency'] == currency]

    q1 = currency1_df['Sales'].quantile(0.25)
    q3 = currency1_df['Sales'].quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    sales_outliers = currency1_df[
        (currency1_df["Sales"] < lower_bound) |
        (currency1_df["Sales"] > upper_bound)
    ]

    outliers_list.append(sales_outliers)

all_outliers = pd.concat(outliers_list)

print(all_outliers[['Transaction_Id', 'Sales', 'Currency']])

print(all_outliers['Sales'].describe().round(2))


print(df.describe())
print(df.info())
print(df.shape)

print(df["Transaction_Id"].shape)

print(df['Gender'].unique())
print(df['Gender'].value_counts())
print(df['Investment_Horizon'].value_counts())


# currency_sales = (
#     df.groupby("Currency")["Sales"].sum()
#     .sort_values(ascending=False)
# )
# print(currency_sales.round(2))

print(df['Marketing_Campaign'].nunique())
print(df['Marketing_Campaign'].unique())

trans_count = (df.groupby('Country')['Transaction_Id'].count()
               .sort_values(ascending=False))
print(trans_count)

# outliers_list2 = []

# for currency in currencies:
#     currency1_df = df[df['Currency'] == currency]

#     q1 = currency1_df['Sales'].quantile(0.25)
#     q3 = currency1_df['Sales'].quantile(0.75)

#     iqr = q3 - q1

#     lower_bound = q1 - (1.5 * iqr)
#     upper_bound = q3 + (1.5 * iqr)

#     sales_outliers2 = currency1_df[
#         (currency1_df['Sales'] < lower_bound) |
#         (currency1_df['Sales'] > upper_bound)
#     ]
#     outliers_list2.append(sales_outliers2)
# all_outliers1 = pd.concat(outliers_list2)
# print(all_outliers1[['Transaction_Id', 'Sales', 'Currency']])


# outliers_list = []

# for currency in currencies:
#     currency1_df = df[df['Currency'] == currency]

#     q1 = currency1_df['Sales'].quantile(0.25)
#     q3 = currency1_df['Sales'].quantile(0.75)

#     iqr = q3 - q1

#     lower_bound = q1 - (1.5 * iqr)
#     upper_bound = q3 + (1.5 * iqr)

#     sales_outliers = currency1_df[
#         (currency1_df["Sales"] < lower_bound) |
#         (currency1_df["Sales"] > upper_bound)
#     ]

#     outliers_list.append(sales_outliers)

# all_outliers = pd.concat(outliers_list)

# print(all_outliers[['Transaction_Id', 'Sales', 'Currency']])


df['Sales_Outlier'] = 0

for currency in currencies:
    currency1_df = df[df['Currency'] == currency]

    q1 = currency1_df['Sales'].quantile(0.25)
    q3 = currency1_df['Sales'].quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    df.loc[
        (df['Currency'] == currency) &
        (
            (df['Sales'] < lower_bound) |
            (df['Sales'] > upper_bound)
        ),
        'Sales_Outlier'
    ] = 1
print(df['Sales_Outlier'].value_counts())

outlier_df = df[df['Sales_Outlier'] == 1]
print(outlier_df[['Transaction_Id', 'Sales', 'Currency', 'Sales_Outlier']])
print(outlier_df.shape)
print(df['Sales_Outlier'].value_counts())


# print(os.getcwd())

# df.to_csv(
#     '/Users/ritchyjeanbaptiste/Documents/Python 2026/Investment-company-analysis/Data/Processed/cleaned_transactions.csv',
#     index=False
# )


# print(df.shape)


# land_sales_market_df = df[df['Currency'] == 'USD']
# market_campaign_usd = land_sales_market_df.groupby('Marketing_Campaign')[
#     'Sales'].sum()
# market_campaign_usd = market_campaign_usd.sort_values(ascending=False)
# print(market_campaign_usd)


# land_sales_market1_df = df[
#     (df['Currency'] == 'USD') &
#     (df['Country'] == 'United States')
# ]
# market_campaign_usd1 = land_sales_market1_df.groupby('Marketing_Campaign').agg(
#     Average_Transactions1_Sales=('Sales', 'mean'),
#     Total_Transactions1=('Transaction_Id', 'count'),
#     Total_Sales1=('Sales', 'sum')
# )
# market_campaign_usd1 = market_campaign_usd1.sort_values(
#     "Total_Sales1", ascending=False)
# print(market_campaign_usd1)


# price_currency_df = df[df['Currency'] == 'USD']
# price_quantity_sales1 = price_currency_df[['Price', 'Quantity', 'Sales']]

# correlation1 = price_quantity_sales1.corr()
# print(correlation1)


# corra_df = df[df['Currency'] == 'AED']
# cor_sales = corra_df[['Price', 'Sales', 'Quantity']]
# correlation2 = cor_sales.corr()
# print(correlation2)
