# Print each index and its corresponding value

a = int(input("how many values do you want to enter: "))
b = []

for i in range(a):
    c = int(input("value: "))
    b.append(c)

for i in range(a):
    print(i, b[i])