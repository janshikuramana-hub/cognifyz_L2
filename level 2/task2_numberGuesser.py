import random

start = int(input("Enter starting range: "))
end = int(input("Enter ending range: "))

number = random.randint(start, end)

print("Guess a number between", start, "and", end)

guess = int(input("Enter your guess: "))

while guess != number:

    if guess < number:
        print("Too Low!")

    elif guess > number:
        print("Too High!")

    guess = int(input("Guess Again: "))

print("Congratulations! You guessed the correct number.")