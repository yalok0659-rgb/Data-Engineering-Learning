# f = open("poems.txt")
# content = f.read()
# if("twinkle" in content):
#     print("The word twinkle is present in the content")
# else:
#     print("The word twinkle is not present in the content")
# f.close()

# 2nd way of doing same things without using close statement

with open("poems.txt") as f:
        content = f.read()
        if("twinkle" in content):
            print("The word twinkle is present in the content")
        else:
            print("The word twinkle is not present in the content")