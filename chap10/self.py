class Employee:
    language = "python" #this is a a class attribute
    salary = 120044

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    @staticmethod
    def greet():
        print("Good Morning")

harry = Employee()
harry.getInfo()
harry.greet()
# harry.language = "JavaScript" #This is an instance attribute
# Employee.getInfo(harry)