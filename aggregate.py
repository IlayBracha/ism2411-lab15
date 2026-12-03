# Self Assessment 1:
# I think all four charts are easy to understand
# because they have clear titles and labels.

# Self Assesment 2:
# South had a total revenue of $605,454.95,
# which was 28.61% above the average regional revenue.

# December had a total revenue of $199,684.11,
# which was 26.48% above the monthly average.

# The median order size was $144.99, while the mean
# was $409.32, which is almost three times the median.

# Self Assesment 3:
# Understanding the difference between Matplotlib
# and Seaborn was a little difficult at first,
# but now I understand how to use both.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# Exercise 1: 
# Business question: Which region had the highest total revenue?
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

print(region_revenue)

plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
# The South region had the highest revenue with $605,454.95.

# Exercise 2: 
# Business question: How does revenue change throughout the year?
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

print(monthly_revenue)

average = monthly_revenue["revenue"].mean()
peak = monthly_revenue["revenue"].max()
percentage = (peak - average) / average * 100

print("Average monthly revenue:", average)
print("Peak revenue:", peak)
print("Percentage above average:", round(percentage, 2))

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue["month"], monthly_revenue["revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()
# December had the highest revenue with $199,684.11,
# which was 26.48% above the monthly average.

# Exercise 3: 
# Business question: What is the typical order size?
print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())

plt.figure(figsize=(10, 5))
sns.histplot(data=df, x="revenue", bins=20, color="steelblue", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()
# The distribution is right skewed, so I think the median
# is better because large orders increase the mean.
# Exercise 5:
# The graphs look almost the same, but with Seaborn
# I can use the DataFrame and the column name separately.

# Exercise 4: 
# Business question: Which product category generates the most revenue?
# I chose a bar chart because it is easy to compare categories.

category_revenue = df.groupby("product_category")["revenue"].sum().reset_index()
category_revenue = category_revenue.sort_values("revenue", ascending=False)

print(category_revenue)

plt.figure(figsize=(10, 5))
plt.bar(category_revenue["product_category"], category_revenue["revenue"], color="green")
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()
# Electronics had the highest revenue with $622,376.87

# Exercise 6: 
region_summary = df.groupby("region").agg({
    "revenue": "sum",
    "order_id": "count"
}).reset_index()

region_summary["average_order_value"] = region_summary["revenue"] / region_summary["order_id"]

print(region_summary)
# South had the most orders with 1,465 orders.
# North had the highest average order value with $454.00
