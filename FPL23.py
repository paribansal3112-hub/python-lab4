import pandas as pd

# Step 1: Read number of students
n = int(input("Enter number of students: "))

# Step 2: Create empty list
data = []

# Step 3: Read student records
for i in range(n):
    name, m1, m2, m3, attendance = input().split()

    m1 = int(m1)
    m2 = int(m2)
    m3 = int(m3)
    attendance = int(attendance)

    average = (m1 + m2 + m3) / 3

    if m1 >= 40 and m2 >= 40 and m3 >= 40 and attendance >= 75:
        result = "Pass"
    else:
        result = "Fail"

    data.append([
        name, m1, m2, m3,
        attendance, average, result
    ])

# Step 4: Create DataFrame
df = pd.DataFrame(data, columns=[
    "Name", "Mark1", "Mark2", "Mark3",
    "Attendance", "Average", "Result"
])

# Step 5: Calculate class average
class_average = df["Average"].mean()

# Step 6: Find highest average student
topper_index = df["Average"].idxmax()
topper_name = df.loc[topper_index, "Name"]
topper_average = df.loc[topper_index, "Average"]

# Step 7: Count passing students
pass_count = (df["Result"] == "Pass").sum()

# Step 8: Find failed students
failed_students = df.loc[
    df["Result"] == "Fail", "Name"
].tolist()

# Step 9: Display results
print("\nStudent Averages:")

for i in range(n):
    print(df.loc[i, "Name"],
          f"{df.loc[i, 'Average']:.2f}",
          df.loc[i, "Result"])

print(f"Class Average: {class_average:.2f}")

print(f"Topper: {topper_name} ({topper_average:.2f})")

print(f"Students Passed: {pass_count}")

if len(failed_students) == 0:
    print("Failed Students: None")
else:
    print("Failed Students:", ", ".join(failed_students))

# Step 10: Save CSV file
df.to_csv("student_report.csv", index=False)

print("Student report saved successfully")