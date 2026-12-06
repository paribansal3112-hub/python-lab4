import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Read number of records
n = int(input("Enter number of records: "))

# Step 2: Create empty list
data = []

# Step 3: Read sales records
for i in range(n):
    product, category, quantity, price = input().split()

    quantity = int(quantity)
    price = float(price)

    revenue = quantity * price

    data.append([
        product, category, quantity, price, revenue
    ])

# Step 4: Create DataFrame
df = pd.DataFrame(data, columns=[
    "Product", "Category", "Quantity",
    "Unit Price", "Revenue"
])

# Step 5: Display total revenue
total_revenue = df["Revenue"].sum()

print(f"Total Revenue: {total_revenue:.2f}")

# Step 6: Group by product
product_revenue = df.groupby("Product")["Revenue"].sum()

# Step 7: Find highest revenue product
highest_product = sorted(
    product_revenue.index,
    key=lambda x: (-product_revenue[x], x)
)[0]

highest_value = product_revenue[highest_product]

print(
    f"Highest Revenue Product: {highest_product} "
    f"({highest_value:.2f})"
)

# Step 8: Category-wise revenue
category_revenue = df.groupby("Category")["Revenue"].sum().sort_index()

print("Category-wise Revenue:")

for category, revenue in category_revenue.items():
    print(f"{category}: {revenue:.2f}")

# Step 9: Save category report
category_revenue.reset_index().to_csv(
    "category_report.csv", index=False
)

# Step 10: Create Seaborn bar chart
plt.figure(figsize=(8, 5))

sns.barplot(
    x=category_revenue.index,
    y=category_revenue.values
)

plt.title("Category Wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("category_sales.png")
plt.close()

print("Category report saved successfully")
print("Chart saved successfully")