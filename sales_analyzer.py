import csv
from collections import defaultdict
from typing import DefaultDict

INPUT_FILE = "sales_data.csv"
REPORT_FILE = "sales_report.txt"
SUMMARY_FILE = "product_summary.csv"

total_revenue = 0.0
product_revenue: DefaultDict[str, float] = defaultdict(float)
product_quantity: DefaultDict[str, int] = defaultdict(int)
daily_revenue: DefaultDict[str, float] = defaultdict(float)

# Read sales data
with open(INPUT_FILE, newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        date = row["date"]
        product = row["product"]
        quantity = int(row["quantity"])
        price = float(row["price"])

        revenue = quantity * price

        total_revenue += revenue
        product_revenue[product] += revenue
        product_quantity[product] += quantity
        daily_revenue[date] += revenue

# Determine highest revenue day
if daily_revenue:
    best_day, best_day_revenue = max(daily_revenue.items(), key=lambda kv: kv[1])
else:
    best_day, best_day_revenue = "", 0.0

# Write text report
with open(REPORT_FILE, "w", encoding="utf-8") as report:
    report.write("Sales Report\n")
    report.write("=" * 40 + "\n\n")

    report.write(f"Total Revenue: ${total_revenue:.2f}\n\n")

    report.write("Revenue Per Product:\n")
    for product in sorted(product_revenue):
        report.write(f"  {product}: ${product_revenue[product]:.2f}\n")

    report.write("\nTotal Quantity Sold Per Product:\n")
    for product in sorted(product_quantity):
        report.write(f"  {product}: {product_quantity[product]}\n")

    report.write("\nHighest Revenue Day:\n")
    report.write(f" {best_day}: ${best_day_revenue:.2f}\n")

# Write summary CSV
with open(SUMMARY_FILE, "w", newline="", encoding="utf-8") as outfile:
    writer = csv.writer(outfile)
    writer.writerow(["Product", "total_quantity", "total_revenue"])

    for product in sorted(product_quantity):
        writer.writerow([
            product,
            product_quantity[product],
            f"{product_revenue[product]:.2f}"
        ])

print("Analysis complete.")
print(f"Report written to {REPORT_FILE}")
print(f"Summary written to {SUMMARY_FILE}")
