class Programmer:

    company = "Microsoft"
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary


p1 = Programmer("Alok",1500000)
print(f"p1 is {p1.name} and salary is {p1.salary} in {p1.company}")
p2 = Programmer("Saksham",1200000)
print(f"p2 is {p2.name} and salary is {p2.salary} in {p2.company}")
p3 = Programmer("dilip",1400000)
print(f"p3 is {p3.name} and salary is {p3.salary} in {p3.company}")

