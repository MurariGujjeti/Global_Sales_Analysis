import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ── Load data ──────────────────────────────────────────
df = pd.read_csv("Global_Superstore(CSV).csv", encoding='latin1')
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Month'] = df['Order Date'].dt.to_period('M')

# ── Basic info ─────────────────────────────────────────
print(f"Dataset: {df.shape[0]} rows, {df.shape[1]} columns")
print(f"Missing values:\n{df.isnull().sum()[df.isnull().sum() > 0]}")

# ── KPIs ───────────────────────────────────────────────
total_sales   = df['Sales'].sum()
total_profit  = df['Profit'].sum()
profit_margin = (total_profit / total_sales) * 100

print(f"\nTotal Revenue  : ₹{total_sales:,.0f}")
print(f"Total Profit   : ₹{total_profit:,.0f}")
print(f"Profit Margin  : {profit_margin:.2f}%")

# ── Analysis ───────────────────────────────────────────
print("\nSales by Category:")
print(df.groupby('Category')['Sales'].sum().sort_values(ascending=False))

print("\nProfit by Region:")
print(df.groupby('Region')['Profit'].sum().sort_values(ascending=False))

print("\nLoss-making Sub-Categories:")
loss = df[df['Profit'] < 0]
print(loss.groupby('Sub-Category')['Profit'].sum().sort_values())

# ── Chart 1: Sales by Category ─────────────────────────
df.groupby('Category')['Sales'].sum().sort_values().plot(kind='barh', color='steelblue')
plt.title("Sales by Category")
plt.xlabel("Total Sales")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()

# ── Chart 2: Profit by Region ──────────────────────────
df.groupby('Region')['Profit'].sum().sort_values().plot(kind='barh', color='seagreen')
plt.title("Profit by Region")
plt.xlabel("Total Profit")
plt.tight_layout()
plt.savefig("profit_by_region.png")
plt.show()

# ── Chart 3: Sales vs Profit scatter ──────────────────
plt.figure(figsize=(8, 5))
plt.scatter(df['Sales'], df['Profit'], alpha=0.4, color='coral')
plt.axhline(0, color='red', linewidth=0.8, linestyle='--')
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.title("Sales vs Profit (below red line = loss)")
plt.tight_layout()
plt.savefig("sales_vs_profit.png")
plt.show()

# ── Chart 4: Monthly Sales Trend ──────────────────────
monthly = df.groupby('Month')['Sales'].sum()
monthly.plot(figsize=(10, 4), color='steelblue')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("monthly_trend.png")
plt.show()
