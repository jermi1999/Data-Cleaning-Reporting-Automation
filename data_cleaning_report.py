import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("raw_data.csv")

print("Original Data")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("\nCleaned Data")
print(df)

# Generate report
report = f"""
DATA CLEANING REPORT

Total Records: {len(df)}

Missing Values Handled:
- Age column filled with average age
- Salary column filled with average salary

Duplicates Removed Successfully
"""

with open("report.txt", "w") as file:
    file.write(report)

# Visual Summary
plt.bar(df["Name"], df["Salary"])
plt.title("Employee Salary Report")
plt.xlabel("Employee")
plt.ylabel("Salary")
plt.show()