class Length:
    def __init__(self,l):
        self.l = l

    def __len__(self):
        return len(self.l)


l1 = Length([1,2,3])
print(len(l1))