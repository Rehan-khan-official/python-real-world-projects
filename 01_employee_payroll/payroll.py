e_name = str(input("Enter employee name:-"))
e_id = input("Enter employee ID:-")

basic_salary = float(input("Enter basic salary:-"))
HRA = float(input("Enter HRA:-"))
Allowance = float(input("Enter Allowance:-"))
deduction = float(input("Enter deduction:-"))

gross_salary = basic_salary + HRA + Allowance
net_salary = gross_salary - deduction
print("\n =========Salary Slip==========")
print("Employee Name:", e_name)
print("Employee ID:", e_id)

print("\n ================================")
print("Basic Salary:", basic_salary)
print("HRA:", HRA)
print("Allowance:", Allowance)
print("Deduction:", deduction)
print("\n ================================")
print("Gross Salary:", gross_salary)
print("Net Salary:", net_salary)

