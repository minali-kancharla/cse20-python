def linear_search(items, target):
    for index, item in enumerate(items):
        if item == target:
            return f"Found {target} in the list at index {index}"
    return f"{target} is not in the list"


a = [1, 2, 3, 4, 5]
b = ["a", "b", "c", "d", "e"]

print(linear_search(a, 3))
print(linear_search(b, "f"))