employee_name = "  atul vijay  "
department = "information technology"

print(employee_name.upper())
print(employee_name.lower())
print(employee_name.title())
print(employee_name.strip())
print(department.title())

len(employee_name)

print(employee_name.strip().title())

#What is the difference between .strip() and .title()?
#.strip() removes leading and trailing whitespace from a string.
#.title() converts the first character of each word to uppercase and the rest to lowercase.

employee_id = "SLB2026001"

print(employee_id[0:3])
print(employee_id[3:7])
print(employee_id[-3:])

salary = "75000.50"

print(type(salary))

monthly_salary = float(salary)

print(type(monthly_salary))

annual_salary = monthly_salary * 12

print(f"Annual Salary: {annual_salary:.2f}")

print("".join(employee_name.strip().title()))

print(f"Salary:{monthly_salary:,.2f}")