numbers = [2, 4, 2, 6, 8, 2, 10]

numbers.remove(2)
print(numbers) # [4, 2, 6, 8, 2, 10]

del numbers[2]
print(numbers) # [4, 2, 8, 2, 10]

x = numbers.pop(1)
print(x) # 2
print(numbers) # [4, 8, 2, 10]