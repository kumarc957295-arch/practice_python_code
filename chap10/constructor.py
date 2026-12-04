class Employee:
    language = "python" #this is a a class attribute
    salary = 120044

    def __init__(self, name, salary, language):  # dunder method which is automatically called
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

    def badal(self):
        print("kaise ho bhai")

    @staticmethod
    def greet():
        print("Good Morning")

harry = Employee("Harry", 13000, "Javascript")
harry.greet()
print(harry.name, harry.salary, harry.language)