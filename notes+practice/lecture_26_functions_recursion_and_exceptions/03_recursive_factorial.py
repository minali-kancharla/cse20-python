def factorial(x):
    if x < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    elif x == 0 or x == 1:
        return 1
    else:
        return x * factorial(x - 1)

print(factorial(5))