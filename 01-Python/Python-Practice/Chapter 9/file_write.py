# str = "Hlo Alok how are you and what are you doing today"

# f = open("myfile.txt","w")
# f.write(str)
# f.close()

# str = "Hye saksham this is alok i want to tell you we have to work hard on any skill to become a software engineer."
str = "So we have to do that!"

# f = open("myfile2.txt","w")
# f.write(str)
# f.close()

with open("myfile3.txt","w") as f:
    print(f.write(str))