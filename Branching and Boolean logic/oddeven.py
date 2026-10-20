# Ask the user to enter an integer. Print "Even" if it is even and "Odd" otherwise.
# Requirements: Use int(), input(), %, and if-else.

x = int(input())
if x % 2 == 0:
    print(f"{x} is even")
else:
    print(f"{x} is odd")