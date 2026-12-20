a = [1, 2]
b = [3, 4]

original_id = id(a)

a = a + b

print(a) # [1, 2, 3, 4]
print(original_id == id(a)) # False