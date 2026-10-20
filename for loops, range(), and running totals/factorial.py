# Input a nonnegative integer n and calculate \(n!\) using a for loop.

n = int(input())
fact = 1

for i in range(n, 0, -1):
    fact = fact * i

print(f"{n}! = {fact}")