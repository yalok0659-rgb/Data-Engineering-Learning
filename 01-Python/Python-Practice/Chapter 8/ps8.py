# def multiply(n):
#     for i in range(1,11):
#         print(f"{n} x {i} = {n*i}")

# num = int(input("Enter any number: "))
# multiply(num)

# def multiple(a,b):
#     return a+b , a-b

# a,b = multiple(10,5)
# print(a)
# print(b)

# def greet_all(*names):
#     for name in names:
#         print(f"Hello, {name}!")

# greet_all("Amit", "Riya", "Zara")

def is_palindrome(num):
    return str(num) == str(num)[::-1]

# Print palindrome numbers in a range
def print_palindromes(start, end):
    print(f"Palindrome numbers from {start} to {end}:")
    for number in range(start, end + 1):
        if is_palindrome(number):
            print(number, end=' ')

# Example usage
print_palindromes(1, 200)

