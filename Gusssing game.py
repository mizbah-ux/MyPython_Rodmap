import random

secret_number = random.randint(1, 100)
print("I'm thinking of a number between 1 and 100. Can you guess it?")
while True:
    guess = int(input("What is your guess?"))
    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! try again.")
    else:
        print("Conratulations! you gussed it right!")
        break
