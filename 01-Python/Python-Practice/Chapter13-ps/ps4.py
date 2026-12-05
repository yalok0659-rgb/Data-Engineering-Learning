from functools import reduce
l = [2,4,5,6]

# def divisible(n):
#     if(n%5==0):
#         return True
#     return False

# final = list(filter(divisible,l))
# print(final)

# for i ,item in enumerate(l):
#     print(f"index is {i} and item is {item}")

# square = lambda x:x*x

# print(list(map(square,l)))

# def evenSqr(n):
#     if(n*n%2==0):
#         return True
#     return False

# result = list(filter(evenSqr,l))
# print(result)

sum = lambda a,b : a+b 

val = reduce(sum,l)
print(val)
