# Name: Chandramani Patel
# ERP: RU-25-10426
# Unit: 3
# Question: 3.2 - University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("ID:", self.emp_id, "| Name:", self.name,
              "| Department:", self.department)

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100

employees = []

n = int(input("Enter number of employees: "))
for i in range(n):
    print("\\n1.Full Time  2.Part Time  3.Intern")
    kind = input("Choose employee type: ")
    emp_id = input("Enter employee ID: ")
    name = input("Enter name: ")
    department = input("Enter department: ")

    if kind == "1":
        salary = float(input("Base salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))
        employees.append(FullTimeEmployee(emp_id, name, department, salary, hra, da, bonus))
    elif kind == "2":
        rate = float(input("Hourly rate: "))
        hours = float(input("Hours worked: "))
        employees.append(PartTimeEmployee(emp_id, name, department, rate, hours))
    elif kind == "3":
        stipend = float(input("Fixed stipend: "))
        attendance = float(input("Attendance percentage: "))
        employees.append(Intern(emp_id, name, department, stipend, attendance))
    else:
        print("Invalid type")

print("\\nMONTHLY PAYROLL REPORT")
total = 0
for employee in employees:
    employee.display_info()
    salary = employee.calculate_salary()
    print("Monthly salary:", round(salary, 2))
    total += salary

print("Total payroll expenditure:", round(total, 2))
