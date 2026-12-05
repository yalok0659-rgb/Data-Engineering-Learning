class Employee:
    a = 1

class Programmer(Employee):
    b = 2

class Manager(Programmer):
    c = 3

o = Employee()
# print(o.a) #print 1
# print(o.b)  # show error because of employee have no any excess of b and also for c

o = Programmer()
# print(o.a,o.b)

o = Manager()
print(o.a,o.b,o.c)

