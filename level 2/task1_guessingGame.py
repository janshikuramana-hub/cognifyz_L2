import random

number = random.randint(1, 100)

print("Welcome to Guessing Game")
print("Guess a number between 1 and 100")

guess = int(input("Enter your guess: "))

while guess != number:

    if guess < number:
        print("Too Low!")

    elif guess > number:
        print("Too High!")

    guess = int(input("Try Again: "))

print("Congratulations! You guessed the correct number.")