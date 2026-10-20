# Print 1 for the first occurrence and 5 for the last occurrence of 7.


numbers = [4, 7, 2, 7, 9, 7, 1]

first = numbers.index(7)

for i in range(len(numbers) - 1, -1, -1):
    if numbers[i] == 7:
        last = i
        break

numbers[first] = 1
numbers[last] = 5

print(numbers)
