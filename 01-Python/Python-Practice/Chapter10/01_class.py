class Employee:

    language = "Python"     #class attribute
    salary = 1200000        #class attribute

emp1 = Employee()
emp1.name = "Alok"     #object(instance) attribute
print(emp1.name,emp1.language,emp1.salary)

emp2 = Employee()
emp2.name = "Saksham"  #object(instance) attribute
print(emp2.name,emp2.language,emp2.salary)