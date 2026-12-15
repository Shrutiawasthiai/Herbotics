
import random

number = random.randint(1, 10)

print("WELCOME TO GUESS THE NUMBER GAME!")

guess = int(input("Guess a number between 1 and 10: "))

if guess == number:
    print("Congratulations! You WON!")
else:
    print("Sorry! You LOST!")
    print("The correct number was:", number)
