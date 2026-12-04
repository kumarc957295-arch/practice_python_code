class Employee:
    language = "python" #this is a class attribute
    salary = 12004

harry = Employee()
harry.language = "javascript" #this ia an instance attribute
print(harry.language, harry.salary)