import random

secret_number = random.randint(1, 100)
max_attempts = 10
attempts = 0

while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    attempts += 1

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print(f"Correct! You guessed the number in {attempts} attempts.")
        break

    if attempts >= max_attempts:
        print("Game over! You used all 10 attempts.")
        print(f"The correct number was {secret_number}.")
        break
