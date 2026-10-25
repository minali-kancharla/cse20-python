# Problem 12A

x = 10

def example_a():
    x = 20
    return x

print(example_a()) # 20
print(x) # 10


# Problem 12B

count = 0

def example_b():
    count = count + 1
    return count

# Predict what happens:
# print(example_b()) --> Because count = count + 1 assigns to count, Python treats count as a local variable throughout the function. The right-hand side tries to read that local variable before it has a value. Result: UnboundLocalError.


# Problem 12C

count = 0

def example_c():
    global count
    count += 1
    return count

print(example_c()) # 1
print(example_c()) # 2


# Problem 12D

def example_d():
    number = 5
    return number

print(example_d()) # 5

# Predict what happens:
# print(number) # NameError because number is a local variable that exists only while example_d() executes. Calling the function returns its value, but doesn't make the local variable accessible outside the function.

# Problem 12E

def student_info(name, university):
    return f"{name} attends {university}."

details = {"name": "Maya", "school": "UCSC"}

# Predict what happens:
# print(student_info(**details)) # NameError because the function expects keyword arguments named name and university, but your dictionary contains name and school.