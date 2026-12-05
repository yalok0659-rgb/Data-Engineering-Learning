age = int(input("Enter the age:"))

if(age%2==0):
    print("age is even")

if(age>=18):
    print("You are Eligible for giving vote!")

elif(age<=0):
    print("Why you are entered negative age!")

else:
    print("You are not Eligible for giving vote!")