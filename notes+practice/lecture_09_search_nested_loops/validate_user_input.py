# Repeatedly ask the user for a number between 1 and 10 until a valid integer is entered.
# Requirement: Use a while loop. Handle out-of-range integers; then optionally extend the program to handle non-integer input using try-except.

while True:
    x = int(input("enter number: "))
    if 1 <= x <= 10:
        print("valid")
        break 
    else:
        print("out of range try again: ")