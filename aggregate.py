import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
# Q1: Revenue by region
# Which region generated the most revenue?

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)
print(region_revenue)

plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")

# The South region had the highest revenue at $605,454.95.
print(f"Top region: {region_revenue.iloc[0]['region']}, Revenue: ${region_revenue.iloc[0]['revenue']:,.2f}")

plt.close()
# Q2: Monthly revenue trend
# How did revenue change from month to month?

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()
print(monthly_revenue)

average = monthly_revenue["revenue"].mean()
peak = monthly_revenue["revenue"].max()
print((peak - average) / average * 100)
plt.plot(monthly_revenue["month"], monthly_revenue["revenue"], marker="o")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
# December had the highest revenue, 26.48% above the monthly average.

plt.close()
# Q3: Order size distribution
# How are order values distributed?

sns.histplot(df["revenue"], bins=20)
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png")
print("Mean:", df["revenue"].mean())
print("Median:", df["revenue"].median())
print(df.columns.tolist())
# The order size distribution is right-skewed, so the median better represents a typical order because unusually large orders pull the mean upward.

plt.close()
# Q4: Revenue by product category
# Which product category generated the most revenue?

category_revenue = df.groupby("product_category")["revenue"].sum().reset_index()
print(category_revenue)
plt.bar(category_revenue["product_category"], category_revenue["revenue"])
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
# Business question: Which product category brings in the most revenue?
# A bar chart makes it easy to compare revenue across categories.
# The Seaborn histogram has black outlines around the bars,
# while my original Matplotlib histogram did not.

# Exercise 6: Multiple aggregations
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "size")
).reset_index()
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)
print(region_summary)
# South had the most orders (1,465), while North had the highest
# average order value at approximately $454.00.

# Self-Assessment

# 1. My charts have titles and labeled axes, so I think a new
# viewer could understand the main findings. I could make the
# histogram clearer by using a title that mentions the right skew.

# 2. The South region generated the most revenue at $605,454.95.
# December had the highest monthly revenue at $199,684.11,
# which was 26.48% above the monthly average.
# The mean order value was $409.32, while the median was $144.99.
# The right-skewed distribution shows that larger orders pull
# the mean above the median.

# 3. I found creating the charts difficult, especially figuring
# out which code to use for each chart and how to label and save them.