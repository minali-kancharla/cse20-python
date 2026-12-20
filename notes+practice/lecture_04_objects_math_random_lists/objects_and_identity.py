age = 25
name = "Alice"
numbers = [1, 2, 3]

print(f"age: value={age}, type={type(age)}, id={id(age)}")
print(f"name: value={name}, type={type(name)}, id={id(name)}")
print(f"numbers: value={numbers}, type={type(numbers)}, id={id(numbers)}")


a = [10, 20, 30]
b = [10, 20, 30]
c = a

print(f"a == b (same values): {a == b}")           # True (contents are identical)
print(f"a is b (same object in memory): {a is b}")  # False (different list objects in memory)
print(f"a is c (same object in memory): {a is c}")  # True (c references the exact same list as a)


x = 100
print(f"x before reassignment: {x}, id: {id(x)}")
x = 200  # x now unbinds from 100 and binds to a new integer object (200)
print(f"x after reassignment: {x}, id: {id(x)}")


original_list = [1, 2, 3]
shared_list = original_list  # Both variables point to the exact same list object in memory

# Mutate the list through shared_list
shared_list.append(4)

print("original_list:", original_list)  # Mutated! Output: [1, 2, 3, 4]
print("shared_list:", shared_list)      # Output: [1, 2, 3, 4]
print("Are they the same object?", original_list is shared_list)


list_a = [10, 20, 30]
list_b = list_a.copy()  # Creates a brand new, independent list object in memory

# Modify list_b
list_b.append(40)

print("list_a (unaffected):", list_a)  # Output: [10, 20, 30]
print("list_b (modified):", list_b)    # Output: [10, 20, 30, 40]
print("Are they the same object?", list_a is list_b)  # False
print("Are their values equal?", list_a == list_b)    # False (since one has 40)