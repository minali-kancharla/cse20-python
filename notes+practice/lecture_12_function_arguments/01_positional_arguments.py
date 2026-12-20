# Positional Arguments
#
# Define a function called make_introduction(name, major, university).
#
# It should return a string in this format:
# "My name is Maya. I study Applied Math at UCSC."
#
# Then call the function with your own example values and print the result.
#
# Requirements:
# - Use three parameters.
# - Use an f-string.
# - Return the string instead of printing inside the function.

def make_introduction(name, major, university):
    return f"My name is {name}. I study {major} at {university}."


# Test your function below

print(make_introduction("Minali", "AM", "ucsc"))