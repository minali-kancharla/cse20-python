# Argument Counter
#
# Define a function called count_arguments(*args).
#
# It should return the number of arguments passed to it.
#
# Requirements:
# - Use *args.
# - Use a loop to count the arguments.
# - Do not use len(args).
# - Return the count.
#

def count_arguments(*args):
    count = 0
    for i in args:
        count += 1
    return count

print(count_arguments()) # 0
print(count_arguments("a")) # 1
print(count_arguments("a", "b", "c")) # 3
print(count_arguments(10, 20, 30, 40)) # 4
