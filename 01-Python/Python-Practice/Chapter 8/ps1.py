

def greater(n1,n2,n3):
    if(n1>n2 and n1>n3):
        return n1
        # print("n1 is greater!")
    elif(n2>n1 and n2>n3):
        return n2
        # print("n2 is greater!")
    else:
        return n3
        # print("n3 is greater!")

n1 = int(input("Enter number1:"))
n2 = int(input("Enter number2:"))
n3 = int(input("Enter number3:"))

print(greater(n1,n2,n3))