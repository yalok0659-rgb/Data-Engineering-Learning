from functools import reduce
l = [1,2,3,4,8]

# square = lambda x:x*x

# sqrList = map(square,l)
# print(list(sqrList))


# def even(n):
#     if(n%2==0):
#         return True
#     return False

# onlyEven = filter(even,l)
# print(list(onlyEven))


sum = lambda a,b : a+b
totalSum = reduce(sum,l)

print(totalSum)
