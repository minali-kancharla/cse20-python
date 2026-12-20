numbers = [8, 3, 10, 1, 5]

a = sorted(numbers)

print(a) # [1, 3, 5, 8, 10]
print(numbers) # [8, 3, 10, 1, 5]

b = numbers.sort()

print(b) # None
print(numbers) # [1, 3, 5, 8, 10]