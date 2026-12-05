class Employee:
    company = "HCL"
    salary = 1200000
    language = "Python"
    def show(self):
        print(f"The name of the company is {self.company} and the salary is {self.salary}")

# class Programmer:
#     company = "HCL infotech"
#     def show(self):
#         print(f"The name is {self.name} and the salary is {self.salary}")

class Programmer(Employee):
    company = "HCL infotech"
    def showLanguage(self):
        print(f"The name of the company is {self.company} and he is good with {self.language} language and salary is {self.salary}")

# a = Employee()
b = Programmer()
b.showLanguage()
b.show()
