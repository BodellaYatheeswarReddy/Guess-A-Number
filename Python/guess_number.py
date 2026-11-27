import random
target=random.randint(1,100)
while True:
    n=int(input("Enter the Number:"))
    if(n==target):
        print("You have guessed correctly!!!")
        break
    elif(n<target):
        print("Your number was smaller than the target")
    else:
        print("Your number was greater than the target")
print("-----GAME OVER-----")