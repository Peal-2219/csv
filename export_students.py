import json
import csv

# Read data from JSON file
with open('students.json', 'r') as json_file:
    students = json.load(json_file)

# Write data to CSV file
with open('students.csv', 'w', newline='') as csv_file:
    fieldnames = ['id', 'name', 'age', 'course']
    writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(students)

print("Student data exported successfully to students.csv")