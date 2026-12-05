# f = open("file.txt")
# data = f.read()
# print(data)
# f.close()

# f = open("file2.txt")
# data = f.read()
# print(data)
# f.close()

with open("file2.txt") as f:
    print(f.read())