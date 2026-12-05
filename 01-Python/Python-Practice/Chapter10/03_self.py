class Employee:

    language = "Python"     #class attribute
    salary = 1200000        #class attribute
    
    @staticmethod
    def greet():
        print("Good morning")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")
    

emp1 = Employee()
# emp1.name = "Alok"     #object(instance) attribute
# print(emp1.language,emp1.salary)
emp1.greet()
emp1.getInfo()
# Employee.getInfo(emp1)
# Employee.greet(emp1)
