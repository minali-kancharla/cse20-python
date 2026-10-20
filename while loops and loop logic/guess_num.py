'''
Set a secret number to 27. Repeatedly ask the user to guess it until they are correct.
- If the guess is too low, print "Too low".
- If it is too high, print "Too high".
- When correct, print "Correct!".
Requirements: Combine while with branching.
'''
import random

number = random.randint(1, 10)
guess = int(input("guess (1-10): "))
guessed = []

while guess != number:
    if guess in guessed:
            guess = int(input("aldready guessed, guess again: "))
            continue

    if not 1 <= guess <= 10:
        print("Guess out of range, try again!")
        guess = int(input("Guess (1-10): "))
        continue
    
    guessed.append(guess)

    if guess < number:
        print("Too low, try again!")
    else:
        print("Too high, try again!")

    guess = int(input("Guess number: "))

print("You guessed correctly!")
