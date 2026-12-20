def contains_vowel(text):
    for char in text:
        if char in "aeiouAEIOU":
            return True
    
    return False

print(contains_vowel("PYTHON"))  # True
print(contains_vowel("rhythm"))  # False
print(contains_vowel("SKY"))     # False