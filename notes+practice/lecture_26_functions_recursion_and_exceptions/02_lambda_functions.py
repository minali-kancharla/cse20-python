square = lambda x: x ** 2
is_even = lambda x: x % 2 == 0
larger = lambda a, b: a if a > b else b

print("Square of 5:", square(5))
print("Is 6 even?:", is_even(6))
print("Larger of 10 and 7:", larger(10, 7))

numbers = [1, 2, 3, 4, 5, 6]

squared_numbers = list(map(lambda x: x ** 2, numbers))
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

print("Squared list:", squared_numbers)
print("Even numbers:", even_numbers)