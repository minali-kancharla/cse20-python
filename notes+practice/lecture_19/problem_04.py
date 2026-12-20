result = []

for i in range(21):
    if i % 2 == 0:
        result.append(i)

print(result)

for i in range(11):
    if i % 2 == 0:
        i = "even"
    else:
        i = "odd"
    print(i, end=" ")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for i in range(len(numbers)):
    if i > 5:
        print(i**2, end=" ")
    else:
        print(i, end=" ")