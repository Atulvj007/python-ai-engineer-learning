employee_name = input("Please Enter employee name: ")
employee_id = input("Please Enter employee ID: ")
monthly_salary = float(input("Please Enter monthly salary: "))
annual_bonus_percentage = float(input("Please Enter annual bonus percentage: "))
salary_increase_percentage = float(input("Please Enter salary increase percentage: "))

annual_bonus = monthly_salary * 12 * (annual_bonus_percentage / 100)
new_monthly_salary = monthly_salary * (1 + salary_increase_percentage / 100)
new_annual_salary = new_monthly_salary * 12

print(f"{employee_name.strip().title()} with employee ID {employee_id.upper()} who was drawing a monthly salary of {monthly_salary:.2f} has an annual bonus of {annual_bonus:.2f}, a new monthly salary of {new_monthly_salary:.2f}, and a new annual salary of {new_annual_salary:.2f}.")

#What is the difference between int(), float(), and str()?-int is for integer,float is for decimal numbers & str is for string
#What does input() return? - input() always returns a string
#What is the difference between .upper() and .title()?- .upper() converts all characters to uppercase & .title() converts the first character of each word to uppercase and the rest to lowercase
#What does employee_id[-3:] return?- It returns the last 3 characters of the employee_id string
#Why does "75000" * 12 behave differently from 75000 * 12?- "75000" * 12 repeats the string 12 times & 75000 * 12 performs numeric multiplication