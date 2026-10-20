# Write count_occurrences(items, target) that returns the number of times the target appears in a list.

def count_occurrences(items, target):
    count = 0
    for i in range(len(items)):
        if items[i] == target:
            count += 1
    return count

print(count_occurrences([2, 5, 2, 8, 2], 2)) # 3