import random
target=random.randint(1,100)
count=0
while True:
    n=int(input("Enter the Number:"))
    if(n==target):
        print("You have guessed correctly!!!")
        print("Number of attempts taken to guess : ",count+1)
        break
    elif(n<target):
        print("Your number was smaller than the target")
        count+=1
    else:
        print("Your number was greater than the target")
        count+=1
print("-----GAME OVER-----")