a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if(b == 0):
    raise ZeroDivisionError("Hey our program is not meant to divide no. by 0")
else:
    print(f"The division a/b is {a/b}")