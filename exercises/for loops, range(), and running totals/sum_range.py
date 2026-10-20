# Calculate the sum of every integer from 1 through 100.
# Requirements: Initialize total = 0 before the loop and add each integer inside it.
# Challenge: Calculate the sum of every third integer from 280 up to, but not including, 300.

total = 0

for i in range(1, 101):
    total += i

print(total)

total1 = 0

for j in range(280, 300, 3):
    total1 += j

print(total1)