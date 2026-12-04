class programmer:
    company = "Microsoft"
    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin

p = programmer("Badal", 45555, 815316)
print(p.name, p.salary, p.pin)

r= programmer("Vishal", 45555, 888888)
print(r.name, r.salary, r.pin)