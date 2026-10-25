# Sum All Numbers
#
# Define a function called sum_all(*args).
#
# It should return the sum of every number passed to it.
#
# Requirements:
# - Use *args.
# - Start a running total at 0.
# - Use a for loop to visit each number.
# - Add each number to the running total.
# - Return the final total.


def sum_all(*args):
    total = 0
    for i in args:
        total += i
    return total

print(sum_all(2, 3)) # 5
print(sum_all(1, 2, 3, 4)) # 10
print(sum_all()) # 0
