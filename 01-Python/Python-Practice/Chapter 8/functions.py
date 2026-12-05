# a = int(input("Enter your number: "))
# b = int(input("Enter your number: "))
# c = int(input("Enter your number: "))

# avg = (a+b+c)/3
# print(avg)
# a = int(input("Enter your number: "))
# b = int(input("Enter your number: "))
# c = int(input("Enter your number: "))

# avg = (a+b+c)/3
# print(avg)

def avg():
    a = int(input("Enter your number: "))
    b = int(input("Enter your number: "))
    c = int(input("Enter your number: "))

    average = (a+b+c)/3
    # print(average)
    return average

# avg()
a = avg()
print(f"avg is {a}")
# avg() 
# avg()


def greet():
    user = input("Enter message:")
    print(user)

greet()