# Combine Arguments
#
# Define a function called combine(*args).
#
# It should combine all arguments into one string without
# automatically adding spaces.
#
# Requirements:
# - Start with an empty string.
# - Loop through every argument.
# - Convert each argument to a string using str().
# - Add the converted value to the result.
# - Return the result.

def combine(*args):
    result = []
    for i in args:
        a = str(i)
        result.append(a)
    return result


print(combine("Hello", " ", "world", "!")) # Hello world!
print(combine("Age: ", 18)) # Age: 18
print(combine(1, 2, 3)) # 123
print(combine()) # 