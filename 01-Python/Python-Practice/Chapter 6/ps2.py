maths = float(input("Enter marks:"))
physics = float(input("Enter marks:"))
english = float(input("Enter marks:"))

total_per  = ((maths + physics + english)*100)/300

if(total_per>=40 and maths>=33 and physics>=33 and english>=33):
    print("You are pass",total_per)

else:
    print("You are failed",total_per)


