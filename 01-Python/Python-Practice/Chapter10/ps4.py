class MathOperation:

    def __init__(self,n):
        self.n = n 

    def find_factorial(self):
        if(self.n==0 or self.n==1):
            return 1
        else:
            return self._factorial_recursive(self.n)
        
    def is_prime(self):
        if(self.n%2==0):
            print("Even no")
        else:
            print("prime no")

    def _factorial_recursive(self, n):
        if n == 1:
            return 1
        return n * self._factorial_recursive(n - 1)

obj = MathOperation(5)
print(obj.find_factorial())
obj.is_prime()

