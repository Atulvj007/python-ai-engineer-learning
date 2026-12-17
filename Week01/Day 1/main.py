employee_name = "Atul"
employee_id = 1001
department = "IT"
Job_Title = "Software Engineer"
salary = 75000.50
Years_of_experience = 8.5
is_active = True

print("Employee Name:", employee_name)
print("Employee ID:", employee_id)
print("Department:", department)
print("Job Title:", Job_Title)
print("Years of Experience:", Years_of_experience)
print("Salary:", salary)
print("Active:", is_active)

type(employee_name)
type(employee_id)
type(department)
type(salary)
type(Years_of_experience)
type(is_active)

Annual_Salary = salary * 12
print("Annual Salary:", Annual_Salary)

Bank_Balance = salary * Years_of_experience
print("Bank Balance:", Bank_Balance)

Details = f"Employee Name: {employee_name}, Employee ID: {employee_id}, Department: {department}, Job Title: {Job_Title}, Years of Experience: {Years_of_experience}, Salary: {salary}, Active: {is_active}"
print(Details)

#What is the difference between int and float? - int is for integer values, float is for decimal values.
#What happens if you assign "1001" instead of 1001? - It will be treated as a string instead of an integer.
#What does type() do? - It returns the data type of the variable.
#What is an f-string? - It is used to call all the details mapped inside  variables..
#How would you calculate annual salary using Python? - Multiply the monthly salary by 12.
#How would you calculate bank balance using Python? - Multiply the monthly salary by years of experience.

annual_bonus = (0.1 * Annual_Salary)
print("Annual Bonus:", annual_bonus)

total_compensation = Annual_Salary + annual_bonus
print("Total Compensation:", total_compensation)

employee_monthly_salary_after_increase = salary * 1.15

new_monthly_salary = salary + employee_monthly_salary_after_increase

Details = f"{employee_name} is drawing a salary of {new_monthly_salary:.2f} which consists of 10% ({annual_bonus:.2f}) & tatal compensation of {total_compensation:.2f}"

#What happens if you change salary = 75000.50 to salary = "75000.50"? - It will be treated as a string and arithmetic operations will result in an error.

