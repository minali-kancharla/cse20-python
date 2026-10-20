# Write find_index(items, target) that returns the index of the first matching item, or -1 if the target is absent.

def find_index(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1

print(find_index(["a", "b", "c"], "b"))  # 1
print(find_index(["a", "b", "c"], "z"))  # -1

print(find_index([4, 7, 2, 7, 9], 7))  # 1
print(find_index([4, 7, 2, 7, 9], 9))  # 4
print(find_index([4, 7, 2, 7, 9], 5))  # -1