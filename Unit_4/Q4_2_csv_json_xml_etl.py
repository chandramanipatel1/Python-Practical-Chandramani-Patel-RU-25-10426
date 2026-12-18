# Name: Chandramani Patel
# ERP: RU-25-10426
# Unit: 4
# Question: 4.2 - Structured Data ETL Pipeline

import csv
import json
import xml.etree.ElementTree as ET
import html

input_file = "students.csv"

records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aman", "CSE", 85, "Pass"],
    [2, "Riya", "IT", 92, "Pass"],
    [3, "Karan", "CSE", 67, "Pass"],
    [4, "Neha", "ECE", 45, "Pass"],
    [5, "Arjun", "IT", 32, "Fail"],
    [6, "Priya", "CSE", 78, "Pass"],
    [7, "Rahul", "ECE", 88, "Pass"],
    [8, "Simran", "IT", 56, "Pass"],
    [9, "Vikas", "CSE", 95, "Pass"],
    [10, "Anita", "ECE", 29, "Fail"]
]

with open(input_file, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(records)

data = []
with open(input_file, "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        data.append(row)

scores = [row["Score"] for row in data]
print("Total records:", len(data))
print("Mean score:", sum(scores) / len(scores))
print("Minimum score:", min(scores))
print("Maximum score:", max(scores))

group_summary = {}
for row in data:
    branch = row["Branch"]
    group_summary.setdefault(branch, []).append(row["Score"])

print("\\nBranch-wise summary:")
for branch, values in group_summary.items():
    print(branch, "Mean:", sum(values) / len(values),
          "Count:", len(values))

cleaned = [row for row in data if row["Score"] >= 50]

with open("students.json", "w") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        child = ET.SubElement(student, key)
        child.text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = ""
for row in cleaned:
    html_rows += "<tr>" + "".join(
        "<td>" + html.escape(str(value)) + "</td>" for value in row.values()
    ) + "</tr>"

html_content = """
<html>
<head><title>Student Report</title>
<style>
body { font-family: Arial; }
table { border-collapse: collapse; width: 80%; }
th, td { border: 1px solid black; padding: 8px; text-align: center; }
th { background-color: lightblue; }
</style></head>
<body><h2>Student Report</h2><table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
""" + html_rows + "</table></body></html>"

with open("students.html", "w") as file:
    file.write(html_content)

print("\\nRecords with score >= 50:", len(cleaned))
print("Created students.csv, students.json, students.xml and students.html")
