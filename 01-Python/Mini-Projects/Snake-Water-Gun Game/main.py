import random
'''
1 for snake
-1 for gun
0 for water
'''

computer = random.choice([1,-1,0])
youstr = input("Enter your choice: ")
youDict = {"s":1, "g":-1, "w":0}
reverseDict = {1:"Snake", -1:"Gun", 0:"Water"}
you = youDict[youstr]

print(f"You choose {reverseDict[you]}\nComputer choose {reverseDict[computer]}")
if(computer == you):
    print("its a draw!")
else:
    if(computer == -1 and you == 1):
        print("You lose!")
    elif(computer == -1 and you == 0):
        print("You win!")
    elif(computer == 1 and you == 0):
        print("You lose!")
    elif(computer == 1 and you == -1):
        print("You win!")
    elif(computer == 0 and you == 1):
        print("You win!")
    elif(computer == 0 and you == -1):
        print("You lose!")
    else:
        print("Something went wrong!")

