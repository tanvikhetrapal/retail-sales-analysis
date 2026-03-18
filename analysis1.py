import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("sales_data.csv")

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# Add Month column
df['Month'] = df['Date'].dt.month

# Sales by Category
category_sales = df.groupby('Category')['Sales'].sum()

# Monthly Sales
monthly_sales = df.groupby('Month')['Sales'].sum()

# Top Products
top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)

# 📊 GRAPH 1: Bar Chart (Category Sales)
category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()

# 📈 GRAPH 2: Line Chart (Monthly Sales)
monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# 🔥 GRAPH 3: Heatmap (Advanced but easy)
pivot = df.pivot_table(values='Sales', index='Month', columns='Category', aggfunc='sum')

sns.heatmap(pivot, annot=True, cmap='coolwarm')
plt.title("Sales Heatmap")
plt.show()