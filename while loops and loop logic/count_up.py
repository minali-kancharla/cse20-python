# Use a while loop to print integers from 1 through 10, one per line.
# Requirements: Initialize a counter, check a condition, and update the counter inside the loop.
# Challenge: Print only the even integers from 2 through 20.

n = 0
j = 0
while n < 10 and j < 20:
    n = n + 1
    j = j + 2
    print(f"{n} | {j}")