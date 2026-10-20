# Write two versions of a list search: one that stops at the first match using break, and one that checks the entire list to count all occurrences.

numbers = [3, 8, 3, 5, 3, 9, 8]

for i in range(len(numbers)):
    if numbers[i] == 3:
        print([i])
        break

for j in range(len(numbers)):
    if numbers[j] == 3:
        print([j], end=" ")
        continue