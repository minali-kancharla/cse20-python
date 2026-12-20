k1 = list(range(1, 11))

with open("out.txt", "w") as file:
    for num in k1:
        file.write(str(num) + "\n")

with open("out.txt", "r") as file:
    lines = file.readlines()

l1 = [int(line.strip()) for line in lines]

print("Original list:", k1)
print("New list:", l1)

print(k1 == l1)
