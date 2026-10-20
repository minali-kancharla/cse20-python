# Search this list for the number 17. Print the index of the first occurrence and stop the loop immediately.

numbers = [5, 12, 8, 17, 21, 17]

for i in range(len(numbers)):
    if numbers[i] == 17:
        print([i])
        break