# try:
#     a = 3
#     b = 1

#     if(b==0):
#         raise ZeroDivisionError("infinite")
#     else:
#         print(a/b)

# except ZeroDivisionError as z:
#     print(z)

try:
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))

    print(a/b)

except ZeroDivisionError as z:
    print("infinite")