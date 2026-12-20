# find the bugs

def calculate_area(length, width=2):
    """Return the area of a rectangle."""
    area = length * width
    return area

result = calculate_area(5)
print(result + 10)

# run too early

def total_numbers(numbers):
    total = 0
    for number in numbers:
        total += number
    return total

print(total_numbers([1, 2, 3, 4, 5]))

# function from scratch
# Write count_long_words(words, min_length=5) that returns the number of strings whose length is at least min_length.

def count_long_words(words, min_length=5):
    a = 0
    for word in words:
        if len(word) >= min_length:
            a += 1
    return a
print(count_long_words(["apple", "hi", "banana"]))     # 2
print(count_long_words(["apple", "hi"], min_length=2)) # 2