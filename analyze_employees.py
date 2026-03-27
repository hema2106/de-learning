import csv

# Read the CSV file
with open('employees.csv', 'r') as file:
    reader = csv.DictReader(file)
    employees = list(reader)

# Show basic info
print("=== Employee Data Summary ===")
print(f"Total Employees: {len(employees)}")
print("")

# Show each employee
print("Employee List:")
for emp in employees:
    print(f"  - {emp['name']} | {emp['city']} | Salary: {emp['salary']}")

print("")

# Find highest salary
highest = max(employees, key=lambda x: int(x['salary']))
print(f"Highest Paid: {highest['name']} with {highest['salary']}")