class Tech_engineer:
    company = "Microsoft"
    name = "Alok yadav"
    def info(self):
        print(f"The name of the employee is {self.name} and company is {self.company}")
    
class Role:
    language = "Python developer"
    def printRole(self):
        print(f"The role is {self.language}")

class Engineer(Tech_engineer,Role):
    salary = 1200000
    def overview(self):
        print(f"The name is {self.name} working in {self.company} with the salary of {self.salary} as a {self.language}")

obj = Engineer()
obj.overview()
obj.printRole()
obj.info()
print(obj.language)