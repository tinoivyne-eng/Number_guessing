import random

number = random.randint(1, 100)
attempts = 0

print("Guess the number between 1 to 100")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess == number:
        print("Correct")
        break

    elif guess > number:
        print("Too high")

    else:
        print("Too low")

    if attempts == 4:
        print(f"Too many attempts! The number was {number}")
        break