import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Student Dataset
data = {
    "Name": ["Amit", "Rahul", "Priya", "Sneha", "Rohan", "Pooja"],
    "Subject": ["Python", "Python", "Python", "Maths", "Maths", "Maths"],
    "Marks": [85, 70, 95, 65, 80, 90],
    "Attendance": [90, 75, 95, 70, 85, 92],
    "Semester": [1, 1, 1, 1, 1, 1]
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate Grade
def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "D"

df["Grade"] = df["Marks"].apply(grade)

# Data Analysis
print("\nSTUDENT PERFORMANCE DASHBOARD")
print(df)

# Total Students
print("\nTotal Students:", df["Name"].nunique())

# Average Marks
print("Average Marks:", np.mean(df["Marks"]))

# Highest Marks
print("Highest Marks:", np.max(df["Marks"]))

# Lowest Marks
print("Lowest Marks:", np.min(df["Marks"]))

# Topper
topper = df.loc[df["Marks"].idxmax()]
print("Topper:", topper["Name"])

# Attendance Average
print("Average Attendance:", np.mean(df["Attendance"]), "%")

# Subject Wise Average
print("\nSubject Wise Average:")
print(df.groupby("Subject")["Marks"].mean())

# Grade Distribution
print("\nGrade Distribution:")
print(df["Grade"].value_counts())

# Students Requiring Improvement
print("\nStudents Requiring Improvement:")
print(df[df["Marks"] < 60])

# Save Cleaned Dataset
df.to_csv("cleaned_students.csv", index=False)

# Bar Chart
plt.figure(figsize=(8, 5))
plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.show()

# Pie Chart
plt.figure(figsize=(6, 6))
df["Grade"].value_counts().plot.pie(autopct="%1.1f%%")
plt.title("Grade Distribution")
plt.show()

# Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Marks"], bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.show()

# Attendance Chart
plt.figure(figsize=(8, 5))
plt.plot(df["Name"], df["Attendance"], marker="o")
plt.title("Student Attendance")
plt.xlabel("Students")
plt.ylabel("Attendance %")
plt.show()

# Heatmap
plt.figure(figsize=(6, 4))
sns.heatmap(
    df[["Marks", "Attendance"]].corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Student Performance Heatmap")
plt.show()

print("\nDashboard Generated Successfully!")