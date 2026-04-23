import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/market_data.csv")

# Basic Info
print("\n📊 Dataset Overview")
print(df.head())

# -------------------------------
# 1. Demand Trend Over Time
# -------------------------------
plt.figure()
for industry in df["Industry"].unique():
    subset = df[df["Industry"] == industry]
    plt.plot(subset["Month"], subset["Demand"], label=industry)

plt.title("Demand Trend by Industry")
plt.xlabel("Month")
plt.ylabel("Demand")
plt.legend()
plt.show()

# -------------------------------
# 2. Revenue vs Profit
# -------------------------------
plt.figure()
plt.scatter(df["Revenue"], df["Profit"])
plt.title("Revenue vs Profit")
plt.xlabel("Revenue")
plt.ylabel("Profit")
plt.show()

# -------------------------------
# 3. Marketing Spend vs Profit
# -------------------------------
plt.figure()
plt.scatter(df["Marketing_Spend"], df["Profit"])
plt.title("Marketing Spend vs Profit (ROI)")
plt.xlabel("Marketing Spend")
plt.ylabel("Profit")
plt.show()

# -------------------------------
# 4. Price vs Demand
# -------------------------------
plt.figure()
plt.scatter(df["Price"], df["Demand"])
plt.title("Price vs Demand (Elasticity)")
plt.xlabel("Price")
plt.ylabel("Demand")
plt.show()

# -------------------------------
# 5. Conversion Rate Distribution
# -------------------------------
plt.figure()
plt.hist(df["Conversion_Rate"], bins=10)
plt.title("Conversion Rate Distribution")
plt.xlabel("Conversion Rate")
plt.ylabel("Frequency")
plt.show()

# -------------------------------
# 6. Industry-wise Profit
# -------------------------------
industry_profit = df.groupby("Industry")["Profit"].mean()

plt.figure()
industry_profit.plot(kind="bar")
plt.title("Average Profit by Industry")
plt.xlabel("Industry")
plt.ylabel("Profit")
plt.show()

# -------------------------------
# 7. Seasonality Impact
# -------------------------------
season_profit = df.groupby("Season")["Profit"].mean()

plt.figure()
season_profit.plot(kind="bar")
plt.title("Profit by Season")
plt.xlabel("Season")
plt.ylabel("Profit")
plt.show()

# -------------------------------
# 8. Economic Index vs Demand
# -------------------------------
plt.figure()
plt.scatter(df["Economic_Index"], df["Demand"])
plt.title("Economic Index vs Demand")
plt.xlabel("Economic Index")
plt.ylabel("Demand")
plt.show()

# -------------------------------
# 9. Top Customer Segments
# -------------------------------
segment_profit = df.groupby("Customer_Segment")["Profit"].mean().sort_values()

plt.figure()
segment_profit.plot(kind="barh")
plt.title("Profit by Customer Segment")
plt.xlabel("Profit")
plt.ylabel("Segment")
plt.show()

# -------------------------------
# 10. Key Insights Print
# -------------------------------
print("\n🧠 Key Insights:")

print("✔ Highest Profit Industry:",
      df.groupby("Industry")["Profit"].mean().idxmax())

print("✔ Best Customer Segment:",
      df.groupby("Customer_Segment")["Profit"].mean().idxmax())

print("✔ Peak Demand Month:",
      df.groupby("Month")["Demand"].mean().idxmax())

print("✔ Avg Conversion Rate:",
      round(df["Conversion_Rate"].mean(), 2))