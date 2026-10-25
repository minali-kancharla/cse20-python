# calculate two results

def calculate_stats(numbers):
    smallest = min(numbers)
    largest = max(numbers)
    return smallest, largest

smallest, largest = calculate_stats([8, 2, 10, 4])
print(smallest)
print(largest)

# quotient and remainder

def divide_with_remainder(a, b):
    quotient = a // b
    remainder = a % b
    return quotient, remainder

quotient, remainder = divide_with_remainder(17, 5)
print(quotient)   # 3
print(remainder)  # 2