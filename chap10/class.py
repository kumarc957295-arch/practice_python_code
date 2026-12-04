class Employee:
    language = "Py" # This is a calss ATTRIBUTES
    salary = 1200000


harry = Employee()
harry.name = "Harry" # this is an instance attribute
print(harry.name, harry.language, harry.salary)

rohan = Employee()
rohan.name = "Rohan dc of jharkhand"
print(rohan.name, rohan.salary, rohan.language)
# Here name is instance attribute and salary and language are class attributes as they directly belong to the class