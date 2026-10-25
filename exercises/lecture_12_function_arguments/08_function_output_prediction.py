# Problem 8: Predict the Output

# A
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Maya")) # Hello, Maya!
print(greet("Maya", "Welcome")) # Welcome, Maya!

print("--------------")

# B
def show(*args):
    return args

print(show(4)) # (4. )
print(show(4, 5)) # (4, 5)
print(show()) # ()

print("--------------")

# C
def multiply(a, b=2):
    return a * b

print(multiply(5)) # 10
print(multiply(5, 3)) # 15

print("--------------")

# D
def example(a, b=10):
    return a + b

# print(example()) # missing argument