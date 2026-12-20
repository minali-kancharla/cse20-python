def apply_operation(x, y, function):
    return function(x, y)

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero.")
    return x / y

print(apply_operation(10, 5, add))
print(apply_operation(10, 5, subtract))
print(apply_operation(10, 5, multiply))
print(apply_operation(10, 5, divide))