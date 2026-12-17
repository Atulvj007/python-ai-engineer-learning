department = "Information Technology"

print(department[0:11])
print(department[12:])
print(department[0:13])

job_title = "  software engineer  "
print(job_title.strip())
print(job_title.strip().upper())
print(job_title.strip().lower())
print(len(job_title.strip()))
print(job_title.strip().title())
print(job_title.strip().replace("software", "AI"))
full_name = "Atul vijay kovilkATTU Panicker"
full_name.title()
print(full_name[0:3])
len(full_name)
parts = full_name.split()
parts = full_name.split(" ")
print(parts[-1])
print(parts[1:2:1])
print(parts[1])

first_name = "Atul"
last_name = "Vijay"

person_name = f"{first_name} {last_name}"
print(person_name.upper())
print(person_name.lower())
print(person_name.title())

len(person_name)

person_name[0:4]

person_name.replace(last_name,"Confidential")

#What does string indexing mean, and what does the index 0 refer to?
# Splitting a string to its own indexes like numbering each character. 
# 0 refers to the first position of the string.
#What is the difference between name[0:4] and name[4:]?
# name[0:4] returns the items from index 0 to 3, 
# name[4:] returns the rest of the items from index 4 to the last.
#What does .strip() do, and when would you use it in a real application?
# it removes any leading and trailing blanks from a string.
# It is useful for data cleaning when unwanted spaces are present. Used for trim
#If full_name = "Atul Kumar", what does len(full_name) return and why?
# Returns 10 because it counts the space also.