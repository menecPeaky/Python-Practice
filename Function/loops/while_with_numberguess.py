# 1. Number Guessing Game
# Create a program where the computer has a fixed secret number.
# secret_number = 27

# Requirements:
# - Ask the user to guess the number.
# - If the guess is too high, print "Too high!".
# - If the guess is too low, print "Too low!".
# - If correct, print "Congratulations!".
# - Continue asking until the user guesses correctly.
# - Count how many attempts the user makes.
# Example:
# Enter your guess: 15
# Too low!

# Enter your guess: 35
# Too high!

# Enter your guess: 27
# Congratulations!
# Attempts: 3

# Concepts: while, if-elif-else, counter variables.


def find_number():
    number=17
    attempt=1
    while True:
        
        try:
            num=int(input("guess a number "))
            if num< number:
                print("try higher number")
            elif num>number:
                print("try lower number")
            else:
                print(f"correct the secrect number is {number}")
                print("attempt ",attempt)
                break
            attempt=attempt+1
        except ValueError:
            print("enter a integer number")

def main():
    find_number()
main()