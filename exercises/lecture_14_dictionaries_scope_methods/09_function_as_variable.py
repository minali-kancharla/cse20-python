def square(number):
    return number ** 2

operation = square

print(operation) # referencing the function object itself without running it
print(operation(6)) # calling the function
print(type(operation))