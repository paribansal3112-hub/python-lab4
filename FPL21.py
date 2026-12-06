import pandas as pd

# Step 1: Take number of records
n = int(input())

# Step 2: Store category and value
data = []

for i in range(n):
    category, value = input().split()
    data.append([category, value])

# Step 3: Create DataFrame
df = pd.DataFrame(data, columns=["Category", "Value"])

# Step 4: Convert NA into missing values
df["Value"] = pd.to_numeric(df["Value"], errors="coerce")

# Step 5: Count missing values
missing_count = df["Value"].isna().sum()

# Step 6: Fill missing values with category mean
df["Value"] = df.groupby("Category")["Value"].transform(
    lambda x: x.fillna(x.mean())
)

# Step 7: Display missing values filled
print("Missing Values Filled:", missing_count)

# Step 8: Calculate category averages
averages = df.groupby("Category")["Value"].mean().sort_index()

# Step 9: Display averages
for category, avg in averages.items():
    print(category, f"{avg:.2f}")

# Step 10: Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Cleaned data saved successfully")