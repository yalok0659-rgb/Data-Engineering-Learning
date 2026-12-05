
# class Employee:
#     a = 1

#     @classmethod
#     def show(cls):
#         print(f"The class attribute of a is {cls.a}")

#     @property
#     def name(self):
#         return f"{self.fname} {self.lname}"
    
#     @name.setter
#     def name(self,value):
#         self.fname = value.split(" ")[0]
#         self.lname = value.split(" ")[1]

# e = Employee()
# e.a = 45

# e.name = "Alok Yadav"
# print(e.fname,e.lname)
# e.show()



# class Person:
#     def __init__(self, name):
#         self._name = name  # private variable

    
#     @property
#     def name(self):
#      print("Getting name..")
#      return self._name
    
#     @name.setter
#     def name(self,value):
#      print("Setting name..")
#      self._name = value

#     @name.deleter
#     def name(self):
#        print("Deleting name..")
#        del self._name



# # Create object
# p = Person("Alok")

# # Access like attribute
# print(p.name)      # Getting name... ➜ Alok

# # Set new name
# p.name = "Yadav"   # Setting name...

# print(p.name)      # Getting name... ➜ Yadav

# # Delete name
# del p.name         # Deleting name...


# class Student:
#     def __init__(self, marks):
#         self._marks = marks

#     @property
#     def marks(self):
#         return self._marks
    
#     @marks.setter
#     def marks(self,value):
#         if(value<0 or value>100):
#          raise ValueError("Marks must be between 0 and 100")
#         else:
#            self._marks = value

        

    
    

# s = Student(85)
# s.marks = 95    # Valid
# print(s.marks)  # 95

# s.marks = 15  # ❌ Raises ValueError

class BankAccount:
    def __init__(self,balance):
        self._balance = balance

    @property
    def balance(self):
        print("Getting balance")
        return self._balance
    
    @balance.setter
    def balance(self,value):
        print("Setting balance")
        if (value<0):
            raise ValueError("Value error")
        self._balance = value

    @balance.deleter
    def balance(self):                                
        print("Deleting balance..")
        del self._balance
    

account = BankAccount(500000)
print(account.balance)

account.balance = 5000000
print(account.balance)

try:
    account.balance = 500
except ValueError as e:
    print("Error:", e)

del account.balance
try:
    print(account.balance)
except AttributeError as e:
    print("Error:", e)


 