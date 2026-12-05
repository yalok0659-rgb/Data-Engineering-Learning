# class Vector:
#     def __init__(self,x,y,z):
#         self.x = x
#         self.y = y
#         self.z = z
    
#     def __add__(self,other):
#         result = Vector(self.x + other.x ,self.y + other.y , self.z + other.z)
#         return result
    
#     def __mul__(self,other):
#         result = (self.x * other.x +self.y * other.y + self.z * other.z)
#         return result
#     def __str__(self):
#         return f"Vector({self.x},{self.y},{self.z})"
    
# v1 = Vector(1,2,3)
# v2 = Vector(4,5,6)

# print(v1+v2)
# print(v1*v2)

class Vector:
    def __init__(self,i,j,k):
        self.i = i
        self.j = j
        self.k = k

    def __add__(self,other):
        result = Vector(self.i + other.i,self.j + other.j,self.k + other.k)
        return result
    
    def __mul__(self,other):
        result = (self.i * other.i + self.j * other.j + self.k * other.k)
        return result
    
    def __str__(self):
        return f"Vector({self.i},{self.j},{self.k})"
    
v1 = Vector(1,2,3)
v2 = Vector(4,5,6)

print(v1+v2)
print(v1*v2)
    
