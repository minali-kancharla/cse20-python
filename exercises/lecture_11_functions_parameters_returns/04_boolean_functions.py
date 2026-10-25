# check for a positive number

def is_positive(number):
    if number > 0:
        return True
    else:
        return False

print(is_positive(5))
print(is_positive(-2))
print(is_positive(0))

# check for a vowel

def contains_vowel(text):
    for char in text.lower():
        if char in "aeiou":
            return True
    return False

print(contains_vowel("Python"))
print(contains_vowel("sky"))
print(contains_vowel("HELLO"))
print(contains_vowel(""))

# check for target

def contains_number(numbers, target):
    for i in numbers:    
        if i == target:
            return True
        else:
            return False

def contains_number1(numbers, target):
    return target in numbers

print(contains_number([3, 4, 5, 6, 7], 3))
print(contains_number1([3, 4, 5, 6, 7], 1))