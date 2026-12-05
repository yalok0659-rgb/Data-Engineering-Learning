try:
    a = int(input("Enter a number: "))
    print(a)

except ValueError as v:
    print("error")
    print(v)
except Exception as e:
    print(e)

print("Thank you!")  