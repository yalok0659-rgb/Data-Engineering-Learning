# n = int(input("Enter number:"))

# for i in range(1,n+1):
#     print("*"*i,end="")
#     print(" ")

# n = int(input("Enter number:"))

# for i in range(1,n+1):
#     print("*"*(n-i+1),end="")
#     print(" ")

# n = int(input("Enter number:"))

# for i in range(1,n+1):
#     print(" "*(n-i),end="")
#     print("*"*i,end="")
#     print(" ")

#     *
#    * *
#   * * *
#  * * * *
# * * * * *

# n = int(input("Enter number:"))

# for i in range(1,n+1):
#     print(" "*(n-i),end=" ")
#     print("* "*i)
    
# rows = 5  # Number of rows

# for i in range(1, rows + 1):
#     # Print leading spaces (2 spaces for alignment with gaps)
#     print("  " * (rows - i), end="")

#     # Print stars with single spaces between
#     print("* " * i)
# n = int(input("Enter number:"))

# for i in range(1,n+1):
#         for j in range(1,i+1):
#             print(j,end=" ")
#         print(" ")



# Input: 5
# Output:
# * * * * *
# * * * *
# * * *
# * *
# *

# n = 5
# for i in range(n,0,-1):
#     print("* "*i,end=" ")
#     print(" ")

# Input: 5
# Output:
# *
# * *
# * * *
# * * * *
# * * * * *

# n = 5
# for i in range(1,n+1):
#     print("* "*i,end=" ")
#     print(" ")


# Input: 5
# Output:
#         *
#       * *
#     * * *
#   * * * *
# * * * * *

# n = 5
# for i in range(1,n+1):
#     print(" "*(n-i),end=" ")
#     print("*"*i,end=" ")
#     print(" ")


# Input: 4
# Output:
#       *
#      * *
#     * * *
#    * * * *
# n = 5
# for i in range(1,n+1):
#     print(" "*(n-i),end=" ")
#     print("* "*i,end=" ")
#     print(" ")

# Input: 4
# Output:
# * * * *
#   * * *
#     * *
#       *

# n = 4
# for i in range(n,0,-1):
#     print(" "*(n-i),end=" ")
#     print("*"*i,end=" ")
#     print(" ")

# Input: 5
# Output:
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

# n = 5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print(" ")

# Input: 4
# Output:
# 1
# 2 3
# 4 5 6
# 7 8 9 10 
# n = 4
# num = 1
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(num,end=" ")
#         num+=1
#     print(" ")

# Input: 3
# Output:
#    *
#   * *
#  * * *
#   * *
#    *

# n = 3
# for i in range(1,n+1):
#     print(" "*(n-i),end=" ")
#     print("* "*i,end=" ")
#     print(" ")
# for j in range(n-1,0,-1):
#      print(" "*(n-j),end=" ")
#      print("* "*j,end=" ")
#      print(" ")

# Input: 5
# Output:
#           1
#         1   1
#       1   2   1
#     1   3   3   1
#   1   4   6   4   1
# import math

# n = 5  # Number of rows

# for i in range(n):
#     # Print leading spaces for formatting (to make it centered)
#     print('  ' * (n - i-1), end='')

#     # Print numbers using combinations
#     for j in range(i + 1):
#         num = math.comb(i, j)  # Or use factorial if comb() isn't available
#         print(f'{num:<4}', end='')  # Left-align with spacing

#     print()  # Move to the next line

n = int(input("number"))


for i in range(1,11):
    print(f"{n} x {11-i} = {11-i*n}")







