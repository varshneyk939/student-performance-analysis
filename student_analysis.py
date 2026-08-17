import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Project started successfully!")

# Load the student performance dataset
data = pd.read_csv("student_performance.csv")

# Display the data
print(data)

# Display first 5 rows
print("\nFirst 5 rows:")
print(data.head())

# Display number of rows and columns
print("\nDataset shape:")
print(data.shape)

# Display column names
print("\nColumn names:")
print(data.columns)

#data cleaning 

# Check for missing values
print("\nMissing values:")
print(data.isnull().sum())

# Check for duplicate rows
print("\nDuplicate rows:")
print(data.duplicated().sum())

#Total Marks aur Percentage calculate karna

# Calculate total marks
data["Total_Marks"] = data["Maths"] + data["Science"] + data["English"]

# Calculate percentage
data["Percentage"] = (data["Total_Marks"] / 300) * 100

# Display student performance
print("\nStudent Performance:")
print(data[["Name", "Maths", "Science", "English", "Total_Marks", "Percentage"]])

#Average Marks

# Calculate average marks
average_marks = data[["Maths", "Science", "English"]].mean()

print("\nAverage Marks:")
print(average_marks) 

#Highest aur Lowest Marks
# Find highest and lowest marks
print("\nHighest Marks:")
print(data[["Maths", "Science", "English"]].max())

print("\nLowest Marks:")
print(data[["Maths", "Science", "English"]].min())

#Top Performing Students
# Find top 5 students
top_students = data.sort_values(by="Percentage", ascending=False).head(5)

print("\nTop 5 Students:")
print(top_students[["Name", "Total_Marks", "Percentage"]])

#Pass/Fail Analysis

# Check Pass or Fail
data["Result"] = data["Percentage"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

print("\nPass/Fail Result:")
print(data[["Name", "Percentage", "Result"]])

#Kitne Pass aur Fail hain?

# Count Pass and Fail students
result_count = data["Result"].value_counts()

print("\nPass/Fail Count:")
print(result_count)

#Gender-wise Performance

# Gender-wise average performance
gender_performance = data.groupby("Gender")["Percentage"].mean()

print("\nGender-wise Average Percentage:")
print(gender_performance)  

# Subject-wise Average
# Subject-wise average marks
subject_average = data[["Maths", "Science", "English"]].mean()

print("\nSubject-wise Average Marks:")
print(subject_average)

#Subject-wise Average Marks ka Bar Chart

# Create a bar chart for subject-wise average marks
plt.figure(figsize=(7, 5))

subject_average.plot(kind="bar")

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("charts/subject_average.png")

plt.show()
#Pass vs Fail Pie Chart
# Create a pie chart for Pass/Fail
result_count.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Pass vs Fail Students")
plt.ylabel("")
plt.tight_layout()
plt.savefig("charts/pass_fail.png")
plt.show()

#Percentage Distribution
# Create a histogram for percentage distribution
plt.figure(figsize=(7, 5))

plt.hist(data["Percentage"], bins=5)

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.savefig("charts/percentage_distribution.png")
plt.show()

#Top 5 Students ka Graph
# Create a bar chart for top 5 students
plt.figure(figsize=(8, 5))

plt.bar(top_students["Name"], top_students["Percentage"])

plt.title("Top 5 Students by Percentage")
plt.xlabel("Students")
plt.ylabel("Percentage")

plt.tight_layout()
plt.savefig("charts/top_5_students.png")
plt.show()

