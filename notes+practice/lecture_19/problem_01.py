numbers = [1, 2, 3]

print(numbers.append(4)) 
print(numbers)# [1, 2, 3, 4]

print(numbers.extend([5, 6])) 
print(numbers) # [1, 2, 3, 4, 5, 6]

print(numbers.insert(1, 10))
print(numbers) # [1, 10, 2, 3, 4, 5, 6]

print(numbers.pop())
print(numbers)  # [1, 10, 2, 3, 4, 5]