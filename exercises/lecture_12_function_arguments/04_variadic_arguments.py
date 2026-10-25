# Variadic Arguments
#
# Define a function called collect_items(*args).
#
# It should return all arguments as a tuple.
#
# Requirements:
# - Use *args in the function definition.
# - Do not use a list.
# - Test calls with zero, one, and several arguments.

# Remember: a one-element tuple needs a comma.

def collect_items(*args):
    return args

print(collect_items()) # ()
print(collect_items("apple")) # ("apple",)
print(collect_items("apple", "banana")) # ("apple", "banana")