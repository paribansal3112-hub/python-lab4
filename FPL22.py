import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Read number of records
n = int(input())

# Step 2: Read sales data
labels = []
sales = []

for i in range(n):
    label, value = input().split()
    labels.append(label)
    sales.append(float(value))

# Step 3: Create DataFrame
df = pd.DataFrame({
    "label": labels,
    "sales": sales
})

# Step 4: Calculate total sales
total_sales = df["sales"].sum()

# Step 5: Find highest sales
max_index = df["sales"].idxmax()
highest_label = df.loc[max_index, "label"]
highest_sales = df.loc[max_index, "sales"]

# Step 6: Display results
print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales: {highest_label} ({highest_sales:.2f})")

# Step 7: Create Matplotlib line chart
plt.figure(figsize=(8, 5))
plt.plot(labels, sales, marker='o')
plt.title("Sales Line Chart")
plt.xlabel("Labels")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Step 8: Create Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(x=list(range(n)), y=sales)
plt.xticks(list(range(n)), labels)
plt.title("Sales Bar Chart")
plt.xlabel("Labels")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

# Step 9: Display success message
print("Charts saved successfully")