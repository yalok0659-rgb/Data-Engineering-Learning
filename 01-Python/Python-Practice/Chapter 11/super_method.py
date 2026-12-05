class Employee:
    def __init__(self):
        print("Constructor of employee")
    a = 1

class Programmer(Employee):
    def __init__(self):
        super().__init__()
        print("Constructor of Programmer")
    b = 2

class Manager(Programmer):
    def __init__(self):
        super().__init__()
        print("Constructor of Manager")
    c = 3

# o = Employee()
# print(o.a) #print 1
# print(o.b)  # show error because of employee have no any excess of b and also for c

# o = Programmer()
# print(o.a,o.b)

o = Manager()
print(o.a,o.b,o.c)

