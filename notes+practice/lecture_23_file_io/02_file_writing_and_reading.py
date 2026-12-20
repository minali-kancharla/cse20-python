numbers = list(range(1, 11))

with open("out.txt", "w") as file:
    for number in numbers:
        file.write(str(number) + "\n")
with open("out.txt", "r") as file:
    contents = file.readlines()

    new_numbers = [int(number.strip()) for number in contents]

print(numbers)
print(new_numbers)
print(numbers == new_numbers)