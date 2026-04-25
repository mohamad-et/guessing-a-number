import random
num = random.randint(1,101)
guess = int(input("guess a number"))

if guess == num:
    print("yes you are right!")
elif guess > num:
    print("guess is greater than num")
elif guess < num:
    print("guess is smaller than num")
else:
    print("unkown")            