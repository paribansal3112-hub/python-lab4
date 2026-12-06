import pandas as pd

# Step 1: Number of students
n = int(input("Enter number of students: "))

# Step 2: Store student records
data = []

for i in range(n):
    name, marks, attendance = input().split()
    data.append([name, int(marks), int(attendance)])

# Step 3: Create Pandas DataFrame
df = pd.DataFrame(data, columns=["Name", "Marks", "Attendance"])

# Step 4: Filter eligible students
eligible = df[
    (df["Marks"] >= 60) &
    (df["Attendance"] >= 75)
]

# Step 5: Sort by marks descending and name ascending
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

# Step 6: Display result
if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))
    print("Total Eligible Students:", len(eligible))