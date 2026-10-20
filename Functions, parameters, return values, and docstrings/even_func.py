# Write is_even(number), which returns True if the number is even and False otherwise.

def is_even(number):
    if number % 2 == 0:
        return True
    elif number % 2 != 0:
        return False

print(is_even(4)) # True
print(is_even(-4)) # True
print(is_even(0)) # True
print(is_even(3)) # False
print(is_even(2)) # True