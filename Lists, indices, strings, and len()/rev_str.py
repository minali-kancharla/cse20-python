# Input a string and print it in reverse order.

a = input(": ")

print(a[::-1])

for i in range(len(a) - 1, -1, -1):
    print(a[i], end="")