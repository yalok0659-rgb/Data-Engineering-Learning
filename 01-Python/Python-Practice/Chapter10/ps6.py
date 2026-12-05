
class Calculator:
    
    def __init__(self,n):
        self.n = n
    
    def square(self):
        print(f"The square is {self.n**2}")

    def cube(self):
        print(f"The squarecube is {self.n**3}")

    def sqrt(self):
        print(f"The squareroot is {self.n**1/2}")

    @staticmethod
    def greet():
        print("Hello everyone!")
   
c = Calculator(4)
#Calculator.__init__(self,4)
c.greet()
c.square()
c.cube()
c.sqrt()



