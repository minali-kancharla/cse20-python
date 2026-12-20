# Ask for a number and print whether it is positive, negative, or zero.
# Requirements: Use if, elif, and else.

x = int(input())

if x > 0:
    print(f"{x} is positive")
elif x < 0:
    print(f"{x} is negative")
else:
    print(f"{x} is zero")