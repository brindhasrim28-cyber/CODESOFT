import pandas as pd

# Import the student dataset
df = pd.read_csv("students.csv")

# Display the dataset
print("Original Student Dataset")
print(df)
# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())
# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
# Remove duplicate records
df = df.drop_duplicates()

print("\nDataset after removing duplicates:")
print(df)
print("\nTotal records:", len(df))
# Correct inconsistent data

# Convert age into numeric values
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

# Standardize gender
df["Gender"] = df["Gender"].replace({
    "M": "Male",
    "F": "Female"
})

# Standardize department
df["Department"] = df["Department"].str.upper()

print("\nCorrected Dataset:")
print(df)
# Handle missing values

df["Age"] = df["Age"].fillna(df["Age"].median())

df["Marks"] = df["Marks"].fillna(df["Marks"].median())

df["Attendance"] = df["Attendance"].fillna(df["Attendance"].median())

print("\nDataset after handling missing values:")
print(df)

print("\nMissing values after cleaning:")
print(df.isnull().sum())
# Student Performance Analysis

print("\nStudent Performance Analysis")

# Average marks
print("Average Marks:", df["Marks"].mean())

# Highest marks
print("Highest Marks:", df["Marks"].max())

# Lowest marks
print("Lowest Marks:", df["Marks"].min())

# Average attendance
print("Average Attendance:", df["Attendance"].mean())
import matplotlib.pyplot as plt

# Student Performance Bar Chart
plt.figure(figsize=(8, 5))

plt.bar(df["Student_Name"], df["Marks"])

plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.title("Student Performance Analysis")

plt.show()
# Department-wise Performance Analysis

import matplotlib.pyplot as plt

dept_avg = df.groupby("Department")["Marks"].mean()

print("\nDepartment-wise Average Marks:")
print(dept_avg)

dept_avg.plot(kind="bar", title="Department-wise Performance")
plt.xlabel("Department")
plt.ylabel("Average Marks")
plt.show()
# Save cleaned dataset

df.to_csv("cleaned_students.csv", index=False)

print("\nCleaned dataset saved successfully!")
# Final Student Performance Report

print("\n================================")
print("  STUDENT PERFORMANCE REPORT")
print("================================")

print("Total Students:", len(df))

print("Average Marks:", round(df["Marks"].mean(), 2))

print("Highest Marks:", df["Marks"].max())

print("Lowest Marks:", df["Marks"].min())

print("Average Attendance:",
      round(df["Attendance"].mean(), 2))

print("\nDepartment-wise Student Count:")
print(df["Department"].value_counts())

print("\nReport Generated Successfully!")
# Save Department Performance Graph

dept_avg.plot(kind="bar", title="Department-wise Performance")

plt.xlabel("Department")
plt.ylabel("Average Marks")

plt.savefig("department_performance.png")

plt.show()