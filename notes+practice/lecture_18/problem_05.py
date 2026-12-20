def process_numbers(numbers):
    b = []
    for i in numbers:
        if i % 2 == 0:
            b.append(i)
    return sorted(b, reverse=True)

numbers = [7, 2, 9, 4, 6, 1]

print(process_numbers(numbers))
# [6, 4, 2]

print(numbers)
# [7, 2, 9, 4, 6, 1]

