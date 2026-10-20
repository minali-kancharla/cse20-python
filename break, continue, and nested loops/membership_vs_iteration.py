values = [1, 2, 3, 5]
current = 1

while current in values:
    print(current)
    current += 1
print("---------------")

for value in values:
    print(value)
print("---------------")

if 5 in values:
    print("found 5")