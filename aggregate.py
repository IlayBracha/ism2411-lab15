import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# Exercise 1: 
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