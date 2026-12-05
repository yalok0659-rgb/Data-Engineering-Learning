# a = 89
# def fun():
#     # global a
#     a = 3
#     print(a)

# fun()
# print(a)

l = [2,5,8,3,9]
# index = 0
# for item in l:
#     print(f"The item number at index {index} is {item}")
#     index+=1

for index,item in enumerate(l):
    print(f"The item number at index {index} is {item}")