try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    

except Exception as e:
    print(e)

else:
    print(a+b)  