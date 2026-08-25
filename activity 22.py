#!/usr/bin/env python3

import random

def guessing_game():
    secret_number = random.randint(1, 100)
    attempts = 0
    guessed = False

    print("🎮 Number Guessing Game")
    print("I'm thinking of a number between 1 and 100...\n")

    while not guessed:
        try:
            guess = int(input("Your guess: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100!")
                continue

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print(f"\n✓ Correct! The number was {secret_number}")
                print(f"You took {attempts} attempts!")
                guessed = True

        except ValueError:
            print("Invalid input! Please enter a number.")

if __name__ == "__main__":
    guessing_game()