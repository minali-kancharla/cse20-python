# Packing vs. Unpacking
#
# Part A:
# Define collect(*args) so it returns a tuple.
# Call it with three numbers and store the result in values.
#
# Part B:
# Define add_three(a, b, c) so it returns their sum.
# Use *values to pass the tuple's values to add_three().
#
# Part C:
# Define collect_details(**kwargs) so it returns a dictionary.
# Call it with name="Maya" and major="Math".
#
# Part D:
# Define describe(name, major) so it returns a sentence.
# Use **profile to pass the dictionary to describe().

def collect(*args):
    return args
values = collect(3, 4, 5)
print(values)

def add_three(a, b, c):
    return a + b + c
print(add_three(*values)) 

def collect_details(**kwargs):
    return kwargs
profile = collect_details(name="Maya", major="Math")
print(profile)


def describe(name, major):
    return f"{name} studies {major}."

print(describe(**profile))


# Write your function calls below