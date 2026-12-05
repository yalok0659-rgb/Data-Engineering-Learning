n1  = int(input("Enter number1:"))
n2  = int(input("Enter number2:"))
n3  = int(input("Enter number3:"))
n4  = int(input("Enter number4:"))

if(n1>n2 and n1>n3 and n1>n4):
    print(f"greater number is:{n1}")

elif(n2>n1 and n2>n3 and n2>n4):
    print(f"greater number is:{n2}")

elif(n3>n1 and n3>n2 and n3>n4):
    print(f"greater number is:{n3}")

else:
    print(f"greater number is:{n4}")

print("terminated")

# Input: Three numbers
# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# c = float(input("Enter third number: "))

# # Using if-else only
# if a >= b:
#     if a >= c:
#         greatest = a
#     else:
#         greatest = c
# else:
#     if b >= c:
#         greatest = b
#     else:
#         greatest = c

# # Output the result
# print("The greatest number is:", greatest)
