import random
#Computer selects a random number
number = random.randint(1,10)
print("Welcome to Number Guessing game !")
while True:
    guess = int (input("Guess a number between 1 and 10:"))
    if guess > number:
        print("Too high")
    elif guess < number:
        print ("Too low")
    else:
        print("Correct!")
        print("you guessed the Correct  number !")
        break



