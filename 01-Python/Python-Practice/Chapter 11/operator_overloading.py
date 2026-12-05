# class Number:
#     def __init__(self,n):
#         self.n = n

#     def __add__(self,num):
#         return self.n + num.n

# n = Number(1)
# m = Number(2)

# print(n + m)

class Substration:
    def __init__(self,a):
        self.a = a

    def __sub__(self,b):
        return (self.a-b.a)

x = Substration(5)
y = Substration(2)

print(x-y)
