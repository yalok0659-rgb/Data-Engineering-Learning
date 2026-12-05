class Circle:
    def __init__(self,r):    #dunder method 
        self.r = r

    def cicle_area(self):
        area = 3.14*(self.r**2)
        print(area)

obj = Circle(2)
obj.cicle_area()    