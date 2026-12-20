# implement my_len()

def my_len(sequence):
    counter = 0
    for i in sequence:
        counter += 1
    return counter

print(my_len([2, 3, 4]))  # 3
print(my_len("hello"))    # 5
print(my_len([]))         # 0
print(my_len(""))         # 0

# Implement my_sum()

def my_sum(numbers):
    s = 0
    for i in numbers:
        s += i
    return s

print(my_sum([1, 2, 3, 4]))
print(my_sum([-2, 5]))
print(my_sum([]))
