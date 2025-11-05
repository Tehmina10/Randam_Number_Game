import random

# Generate a random number between 1 and 10
secret_number = random.randint(1, 10)

print("🎲 Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 10.")

# Ask the user to guess until they get it right
while True:
    try:
        guess = int(input("Take a guess: "))
        
        if guess < 1 or guess > 10:
            print("Please guess a number between 1 and 10.")
        elif guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print("🎉 Congratulations! You guessed it right!")
            break
    except ValueError:
        print("Please enter a valid number.")
