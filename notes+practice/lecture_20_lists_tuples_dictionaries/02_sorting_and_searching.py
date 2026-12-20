def analyze_numbers(numbers):
    sorted_numbers = sorted(numbers)
    count = 0
    for i in numbers:
        if i == 5:
            count += 1
    first_index = numbers.index(5)
    numbers.sort(reverse=True)
    return sorted_numbers, count, first_index, numbers

numbers = [8, 5, 2, 5, 9, 1, 5]

print(analyze_numbers(numbers))