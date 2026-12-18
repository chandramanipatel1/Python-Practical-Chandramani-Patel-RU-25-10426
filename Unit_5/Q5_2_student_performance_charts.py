# Name: Chandramani Patel
# ERP: RU-25-10426
# Unit: 5
# Question: 5.2 - Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Aman", "Riya", "Karan", "Neha", "Arjun",
             "Priya", "Rahul", "Simran", "Vikas", "Anita",
             "Manish", "Pooja", "Rohit", "Kavya", "Deepak",
             "Meena", "Sahil", "Isha", "Varun", "Nisha"],
    "Python": [85, 92, 67, 78, 56, 88, 73, 95, 62, 81,
               70, 89, 54, 76, 91, 68, 83, 59, 87, 74],
    "Java": [80, 90, 65, 75, 60, 85, 70, 93, 64, 79,
             72, 88, 58, 77, 89, 66, 82, 61, 84, 73],
    "DBMS": [78, 94, 69, 80, 55, 86, 74, 91, 63, 82,
             71, 87, 57, 79, 90, 67, 85, 60, 88, 76],
    "Maths": [88, 91, 70, 77, 58, 89, 72, 96, 65, 83,
              74, 90, 56, 78, 92, 69, 84, 62, 86, 75],
    "English": [82, 89, 72, 81, 61, 87, 76, 94, 68, 85,
                73, 88, 59, 80, 90, 70, 86, 64, 83, 78]
}

df = pd.DataFrame(data)
subjects = ["Python", "Java", "DBMS", "Maths", "English"]

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def get_grade(p):
    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)

print("Student Performance:")
print(df)
averages = df[subjects].mean()
print("\\nSubject averages:")
print(averages)

# 1. Bar chart: average marks per subject.
plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, averages, label="Average Marks")
plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.grid(axis="y")
plt.legend()
for bar in bars:
    plt.text(bar.get_x() + bar.get_width() / 2,
             bar.get_height() + 0.5,
             round(bar.get_height(), 1), ha="center")
plt.tight_layout()
plt.savefig("subject_average_bar.png", dpi=300)
plt.close()

# 2. Pie chart: grade distribution.
grade_counts = df["Grade"].value_counts().sort_index()
explode = [0.1 if value == grade_counts.max() else 0
           for value in grade_counts.values]
plt.figure(figsize=(7, 5))
plt.pie(grade_counts.values, labels=grade_counts.index,
        autopct="%1.1f%%", explode=explode, startangle=90)
plt.title("Grade Distribution")
plt.legend(grade_counts.index, title="Grades")
plt.tight_layout()
plt.savefig("grade_distribution_pie.png", dpi=300)
plt.close()

# 3. Histogram: overall percentages.
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, edgecolor="black",
         label="Student Percentages")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("\\nCharts saved:")
print("subject_average_bar.png")
print("grade_distribution_pie.png")
print("percentage_histogram.png")
