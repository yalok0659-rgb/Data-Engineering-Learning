
class Employee:

    language = "Python"     #class attribute
    salary = 1200000        #class attribute

    def __init__(self,name,salary,language):  # dunder method which is automatically called
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")
    
    @staticmethod
    def greet():
        print("Good morning")

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")
    

emp1 = Employee("Alok",1300000,"Java")
# emp1.name = "xyz"
print(emp1.name,emp1.salary,emp1.language)


