# Name: Chandramani Patel
# ERP: RU-25-10426
# Unit: 1
# Question: 1.3 - Immutable Student Gradebook Analytics

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print("\\nStudent", i + 1)
    roll_no = int(input("Enter roll number: "))
    name = input("Enter name: ")
    marks = tuple(float(input("Enter marks for subject " + str(j + 1) + ": "))
                  for j in range(4))
    students.append((roll_no, name, marks))

results = []
subject_totals = [0, 0, 0, 0]
passed_all = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    if all(mark >= 35 for mark in marks):
        passed_all += 1

    for j in range(4):
        subject_totals[j] += marks[j]

    results.append((roll, name, marks, total, percentage, grade))

print("\\nSTUDENT RESULT")
for item in results:
    print("Roll:", item[0], "Name:", item[1],
          "Total:", item[3], "Percentage:", round(item[4], 2),
          "Grade:", item[5])

topper = max(results, key=lambda x: x[4])
lowest = min(results, key=lambda x: x[4])
print("\\nClass topper:", topper[1], "-", round(topper[4], 2), "%")
print("Lowest scorer:", lowest[1], "-", round(lowest[4], 2), "%")

print("\\nSubject-wise averages:")
for j in range(4):
    print("Subject", j + 1, ":", round(subject_totals[j] / n, 2))

print("Students passing all subjects:", passed_all)
ranked = tuple(item[1] for item in sorted(results, key=lambda x: x[4], reverse=True))
print("Ranked student names:", ranked)
