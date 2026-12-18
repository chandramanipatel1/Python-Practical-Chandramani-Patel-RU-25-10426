# Name: Chandramani Patel
# ERP: RU-25-10426
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime

sample_logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User logged in",
    "2026-12-01 09:10:00 WARNING Disk space is getting low",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Request received",
    "2026-12-01 09:25:00 INFO Request completed",
    "2026-12-01 09:30:00 WARNING High memory usage",
    "2026-12-01 09:35:00 ERROR File not found",
    "2026-12-01 09:40:00 INFO Backup started",
    "2026-12-01 09:45:00 INFO Backup completed",
    "2026-12-01 09:50:00 INFO User logged out",
    "2026-12-01 09:55:00 WARNING Slow response detected",
    "2026-12-01 10:00:00 ERROR Network timeout",
    "2026-12-01 10:05:00 INFO Server checked",
    "2026-12-01 10:10:00 INFO New request received",
    "2026-12-01 10:15:00 WARNING CPU usage high",
    "2026-12-01 10:20:00 INFO Service running",
    "2026-12-01 10:25:00 ERROR Permission denied",
    "2026-12-01 10:30:00 INFO Task completed",
    "2026-12-01 10:35:00 INFO Server running normally"
]

with open("server.log", "w") as file:
    for line in sample_logs:
        file.write(line + "\\n")

with open("server.log", "r") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
words = []
for line in lines:
    for level in severity:
        if level in line:
            severity[level] += 1
    words.extend(line.split())

counter = Counter(word.strip(".,:") for word in words)
top_words = counter.most_common(5)
total_words = len(words)
total_characters = sum(len(line) for line in lines)

report = (
    "SERVER LOG REPORT\\n"
    "Total lines: " + str(len(lines)) + "\\n"
    "Total words: " + str(total_words) + "\\n"
    "Total characters: " + str(total_characters) + "\\n"
    "INFO: " + str(severity["INFO"]) + "\\n"
    "WARNING: " + str(severity["WARNING"]) + "\\n"
    "ERROR: " + str(severity["ERROR"]) + "\\n"
    "Top 5 words: " + str(top_words) + "\\n"
)

with open("report.txt", "w") as file:
    file.write(report)

with open("audit.txt", "a") as file:
    file.write("Executed at: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\\n")

print(report)
print("Files created: server.log, report.txt, audit.txt")
