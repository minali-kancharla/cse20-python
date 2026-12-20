# Ask for an integer. Print "Divisible by 3" if applicable and "Divisible by 5" if applicable. Print both messages if both conditions are true.
# Requirements: Use two independent if statements, not if-elif.

x = int(input())

if x % 3 == 0:
    print(f"divisible by 3")

if x % 5 == 0:
    print("divisible by 5")
