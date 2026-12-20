numbers = [5, 10, 15, 20, 25, 30]

a = numbers[:]
b = numbers[1:4]
c = numbers[::-1]

print(a) # [5, 10, 15, 20, 25, 30]
print(b) # [10, 15, 20]
print(c) # [30, 25, 20, 15, 10, 5]

print(id(a) == id(numbers)) # False
print(id(b) == id(numbers)) # False