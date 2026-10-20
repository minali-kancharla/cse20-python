# Write contains_vowel(text). Return True if the string contains at least one vowel and False otherwise.

def contains_vowel(text):
    for char in text:
        if char in "AEIOUaeiou":
            return True
    else:
        return False

print(contains_vowel("minali")) # True
print(contains_vowel("mnl")) # False