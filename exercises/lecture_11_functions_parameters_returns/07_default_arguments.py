# personalized greeting

def greet(name, greeting="Hello"):
    return greeting + ", " + name + "!"

print(greet("Ana"))
print(greet("Ana", "Good morning"))
print(greet("Sam", greeting="Welcome"))

# shipping cost

def calculate_shipping(weight, rate=2.5):
    return weight * rate

print(calculate_shipping(4))
print(calculate_shipping(4, 3))
print(calculate_shipping(0))

# fix 

def introduce(name, greeting="Hi"):
    return f"{greeting}, {name}!"

print(introduce("minali", greeting="Hi"))

# In Python, you cannot place a parameter with a default value (greeting="Hi") before a parameter without a default value (name).